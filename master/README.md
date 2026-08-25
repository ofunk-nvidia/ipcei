# Build-Master (Corporate Foundation)

Neutral Corporate-Theme für Christmann & Heise (keine NVIDIA-Logos).

- `themes/ch-theme.yml` — Asciiidoctor-PDF-Theme, DejaVu Sans, sober Farben (Schiefer/Blau).
- `fonts/` — DejaVu Sans (offen, systemweit).
- `images/` — (noch leer) Platz für C&H-Logo und Akzente, sobald bereitgestellt.

## PDF bauen

```bash
python3 scripts/build_asciidoc_pdf.py --document usecases/notariat8
```

Ausgabe: `build/documents/usecases/notariat8/notariat8.pdf`

Voraussetzungen: Python 3 + PyYAML, Ruby + asciidoctor-pdf (oder Wrapper:
`ruby …/bin/asciidoctor -r asciidoctor-pdf -b pdf`).
