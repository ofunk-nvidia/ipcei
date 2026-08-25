# Technisches Konzept – Notar AI OS (Arbeitstitel)

> Souveränes lokales KI-Betriebssystem für Notariate / Rechtsanwälte
> Post-training eines Open-Source-Nemotron-Modells mit juristischen Texten & Vorlagen,
> betrieben als On-Premise-Inferenz-Plattform (Schweigepflicht / DSGVO / AI Act).

**Akronym-Vorschlag:** NAIOS  (Notar AI OS)  — alternativ SoLIA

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
 wird. Inferenz, Fine-Tuning und Betrieb erfolgen **vor Ort**; keine Mandantendaten
 verlassen das Haus. Die Plattform stellt KI-Dienste (Vertragsprüfung, Beurkundungs-Entwurf,
 Register-/Norm-Recherche) als „Apps" auf einem offenen OS bereit.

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
   [ (g) Cloud-Edge-Continuum: On-Prem-Appliance auf effizienter GPU (L4/L40S/RTX/DGX) ]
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
| **Christmann & Heise** (KMU) | Domäne Rechts/Notariat, Use Cases, anonymisierte juristische Texte/Vorlagen (Trainingsdaten), Governance, AI-Act/GDPR/Schweigepflicht-Compliance | (c), (f), (h) |
| _(offen)_ Forschungseinrichtung | Rechtsinformatik / KI & Recht, Post-Training-Evaluation, juristische Benchmarks, Veröffentlichungen | (c), (e), Transfer |

> Zusammenarbeitsbonus gesichert: KMU (C&H) beteiligt + grenzüberschreitend ausbaubar
> (Anbindung an europäische IPCEI-Teilnehmer / Rechtsinformatik-Partner).
> Open-Source-Bonus: NVIDIA-Stack (NeMo, Triton, TensorRT-LLM, NIM) + ggf. Rechts-Modell
> unter offener Lizenz (Prüfung mit C&H wegen Schweigepflicht-Daten).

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

- **AP5 – Governance, Transfer, Spill-over (C&H, Lead: C&H)**
  Compliance-Dokumentation, Verwertungs- und Transferkonzept, Veröffentlichungen,
  Fortbildung für den Rechtssektor, Open-Source-Bereitstellung der nicht-sensiblen
  Komponenten. → MS5: Abschluss/Verwertung (M36).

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

## 7. Anknüpfungspunkte an europäische Initiativen
- **8ra / IPCEI Cloud** — On-Prem-Appliance als Edge-Komponente eines europäischen
  Cloud-Edge-Continuums.
- **IPCEI-CIC** — Compute-Infrastruktur-Continuum; lokales Inferencing als Edge-Workload.
- **IPCEI AST** — (falls Hardware-Komponente adressiert wird) effiziente Beschleuniger.
