# Entscheidungen (laufend)

## Stand 2026-08-25

### Frage 1 – Scope / Konsortium
- **KMU-Partner: Christmann & Heise** (Rechtsanwälte, Darmstadt; https://christmann-heise.de/)
  - Ansprechpartnerin (laut Kontaktdatensatz): Hannah-Silvia Heise, Partnerin
  - Haardring 369, 64295 Darmstadt; Tel +49 6151 3921200
  - Rolle (noch zu bestätigen): Governance / Regulatorik / AI-Act-Compliance / Datenschutz —
    mapt auf Value-Chain-Stufe **(h) übergreifende Vorhaben zu Governance, Koordinierung, Transfer**
    sowie Förderziel „vertrauenswürdige KI" (Sicherheit, Ethik, Regulatorik).
  - KMU-Eigenschaft: als Kanzlei sehr wahrscheinlich KMU (Umsatz/< 50 Beschäftigte prüfen) →
    sichert **Zusammenarbeitsbonus** (+15 pp) und KMU-Bonus (+10 pp bei kleinem, +20 pp bei kleinem KMU).

### Frage 2 – KMU
- ✅ Beantwortet: Christmann & Heise tritt als KMU-Partner bei.

### Frage – Forschungspartner
- ✅ sofware8 gGmbH / notariat8.de (siehe oben).

### Frage – Technischer Scope / Use Case
- ✅ **Lokale On-Premise-KI-Inferenz für den Rechts-/Notariatssektor**
- Begründung: Anwälte/Notare dürfen wegen Schweigepflicht (§ 203 StGB) / DSGVO keine
  Public-Cloud-KI-Endpunkte nutzen → Marktversagen → IPCEI-AI-relevant.
- NVIDIA: Inferenz-Plattform (HW + OSS-Stack: Triton, TensorRT-LLM, NIM, NeMo Guardrails)
- C&H: Domäne Recht/Notariat, Use Cases, (anonymisierte) Daten, Governance/Compliance
- Mappt auf Value-Chain (c) sektorspez. Modelle + (d) Betrieb + (f) KI-Dienste +
  (g) Cloud-Edge-Continuum + (h) Governance; + Förderziele (c) OSS, (e) Energieeffizienz.
- **Technischer Kern:** Post-Training eines **Open-Source-Nemotron-Modells** mit
  juristischen Texten & Notariatsvorlagen → **„Notar AI OS"** (offenes lokales
  KI-Betriebssystem für Notariate).
- NVIDIA: Open-Source-Nemotron-Basis + Post-Training-Pipeline + Inferenz-Plattform + OS.
- C&H: juristische Texte/Vorlagen (anonymisiert), Use Cases, Governance.
- Mappt erweitert auf (b) Basismodelle + (c) sektorspez. Modell + (d) Betrieb +
  (e) offene Plattform + (f) KI-Dienste + (g) Cloud-Edge + (h) Governance.
- **Hardware-Anker:** NVIDIA **DGX Station** (GB300 Grace Blackwell Superchip, 20 PFLOPS
  FP4, 748 GB Speicher, ConnectX-8, MIG) als **neuer AI-Arbeitsplatz** anstelle eines
  klassischen Windows-PCs im Notariat.
- Arbeitstitel/Akronym: **NAIOS** (Notar AI OS) — alt: SoLIA
- Details: siehe `03-Technisches-Konzept.md`

### Frage 1 – Konsortiallead
- ✅ **NVIDIA GmbH = Konsortiallead** (Unternehmen der gewerblichen Wirtschaft, DE-Niederlassung).
- Begründung (Richtlinie Nr. 3): Verbundprojekt Pflicht; Konsortialleitung soll durch
  Unternehmen wahrgenommen werden. NVIDIA als Plattform-/Technologiegeber ist natürlicher Lead.

