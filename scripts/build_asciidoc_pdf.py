import argparse
from datetime import date
import os
import shutil
import subprocess
import sys
from pathlib import Path

import yaml


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build AsciiDoc PDF using external theme and fonts."
    )
    parser.add_argument(
        "--config",
        default="config/asciidoc_build.yml",
        help="Path to YAML config file",
    )
    parser.add_argument(
        "--document",
        metavar="REL_PATH",
        help=(
            "Relativer Pfad unter documents/ ohne .adoc; letztes Segment = Dateiname. "
            "z.B. template_report -> documents/template_report/template_report.adoc; "
            "usecases/sovereignty_assessment -> documents/usecases/sovereignty_assessment/"
            "sovereignty_assessment.adoc"
        ),
    )
    parser.add_argument("--input", help="Override input .adoc file")
    parser.add_argument("--output", help="Override output .pdf file")
    parser.add_argument("--theme", help="Override theme .yml file")
    parser.add_argument("--fonts-dir", help="Override fonts directory")
    return parser.parse_args()


def ensure_tooling() -> None:
    if shutil.which("asciidoctor-pdf") is None:
        raise RuntimeError(
            "asciidoctor-pdf nicht gefunden. Bitte via RubyGems installieren."
        )


def load_config(config_path: Path) -> dict:
    if not config_path.exists():
        raise FileNotFoundError(f"Config nicht gefunden: {config_path}")
    with config_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    if not isinstance(data, dict):
        raise ValueError("Config muss ein YAML-Objekt sein.")
    return data


def resolve_paths(args: argparse.Namespace, cfg: dict) -> tuple[Path, Path, Path, Path]:
    doc_key = (args.document or "").strip().strip("/\\")
    if doc_key:
        rel = Path(doc_key)
        slug = rel.name
        if args.input is None:
            input_path = Path("documents") / rel / f"{slug}.adoc"
        else:
            input_path = Path(args.input)
        if args.output is None:
            output_path = Path("build") / "documents" / rel / f"{slug}.pdf"
        else:
            output_path = Path(args.output)
    else:
        input_path = Path(
            args.input or cfg.get("input", "documents/template_report/template_report.adoc")
        )
        output_path = Path(
            args.output or cfg.get("output", "build/documents/template_report/template_report.pdf")
        )
    theme_path = Path(args.theme or cfg.get("theme", ""))
    fonts_dir = Path(args.fonts_dir or cfg.get("fonts_dir", ""))

    if not input_path.exists():
        raise FileNotFoundError(f"Input nicht gefunden: {input_path}")
    if not theme_path.exists():
        raise FileNotFoundError(f"Theme nicht gefunden: {theme_path}")
    if not fonts_dir.exists():
        raise FileNotFoundError(f"Fonts-Ordner nicht gefunden: {fonts_dir}")

    return input_path, output_path, theme_path, fonts_dir


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write_text(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def _extract_git_value(key: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "config", key],
            capture_output=True,
            text=True,
            check=False,
        )
    except Exception:
        return None
    name = (result.stdout or "").strip()
    return name or None


def _increment_revision(value: str) -> str:
    parts = value.strip().split(".")
    if len(parts) == 1 and parts[0].isdigit():
        return str(int(parts[0]) + 1)
    if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
        major = int(parts[0])
        minor = int(parts[1]) + 1
        return f"{major}.{minor}"
    return value


def _replace_attr(content: str, attr: str, new_value: str) -> str:
    lines = content.splitlines()
    prefix = f":{attr}:"
    replaced = False
    for i, line in enumerate(lines):
        if line.startswith(prefix):
            lines[i] = f"{prefix} {new_value}"
            replaced = True
            break
    if not replaced:
        insert_at = 1 if lines and lines[0].startswith("= ") else 0
        lines.insert(insert_at, f"{prefix} {new_value}")
    return "\n".join(lines) + ("\n" if content.endswith("\n") else "")


def _remove_attr(content: str, attr: str) -> str:
    prefix = f":{attr}:"
    lines = [line for line in content.splitlines() if not line.startswith(prefix)]
    return "\n".join(lines) + ("\n" if content.endswith("\n") else "")


def update_document_metadata(input_path: Path) -> None:
    content = _read_text(input_path)

    git_email = _extract_git_value("user.email")
    # Only fill author/email from git when not already set in the document,
    # so an explicitly named author (e.g. a consortium partner) is preserved.
    has_author = any(line.startswith(":author:") for line in content.splitlines())
    has_email = any(line.startswith(":email:") for line in content.splitlines())
    if git_email:
        if not has_author:
            content = _replace_attr(content, "author", git_email)
        if not has_email:
            content = _replace_attr(content, "email", git_email)

    current_rev = "1.0"
    for line in content.splitlines():
        if line.startswith(":revnumber:"):
            current_rev = line.split(":", 2)[2].strip()
            break
    next_rev = _increment_revision(current_rev)
    today = date.today().isoformat()
    content = _replace_attr(content, "revnumber", next_rev)
    content = _replace_attr(content, "revdate", today)
    # Preserve an explicitly set revremark; only default to "Draft" when missing.
    has_revremark = any(line.startswith(":revremark:") for line in content.splitlines())
    if not has_revremark:
        content = _replace_attr(content, "revremark", "Draft")
    content = _remove_attr(content, "docversion")
    content = _remove_attr(content, "docdate")
    content = _remove_attr(content, "docstage")
    _write_text(input_path, content)


def build_pdf(input_path: Path, output_path: Path, theme_path: Path, fonts_dir: Path) -> int:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "asciidoctor-pdf",
        "-a",
        f"pdf-theme={theme_path.as_posix()}",
        "-a",
        f"pdf-fontsdir={fonts_dir.as_posix()}",
        "-o",
        output_path.as_posix(),
        input_path.as_posix(),
    ]
    print("Fuehre aus:", " ".join(cmd))
    if os.name == "nt":
        # On Windows asciidoctor-pdf is often a .bat shim; run through cmd for reliability.
        result = subprocess.run(
            ["cmd", "/c", *cmd],
            capture_output=True,
            text=True,
        )
    else:
        result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
        return result.returncode
    print(f"PDF erstellt: {output_path}")
    return 0


def main() -> int:
    args = parse_args()
    ensure_tooling()
    cfg = load_config(Path(args.config))
    input_path, output_path, theme_path, fonts_dir = resolve_paths(args, cfg)
    update_document_metadata(input_path)
    return build_pdf(input_path, output_path, theme_path, fonts_dir)


if __name__ == "__main__":
    sys.exit(main())
