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

### Noch offen (siehe 01-Offene-Fragen.md)
- Lead-Rolle (NVIDIA GmbH als Konsortiallead?) — Frage 5
- Weitere Partner (Forschungseinrichtung, weitere Industrie) — Frage 6
- Konkrete Technologien/Demonstrator/TRL-Pfad — Fragen 2–4
- Budget & Eigenanteil — Fragen 8–10
- Open-Source-Strategie — Frage 11
- Souveränitäts-Narrativ — Frage 12
- Anknüpfung 8ra / IPCEI-CIC / IPCEI AST — Frage 13
- Akronym / Vorhabenbezeichnung / Projektleitung — Fragen 15–17