### Frage 2 / 4 – Forschungspartner & Akronym
- ✅ **Forschungspartner: sofware8 gGmbH / notariat8.de** (Open-Source-Projekt „NaC — Notariat as Code").
  - gGmbH, Sitz Darmstadt (Schwanenstr. 15, 64297 Darmstadt); Zweckachsen Wissenschaft/Forschung + Bildung.
  - Geschäftsführerin: Jasmin Reus; Gesellschafter: Oliver Funk (100 %).
  - Qualifiziert als Forschungseinrichtung im Sinne der Richtlinie (Nr. 5.5): nichtwirtschaftliche
    Tätigkeit bis zu 100 % förderfähig; bei Kostenbasis mind. 10 % Eigenanteil.
  - Liefert: Open-Source-Referenz/Infrastruktur (NaC), Prozessmodellierung (BPMN), SBOM/Governance,
    wissenschaftliche Begleitung, Veröffentlichungen, Bildung/Transfer.
- ✅ **Akronym: Notariat8 (kurz N8)** — angelehnt an bestehendes Projekt notariat8.de / NaC.
  - Langfassung (≤ 250 Zeichen): „Notariat8 — souveränes, lokales KI-Betriebssystem (Notar AI OS)
    für Notariate und Rechtsanwälte: Post-Training eines Open-Source-Nemotron-Modells mit
    juristischen Texten und Vorlagen, betrieben auf NVIDIA DGX Station als AI-Arbeitsplatz
    anstelle eines Windows-PCs; schweigepflicht- und DSGVO-konform."

### Frage 3 – Budget
- ✅ **Gesamtvolumen ca. 500 k€** („Speedboat"; Richtlinie erlaubt kurze/ kleine Vorhaben ausdrücklich).
- Förderquote: NVIDIA 25 % Basis + 15 pp Zusammenarbeit + 15 pp Open-Source = bis **55 %**;
  C&H (KMU) gedeckelt bei **60 %**; sofware8 gGmbH (Forschung) bis **100 %** (nichtwirtschaftlich).
- Grobe Aufteilung (zu verfeinern): NVIDIA ~55 %, C&H ~25 %, sofware8 gGmbH ~20 %.

### Frage 5 – Open-Source
- ✅ **Alles Open Source** — Nemotron-Basis, Post-Training-Pipeline, Notar AI OS-Plattform,
  NaC-Referenzsoftware, Dienst-Schnittstellen, Methodik, Benchmarks.
- Lizenzen: Apache-2.0 / MIT für Code; Modellgewichte nach Nemotron-Basislizenz bzw. offen;
  SBOM & repo-governance (wie von notariat8.de bereits vorgesehen).
- Schweigepflicht-relevante Trainingsdaten (C&H) bleiben geschützt; nur anonymisierte/synthetische
  Daten und die daraus abgeleiteten Methoden werden offen.

### ⚠️ Transparenzhinweis (in Skizze offenlegen)
- Oliver Funk ist Angestellter NVIDIA GmbH **und** Gesellschafter (100 %) der sofware8 gGmbH.
  Diese Verbundenheit ist in der Skizze transparent darzustellen (Richtlinie fordert Transparenz;
  Beihilfetransparenzdatenbank ab 100 k€). Konsortialvertrag regelt Vertrauensregelung.

### Konsortium (finaler Stand)
| Partner | Rolle | Rechtlicher Status | Förderquote |
|---|---|---|---|
| **NVIDIA GmbH** | Konsortiallead; Open-Source-Nemotron, Post-Training, DGX-Station-Plattform, Notar AI OS | Unternehmen gewerbl. Wirtschaft | bis 55 % |
| **Christmann & Heise** (Darmstadt) | KMU; Domäne Recht/Notariat, Use Cases, anonym. Daten, Governance/Compliance | KMU (Kanzlei) | bis 60 % |
| **sofware8 gGmbH** (Darmstadt) | Forschung; NaC-Referenzsoftware, BPMN-Prozessmodellierung, wiss. Begleitung, Bildung/Transfer | Forschungseinrichtung (gGmbH) | bis 100 % (nichtwirtschaftlich) |
