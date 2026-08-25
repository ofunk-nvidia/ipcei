# Technisches Konzept – Notariat8 (N8) / Notar AI OS

> Souveränes lokales KI-Betriebssystem für Notariate / Rechtsanwälte.
> Post-Training eines Open-Source-Nemotron-Modells mit juristischen Texten & Vorlagen,
> betrieben auf einem **NVIDIA DGX Station** AI-Arbeitsplatz (vor Ort) anstelle eines
> klassischen Windows-PCs. Schweigepflicht / DSGVO / AI Act konform.
> Aufbauend auf dem Open-Source-Projekt **NaC — Notariat as Code** (notariat8.de).

**Akronym:** Notariat8 (N8)   |   **Vorhaben:** Notar AI OS auf DGX Station

## 1. Problemstellung / Marktversagen

- Rechtsanwälte und Notare in Deutschland/EU unterliegen der **Schweigepflicht (§ 203 StGB)**,
  Berufsgeheimnissen und der DSGVO.
- Mandantendaten dürfen **nicht** an Public-Cloud-KI-Endpunkte (US-Hyperscaler, öffentliche
  LLM-APIs) übermittelt werden — weder zum Inferieren noch zum Fine-Tuning.
- Damit ist der Zugriff auf moderne KI-Fähigkeiten (Vertragsprüfung, juristische Recherche,
  Schriftsatz-Entwurf, Norm-Monitoring) für den gesamten Rechtssektor de facto **versperrt**.
- Es existiert kein souveränes, vor-Ort lauffähiges, wirtschaftlich betreibbares
  Inferenzangebot für Kanzleien/Notariate. → **ernsthaftes Markt-/Systemversagen** im Sinne
  der IPCEI-Kriterien (Beitrag zu IPCEI-AI, Marktversagen, Spill-over).

## 2. Lösungsansatz

**Notar AI OS** — ein appliance-artiges, lokales KI-Betriebssystem für Notariate/Kanzleien.
Fundament ist ein **Open-Source-Nemotron-Basismodell** (NVIDIAs offene Modellfamilie,
 EU-verfügbar), das per **Post-Training (SFT/DPO) auf juristischen Texten und
 Kanzlei-/Notariatsvorlagen** zu einem sektorspezifischen Rechts-KI-Modell weiterentwickelt
 wird. Inferenz, Fine-Tuning und Betrieb erfolgen **vor Ort auf einem NVIDIA DGX Station**
 — einem deskside AI-Supercomputer, der den klassischen Windows-PC im Notariat als
 KI-Arbeitsplatz ersetzt. Keine Mandantendaten verlassen das Haus. Die Plattform stellt
 KI-Dienste (Vertragsprüfung, Beurkundungs-Entwurf, Register-/Norm-Recherche) als „Apps"
 auf einem offenen OS bereit.

### 2.0 Hardware-Anker: NVIDIA DGX Station

Der DGX Station ersetzt den bisherigen Windows-PC des Notars/Rechtsanwalts durch einen
**deskside AI-Supercomputer** und macht On-Prem-Inferenz großer Modelle überhaupt erst
wirtschaftlich und plausibel:

