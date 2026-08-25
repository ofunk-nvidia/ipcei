# Technisches Konzept – SoLIA (Arbeitstitel)

> Souveräne lokale KI-Inferenz für notarielle und anwaltliche Anwendungen
> On-Premise-Inferenzsystem für vertrauenswürdige KI im Rechtswesen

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

**Lokale On-Premise-KI-Inferenz** — ein appliance-artiges Inferenzsystem, das in der
Kanzlei/im Notariat steht, dort auf europäischen/open-source KI-Basismodellen aufsetzt und
um ein sektorspezifisches Rechts-KI-Modell ergänzt wird. Keine Mandantendaten verlassen das
Haus; Inferenz, Fine-Tuning und Betrieb erfolgen vor Ort.

Architektur-Skizze (Value-Chain-orientiert):

```
[ Mandantendaten (Kanzlei/Notariat) ]           ← bleiben vor Ort
              │
   [ (a) Datenverarbeitung: Erfassung, Anonymisierung, Vektorisierung ]
              │
   [ (c) Souveränes sektorspezifisches Rechts-Modell (fine-tuned, DSGVO/AI-Act-konform) ]
              │
   [ (d) KI-Bereitstellung & -Betrieb: lokales Inferenz, Lifecycle, Monitoring, Updates ]
              │  (NVIDIA-Stack: Triton, TensorRT-LLM, NIM, NeMo Guardrails)
   [ (g) Cloud-Edge-Continuum: On-Prem-Appliance auf effizienter GPU (L4/L40S/RTX/DGX) ]
              │
   [ (f) KI-Dienste: Vertragsprüfung, Recherche, Entwurf, Norm-Monitoring ]
              │
   [ (h) Governance/Trustworthy AI: AI-Act-Klassifikation, Audit-Logs, Schweigepflicht-Schutz (C&H) ]
```

## 3. Rollen im Konsortium (Vorschlag)

| Partner | Rolle | Value-Chain-Stufe |
|---------|-------|-------------------|
| **NVIDIA GmbH** (Konsortiallead) | Inferenz-Plattform (HW+SW-Stack), Open-Source-Komponenten, Energieeffizienz, Lifecycle/Betrieb | (d), (e), (g) + Förderziel (e) |
| **Christmann & Heise** (KMU) | Domäne Rechts/Notariat, Use Cases, (anonymisierte) Trainings-/Testdaten, Governance, AI-Act/GDPR/Schweigepflicht-Compliance | (c), (f), (h) |
| _(offen)_ Forschungseinrichtung | Rechtsinformatik / KI & Recht, Modell-Evaluation, Benchmark juristischer Aufgaben, Veröffentlichungen | (c), (e), Transfer |

> Zusammenarbeitsbonus gesichert: KMU (C&H) beteiligt + grenzüberschreitend ausbaubar
> (Anbindung an europäische IPCEI-Teilnehmer / Rechtsinformatik-Partner).
> Open-Source-Bonus: NVIDIA-Stack (NeMo, Triton, TensorRT-LLM, NIM) + ggf. Rechts-Modell
> unter offener Lizenz (Prüfung mit C&H wegen Schweigepflicht-Daten).

## 4. Arbeitspakete (Vorschlag, TRL 5 → 7/8)

- **AP1 – Anforderungs- & Governance-Framework (C&H, Lead: C&H)**
  Anforderungskatalog Kanzlei/Notariat, AI-Act-Risikoklassifikation, Schweigepflicht-/DSGVO-
  Konzept, Audit- und Nachvollziehbarkeitsanforderungen. → MS1: freigegebener Anforderungs-
  & Compliance-Rahmen (M6).

- **AP2 – Souveränes Rechts-KI-Modell (NVIDIA + Forschungspartner)**
  Auswahl/Basis-Open-Source-LLM (europäisch, z.B. Mistral/Llama-Derivat), Fine-Tuning auf
  juristischer Domäne (anonymisierte C&H-Daten + öffentliche Rechtsquellen), Evaluierung auf
  juristischen Benchmarks. → MS2: getestetes Domänenmodell TRL 6 (M15).

- **AP3 – Lokale Inferenz- & Betriebsplattform (NVIDIA, Lead: NVIDIA)**
  On-Prem-Appliance: Triton Inference Server + TensorRT-LLM + NIM + NeMo Guardrails auf
  effizienter GPU; Lifecycle (Update, Monitoring, Modell-Austausch) ohne Datenabfluss.
  → MS3: betriebsfähige Appliance TRL 7 (M24).

- **AP4 – KI-Dienste & Demonstrator (C&H + NVIDIA)**
  Vertragsprüfung, juristische Recherche, Schriftsatz-Entwurf, Norm-Monitoring; Pilot im
  Kanzlei-/Notariats-Umfeld. → MS4: Demonstrator im Echtbetrieb TRL 8 (M30).

- **AP5 – Governance, Transfer, Spill-over (C&H, Lead: C&H)**
  Compliance-Dokumentation, Verwertungs- und Transferkonzept, Veröffentlichungen,
  Fortbildung für den Rechtssektor, Open-Source-Bereitstellung der nicht-sensiblen
  Komponenten. → MS5: Abschluss/Verwertung (M36).

## 5. TRL-Pfad
- Start: TRL 5 (Komponenten im Labor: Inferenz-Stack + erstes Domänenmodell)
- Mitte: TRL 6/7 (Appliance im relevanten Umfeld / Kanzlei-Demonstrator)
- Ende: TRL 8 (Demonstrator im Echtbetrieb, zertifizierungsfähig)

## 6. Warum NVIDIA (US-DE-Entity) im „souverän"-Rahmen konsistent ist
- NVIDIA liefert die **offene Plattform** (Open-Source-Stack, offene Standards), die in
  Europa verfügbar und betreibbar ist — *nicht* die Daten oder das Modell.
- **Modell, Daten, Betrieb bleiben souverän** in europäischer Hand (C&H + europ. Partner),
  vor Ort, DSGVO-/AI-Act-konform.
- NVIDIA GmbH (DE) als Konsortiallead mit Niederlassung/Betriebsstätte in Deutschland.
- Open-Source-Komponenten sichern Unabhängigkeit (kein Vendor-Lock-in) und Verstetigung.

## 7. Anknüpfungspunkte an europäische Initiativen
- **8ra / IPCEI Cloud** — On-Prem-Appliance als Edge-Komponente eines europäischen
  Cloud-Edge-Continuums.
- **IPCEI-CIC** — Compute-Infrastruktur-Continuum; lokales Inferencing als Edge-Workload.
- **IPCEI AST** — (falls Hardware-Komponente adressiert wird) effiziente Beschleuniger.