- **GB300 Grace Blackwell Superchip** mit Blackwell-Ultra GPUs, Blackwell Tensor Cores
- **20 PetaFLOPS** (FP4) AI-Leistung, **FP8/FP6/FP4** Unterstützung
- **748 GB kohärenter Speicher** → große Modelle + große Dokumentenkontexte passen vor Ort
  in den Speicher („massive data lakes ingested directly into memory")
- **NVIDIA ConnectX-8 SuperNIC** (bis 800 Gb/s) für schnelle lokale/Edge-Vernetzung
- **Multi-Instance GPU (MIG)** → Partitionierung für mehrere Nutzer/Dienste parallel
  (Notar + Mitarbeiter:in + Hintergrund-Dienste)
- **Betriebssystem:** Ubuntu mit NVIDIA AI Software (bzw. **DGX Station for Windows**
  für den Übergang aus bestehenden Windows-Workflows des Notariats)
- **Enterprise-Management:** Out-of-Band-Telemetrie (BMC, Redfish), Playbooks
  → geeignet für den unkomplizierten Betrieb im Notariat ohne eigenes IT-Team
- Optional zusätzliche **RTX PRO Blackwell** GPU für Skalierung

**Warum das der richtige Anker ist:**
- Große LLMs (Nemotron-Klasse) laufen **lokal** in akzeptabler Latenz — kein Cloud-Roundtrip,
  kein Datenabfluss-Risiko, niedrigere Gesamtlatenz als Cloud-APIs.
- 748 GB Speicher erlauben **lange juristische Kontexte** (ganze Akten, Urteile, Verträge)
  in einem Prompt — zentraler Anwendungsfall im Notariat.
- MIG → ein Gerät pro Kanzlei/Notariat deckt mehrere Arbeitsplätze ab (wirtschaftlich).
- Ersetzt den Windows-PC: kein paralleles „zweites Gerät", sondern der **neue
  AI-Arbeitsplatz** des Notars („AI workstation instead of a simple Windows PC").

Architektur-Skizze (Value-Chain-orientiert):

```
[ Mandantendaten (Kanzlei/Notariat) ]           ← bleiben vor Ort
              │
   [ (a) Datenverarbeitung: Erfassung, Anonymisierung, Vektorisierung ]
              │
   [ (b) Souveräne Basismodelle: Open-Source-Nemotron (offen, EU-verfügbar) ]
              │
   [ (c) Souveränes sektorspezifisches Modell: Nemotron post-trained auf juristischen
        Texten & Vorlagen (anonym. C&H-Daten + öffentliche Rechtsquellen) ]
              │
   [ (e) Offene Plattform "Notar AI OS": Dienste-Apps, APIs, Guardrails, Audit-Logs ]
              │
   [ (d) KI-Bereitstellung & -Betrieb: lokales Inferenz, Lifecycle, Monitoring, Updates ]
              │  (NVIDIA-Stack: Triton, TensorRT-LLM, NIM, NeMo Guardrails)
   [ (g) Cloud-Edge-Continuum: On-Prem-Appliance = NVIDIA DGX Station (GB300, 748GB, MIG) ]
              │
   [ (f) KI-Dienste: Vertragsprüfung, Beurkundungs-Entwurf, Recherche, Norm-Monitoring ]
              │
   [ (h) Governance/Trustworthy AI: AI-Act-Klassifikation, Audit-Logs, Schweigepflicht-Schutz (C&H) ]
```

### 2.1 Post-Training-Pipeline (Kern von AP2)

1. **Basis:** Open-Source-Nemotron-Variante (z.B. Llama-Nemotron / Nemotron-4 Instruct),
   offen lizenziert, in Europa hostbar.
2. **Datensammlung:**
   - öffentliche Rechtsquellen (Gesetze, Verordnungen, BAnz, BGH-Rechtsprechung)
   - anonymisierte Kanzlei-/Notariatsvorlagen & Schriftsätze (C&H, datenschutzkonform)
   - synthetische juristische Instruktionsdaten (für SFT/DPO)
3. **Post-Training:**
   - **SFT** (Supervised Fine-Tuning) auf juristischen Instruktionspaaren
   - **DPO / RLAIF** für juristische Präferenzen (korrekte Zitate, begründete Schlussfolgerungen)
   - **RAG** über aktuelle Rechtsquellen (Vermeidung von Halluzinationen bei Normzitaten)
4. **Evaluation:** juristische Benchmarks (Legal-QA, Zitattreue, Halluzinationsrate),
   fachliche Bewertung durch C&H + Forschungspartner.
5. **Veröffentlichung:** Post-Training-Methodik + nicht-sensible Gewichte/Komponenten als
   Open Source (Lizenz mit C&H klären); Schweigepflicht-relevante Daten bleiben geschützt.

## 3. Rollen im Konsortium (Vorschlag)

| Partner | Rolle | Value-Chain-Stufe |
|---------|-------|-------------------|
| **NVIDIA GmbH** (Konsortiallead) | Open-Source-Nemotron-Basis, Post-Training-Pipeline, Inferenz-Plattform (HW+SW-Stack), "Notar AI OS"-Plattform, Energieeffizienz, Lifecycle/Betrieb | (b), (c), (d), (e), (g) + Förderziel (e) |
| **Christmann & Heise** (KMU, Darmstadt) | Domäne Rechts/Notariat, Use Cases, anonymisierte juristische Texte/Vorlagen (Trainingsdaten), Governance, AI-Act/GDPR/Schweigepflicht-Compliance | (c), (f), (h) |
| **sofware8 gGmbH** (Forschung, Darmstadt) | Open-Source-Referenzsoftware **NaC — Notariat as Code**, BPMN-Prozessmodellierung notarieller Abläufe, SBOM/repo-governance, wissenschaftliche Begleitung, juristische Benchmarks, Bildung/Transfer | (e), (h), Transfer |

> Zusammenarbeitsbonus gesichert: KMU (C&H) beteiligt + Forschungseinrichtung (sofware8 gGmbH)
> trägt ≥ 10 % und darf veröffentlichen.
> Open-Source-Bonus: NVIDIA-Stack (NeMo, Triton, TensorRT-LLM, NIM) + NaC-Referenzsoftware +
> Post-Training-Methodik + Benchmarks — **alles Open Source** (Apache-2.0/MIT).
>
> ⚠️ Transparenzhinweis: Oliver Funk (NVIDIA GmbH) ist Gesellschafter (100 %) der sofware8 gGmbH.
> Diese Verbundenheit wird in der Skizze offen dargelegt und im Konsortialvertrag geregelt.

## 4. Arbeitspakete (Vorschlag, TRL 5 → 7/8)

- **AP1 – Anforderungs- & Governance-Framework (C&H, Lead: C&H)**
  Anforderungskatalog Kanzlei/Notariat, AI-Act-Risikoklassifikation, Schweigepflicht-/DSGVO-
  Konzept, Audit- und Nachvollziehbarkeitsanforderungen. → MS1: freigegebener Anforderungs-
  & Compliance-Rahmen (M6).

- **AP2 – Post-Training eines Open-Source-Nemotron-Modells zum Notar-KI-Modell (NVIDIA + Forschungspartner)**
  Basis: Open-Source-Nemotron. Post-Training (SFT/DPO/RAG) auf juristischen Texten &
  Notariatsvorlagen (anonymisierte C&H-Daten + öffentliche Rechtsquellen). Evaluation auf
  juristischen Benchmarks (Zitattreue, Halluzinationsrate, Legal-QA). Veröffentlichung der
  Methodik + nicht-sensibler Komponenten als Open Source. → MS2: getestetes Notar-KI-Modell TRL 6 (M15).

- **AP3 – Notar AI OS: lokale Inferenz- & Betriebsplattform (NVIDIA, Lead: NVIDIA)**
  On-Prem-Appliance: Triton Inference Server + TensorRT-LLM + NIM + NeMo Guardrails auf
  effizienter GPU; offene Dienst-Plattform ("OS") mit APIs, Guardrails, Audit-Logs;
  Lifecycle (Update, Monitoring, Modell-Austausch) ohne Datenabfluss.
  → MS3: betriebsfähiges Notar AI OS TRL 7 (M24).

- **AP4 – Notariats-KI-Dienste & Demonstrator (C&H + NVIDIA)**
  Dienste auf dem Notar AI OS: Beurkundungs-Entwurf, Vertragsprüfung, Register-/Norm-Recherche,
  Schriftsatz-Entwurf; Pilot im Kanzlei-/Notariats-Umfeld (C&H + Pilot-Notariat).
  → MS4: Demonstrator im Echtbetrieb TRL 8 (M30).

- **AP5 – Governance, Transfer, Spill-over, Open-Source-Verstetigung (sofware8 gGmbH, Lead: gGmbH; mit C&H)**
  Compliance-Dokumentation, Verwertungs- und Transferkonzept, wissenschaftliche Veröffentlichungen,
  Fortbildung für den Rechtssektor, Open-Source-Bereitstellung **aller** Komponenten über notariat8.de
  (NaC-Referenzsoftware, Post-Training-Methodik, Benchmarks, SBOM). → MS5: Abschluss/Verwertung (M36).

## 5. TRL-Pfad
- Start: TRL 5 (Komponenten im Labor: Inferenz-Stack + erstes Domänenmodell)
- Mitte: TRL 6/7 (Appliance im relevanten Umfeld / Kanzlei-Demonstrator)
- Ende: TRL 8 (Demonstrator im Echtbetrieb, zertifizierungsfähig)

## 6. Warum NVIDIA (US-DE-Entity) im „souverän"-Rahmen konsistent ist
- NVIDIA liefert die **offene Plattform** und das **Open-Source-Basismodell (Nemotron)**,
  beides offen lizenziert und in Europa verfügbar — *nicht* die Mandantendaten und nicht das
  post-trainierte Modell (das entsteht souverän im Konsortium).
- **Modell, Daten, Betrieb bleiben souverän** in europäischer Hand (C&H + europ. Partner),
  vor Ort, DSGVO-/AI-Act-konform.
- NVIDIA GmbH (DE) als Konsortiallead mit Niederlassung/Betriebsstätte in Deutschland.
- Open-Source-Nemotron + offene Stack-Komponenten sichern Unabhängigkeit (kein Vendor-Lock-in)
  und Verstetigung — das post-trainierte Notar-KI-Modell kann von Dritten nachgenutzt werden.

## 7. Budget (Speedboat, ca. 500 k€)

| Position (grob) | Lead | Anteil (ca.) |
|---|---|---|
| Open-Source-Nemotron-Integration + Post-Training-Pipeline | NVIDIA | ~55 % |
| DGX-Station-Plattform / Notar AI OS / Inferenz-Betrieb | NVIDIA | (in NVIDIA-Anteil) |
| Domäne Recht/Notariat, Use Cases, anonym. Daten, Governance/Compliance | C&H | ~25 % |
| NaC-Referenzsoftware, BPMN-Modellierung, wiss. Begleitung, Benchmarks, Transfer | sofware8 gGmbH | ~20 % |

- Förderquote: NVIDIA bis 55 %, C&H bis 60 % (KMU-Deckel), sofware8 gGmbH bis 100 % (nichtwirtschaftlich).
- Laufzeit: „Speedboat" — ggf. 24 statt 36 Monate (Richtlinie erlaubt agile/schnelle Vorhaben).

## 8. Anknüpfungspunkte an europäische Initiativen
- **8ra / IPCEI Cloud** — On-Prem-Appliance als Edge-Komponente eines europäischen
  Cloud-Edge-Continuums.
- **IPCEI-CIC** — Compute-Infrastruktur-Continuum; lokales Inferencing als Edge-Workload.
- **IPCEI AST** — (falls Hardware-Komponente adressiert wird) effiziente Beschleuniger.
