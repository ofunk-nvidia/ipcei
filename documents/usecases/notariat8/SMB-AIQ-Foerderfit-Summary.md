# SMB Decision Summary: AI-Q, NaC und Christmann & Heise

**Stand:** 18. September 2026
**Entscheidungsfrage:** Kann eine Lösung aus NaC, NVIDIA AI-Q/NeMo Agent Toolkit, drei bis vier großen lokalen GPU-Workstations, einer Azure-basierten Control-Plane und einem Codex-Entwicklungsbudget als förderfähiges Vorhaben positioniert werden?

## Kurzurteil

**Ja, grundsätzlich - aber nur als klar abgegrenztes Forschungs-, Entwicklungs- und Pilotvorhaben.** Die Kombination ist fachlich anschlussfähig an IPCEI-AI und möglicherweise ergänzend an das neue IPCEI-CIC. Nicht förderfähig beziehungsweise nicht überzeugend wäre eine Skizze, die im Kern lediglich drei bis vier GPU-Workstations, Azure-Guthaben und Codex-Nutzung finanzieren soll.

Der förderfähige Kern muss lauten:

> Entwicklung und Erprobung einer offenen, revisionsfähigen und datensouveränen Cloud-Edge-Plattform für notarielle KI-Prozesse, bei der NaC die fachliche Control- und Governance-Schicht bildet, NVIDIA AI-Q/NeMo Agent Toolkit agentische Workflows orchestriert, Microsoft 365 und Azure die zentrale Identitäts-, Integrations- und Metadatenebene bereitstellen und drei bis vier lokale GPU-Knoten geschützte Inferenz und Evaluation nahe an den Mandatsdaten ausführen.

Die GPU-Systeme sind dabei **Versuchs-, Edge- und Demonstratorknoten**, nicht der Projektzweck. Azure-Credits sind ein Beitrag zur Pilotierung, aber kein ersatzweise abrechenbarer Kostenblock. Das Codex-Budget ist ein Entwicklungswerkzeug-Budget mit nachvollziehbaren Arbeitspaketen, Ergebnissen und Sicherheitsgrenzen - kein pauschaler Innovationstopf.

## Entscheidungsempfehlung

**GO für eine fokussierte Fördervorbereitung**, wenn innerhalb der nächsten zwei Wochen folgende Voraussetzungen erfüllt werden:

1. Zwei konkrete notarielle Pilotprozesse werden verbindlich ausgewählt.
2. Christmann & Heise bestätigt Pilotrolle, Nutzer, Datenklassen und lokalen Installationsort.
3. Für jeden der drei bis vier GPU-Knoten werden Standort, Zweck, Betreiber und Auslastungsmodell festgelegt.
4. Es wird entschieden, welche Control-Plane-Funktionen in Azure und welche zwingend lokal beziehungsweise on-premise laufen.
5. Eine belastbare Kostenplanung trennt Personal, Hardwareabschreibung, Cloudbetrieb, Software/API-Nutzung, externe Leistungen und Eigenanteile.
6. Mindestens ein weiterer Pilot- oder Transferpartner wird benannt, damit das Vorhaben nicht wie eine Einzellösung für eine Kanzlei wirkt.
7. AI-Q/NeMo wird in einem synthetischen End-to-End-Prototyp tatsächlich ausgeführt und evaluiert.

**NO-GO** für eine sofortige Einreichung auf Grundlage des heutigen Textes. Architektur-Fit und Förderidee sind vorhanden; Implementierungsnachweis, belastbarer Finanzierungsplan, Partnerzusagen und quantitative KPIs fehlen noch.

## Ergebnis des AI-Q-Fit-Checks

**Begriffliche Abgrenzung:** Das frühere `aiq`-Kommando und das Paket `aiqtoolkit` wurden im allgemeinen Agenten-Toolkit in `nat` beziehungsweise `nvidia-nat` umbenannt. Der aktuelle **AI-Q Blueprint** ist davon zu unterscheiden: Er ist vor allem ein selbst hostbares, zitierfähiges Deep-Research-System auf Basis des NeMo Agent Toolkit. Für NaC sollte daher NeMo Agent Toolkit/NAT die generische Runtime- und MCP-Schicht bilden; der AI-Q Blueprint ist besonders für juristische Recherche, Quellenarbeit und begründete Research-Berichte interessant.

### Was AI-Q sinnvoll beiträgt

NVIDIA AI-Q ist als offene Referenzarchitektur für citation-backed Research und das NeMo Agent Toolkit als allgemeine agentische Runtime grundsätzlich gut geeignet, um NaC um folgende Fähigkeiten zu ergänzen:

- konfigurierbare agentische Workflows und Tool-Aufrufe,
- MCP-Anbindung an NaC-, Microsoft-365- und lokale Workstation-Werkzeuge,
- Anschluss an lokal bereitgestellte Modelle über NIM, vLLM oder OpenAI-kompatible Endpunkte,
- Evaluation anhand kuratierter Testdaten,
- Profiling von Laufzeit, Tokenverbrauch und Werkzeugaufrufen,
- OpenTelemetry-kompatible Beobachtbarkeit,
- containerisierte Bereitstellung über Docker Compose oder Kubernetes/Helm,
- reproduzierbare, versionierbare Workflow-Konfiguration.

Diese Eigenschaften sind für eine Förderskizze wertvoll, weil sie aus einer allgemeinen KI-Idee ein messbares Entwicklungsprogramm machen: Workflowqualität, Zitattreue, Laufzeit, Energieverbrauch, Kosten und menschliche Freigaben können systematisch getestet werden.

### Was AI-Q nicht löst

AI-Q ist keine fertige notarielle Fachanwendung und darf nicht zur fachlichen Wahrheit werden. Es ersetzt insbesondere nicht:

- NaC-Prozess- und Governance-Regeln,
- Rollen-, Akten-, Zweck- und Vertretungsgates,
- menschliche notarielle Freigaben,
- revisionsfähige Ereignis- und Freigabenachweise,
- Microsoft-365-/Entra-Berechtigungssteuerung,
- Datenklassifikation und Löschkonzept,
- lokale Kartenleser-, XNP-, Scanner- und Word-Integration,
- die rechtliche und fachliche Bewertung eines Ergebnisses.

Die richtige Rollenverteilung ist daher:

| Baustein | Rolle im Vorhaben |
| --- | --- |
| NaC | Fachliche Prozess-, Governance-, Audit- und Freigabelogik |
| NeMo Agent Toolkit / NAT | Agentische Orchestrierung, MCP-Tool-Calling, Evaluation und Profiling |
| AI-Q Blueprint | Optionale Research-Schicht für quellengebundene juristische Recherche und Berichtserstellung |
| Azure / Microsoft 365 | Entra-Identität, Teams/SharePoint-Oberfläche, BFF/API, Metadaten, Jobs und gegebenenfalls unveränderliche Evidence-Kopie |
| Lokale GPU-Workstations | Geschützte Inferenz, Modellvergleich, Evaluation und lokale Dokumentnähe |
| Codex | Entwicklungs-, Review-, Test- und Dokumentationswerkzeug; keine produktive Fachentscheidung |
| Christmann & Heise | Domänenverantwortung, Prozessauswahl, Pilotbetrieb, fachliche Abnahme und Governance |
| sofware8 gGmbH / notariat8.de | Open-Source-Referenz, NaC-Weiterentwicklung, Transfer, Dokumentation und Community |

### Aktueller Reifegrad

NaC enthält bereits eine ausführliche Zielarchitektur, in der NeMo Agent Toolkit beziehungsweise AI-Q als produktive agentische Runtime vorgesehen ist. Auch Azure-BFF-, Entra-, Graph-, SharePoint- und WORM-Bausteine sind im Repository vorbereitet.

Der AI-Q-/NeMo-Teil ist aktuell jedoch überwiegend **Architektur, Vertrag und Validator**, nicht ausgeführte Produktintegration:

- kein lokal installiertes `nat`-Kommando und kein über `AIQ_SERVER_URL` konfigurierter AI-Q-Server im geprüften IPCEI-Workspace,
- keine deklarierte `nvidia-nat`-/AI-Q-Laufzeitabhängigkeit im NaC-Paketbestand,
- kein nachgewiesener AI-Q-End-to-End-Lauf gegen einen NaC-MCP-Server,
- kein Förder-KPI-Datensatz mit wiederholbarer `nat eval`-Messung.

Der nächste technische Nachweis sollte daher ein kleiner synthetischer Pilot sein: ein notarieller Vorgang, ein read-only NaC-MCP-Tool, ein lokaler Modellendpunkt, ein Human-in-the-loop-Gate und ein Evaluationsdatensatz. Erst dieser Nachweis macht aus dem Architekturentscheid einen belastbaren Förderbaustein.

## Vorgeschlagenes Lösungsbild

### Zentrale Ebene

Eine schlanke zentrale Control- und Integrationsschicht übernimmt:

- Entra-ID-Authentisierung und Tenant-Bindung,
- Rollen-, Akten- und Zweckprüfung,
- Workflow- und Job-Metadaten,
- signierte Dispatch-Aufträge an lokale GPU-Knoten,
- Status, Monitoring und Kostenmessung,
- SharePoint-/Teams-Integration,
- Audit-Anker und gegebenenfalls Azure Blob Immutable Storage,
- keine pauschale Speicherung roher Mandatsdokumente.

Vor einer Antragstellung muss entschieden werden, ob Azure nur BFF, Integration und Evidence hostet oder auch die autoritative Workflow-Control-Plane. Die aktuelle NaC-Zielarchitektur ist an dieser Stelle überwiegend on-prem-first. Eine Azure-Control-Plane wäre eine bewusste Architekturänderung und muss mit Datenschutz, AVV, Exit, Mandantenfähigkeit, RPO/RTO und Portabilität begründet werden.

### Drei bis vier lokale GPU-Knoten

Ein plausibles Pilotbild wäre:

1. **C&H-Pilotknoten:** lokale Inferenz und Dokumentarbeit im realen Kanzlei-/Notariatsumfeld.
2. **Entwicklungs- und Integrationsknoten:** NaC-, MCP-, Modell- und Workflow-Entwicklung mit synthetischen Daten.
3. **Evaluations-/Redundanzknoten:** reproduzierbare Benchmarks, Failover- und Updateversuche.
4. **Optionaler Transferknoten:** zweites Notariat, Hochschule oder europäischer Partner zur Übertragbarkeitsprüfung.

Jeder Knoten braucht einen eigenen Förderzweck, einen Betreiber, eine Datenklasse, einen Messplan und ein Nutzungsmodell. Vier gleichartige Systeme ohne unterschiedliche Versuchsaufgabe wären schwerer zu begründen.

### Christmann-Heise.de

Die öffentliche Website ist **nicht** der technische Förderkern und sollte keine Mandatsdaten oder produktive AI-Q-Laufzeit hosten. Sie kann sinnvoll dienen als:

- öffentliche Projekt- und Transparenzseite,
- Zugang zu synthetischen Demonstrationen,
- Veröffentlichungs- und Transferkanal,
- Informationsangebot für Pilotinteressenten,
- Dokumentation von Open-Source-Ergebnissen und Veranstaltungen.

Die eigentliche Lösung ist NaC mit den lokalen GPU-Knoten und der geschützten Control-Plane. Christmann-Heise.de ist die öffentliche Transferkante.

## Förderfit

### IPCEI-AI: guter Fit für Software, Agentik und Pilot

Der Ansatz adressiert mehrere Fördergegenstände gleichzeitig:

- sektorspezifische KI-Modelle und Dienste,
- KI-Bereitstellung und -Betrieb über den Lebenszyklus,
- offene Plattformen und Open-Source-Komponenten,
- Cloud-Edge-Technologien,
- Demonstratoren beziehungsweise Pilotanlagen,
- Governance, Kompetenzaufbau und Transfer.

Die aktuelle Richtlinie verlangt jedoch ein hochinnovatives, anwendungsnahes F&E-Vorhaben im Regelfall TRL 5 bis 8, einen detaillierten Arbeits- und Finanzierungsplan, Markt- und Wettbewerbsabgrenzung, Verwertung, Spill-over sowie die nachweisliche Finanzierung der Eigenanteile. Ein reiner Beschaffungsantrag erfüllt das nicht.

### IPCEI-CIC: mögliche ergänzende Spur für die GPU-Knoten

Das am 11. September 2026 gestartete IPCEI-CIC-Interessenbekundungsverfahren zielt auf verteilte, vernetzte Edge-Rechenknoten für industrielle und besonders datenschutzkritische KI-Anwendungen. Die Frist ist nach BMWE-Angaben der **16. Oktober 2026**.

Die drei bis vier GPU-Workstations passen thematisch besser in diese Spur, wenn sie nicht als isolierte PCs, sondern als standardisierte, interoperable und übertragbare Edge-Knoten beschrieben werden. Dafür müssten unter anderem Remote-Orchestrierung, Messbarkeit, sichere Mandantentrennung, Portabilität, Energie- und Auslastungsdaten sowie ein grenzüberschreitender beziehungsweise europäischer Integrationspfad gezeigt werden.

Ein Kleinverbund mit nur einer Kanzlei dürfte für ein IPCEI-CIC-Hauptprojekt voraussichtlich zu schmal sein. Strategisch sinnvoller ist entweder eine Partnerrolle in einem größeren CIC-Konsortium oder ein klar komplementäres IPCEI-AI-Vorhaben, das seine GPU-Knoten an eine größere europäische Edge-Infrastruktur anschließt.

### Empfohlene Förderstrategie

| Spur | Inhalt | Empfehlung |
| --- | --- | --- |
| IPCEI-AI | NaC, AI-Q/NeMo, notarielle Workflows, Open Source, Evaluation, Pilot und Transfer | Primäre Spur |
| IPCEI-CIC | Standardisierte und vernetzte GPU-Edge-Knoten | Sofortige Partner-/Konsortialprüfung wegen Frist 16.10.2026 |
| Eigen-/Partnerbeiträge | Azure-Credits, bestehende M365-Lizenzen, vorhandene Entwicklung und Pilotzugang | Als Beitrag transparent ausweisen; nicht als fiktive förderfähige Kosten ansetzen |
| Förderbudget | Personal, projektbezogene Hardware-Wertminderung, direkt zurechenbare Cloud-/API-/Softwarekosten, externe Leistungen | Mit Projektträger und Förderberatung kostenartenbezogen validieren |

## Einordnung der gewünschten Kostenblöcke

### GPU-Workstations

Grundsätzlich plausibel, wenn die Systeme für das Vorhaben genutzt werden. Nach der IPCEI-AI-Richtlinie sind bei Instrumenten und Ausrüstung grundsätzlich nur die projektbezogene Nutzung beziehungsweise Wertminderung während der Projektlaufzeit beihilfefähig, sofern die Geräte nicht ausschließlich während ihrer gesamten Lebensdauer für das Projekt genutzt werden. Benötigt werden Angebote, Nutzungsdauer, Auslastung, Abschreibungslogik, Standort und Zweck je System.

### Azure-Credits

Credits reduzieren reale Ausgaben und helfen beim Pilot. Sie sollten als vorhandener Unterstützungsbeitrag mit Betrag, Laufzeit, zulässigen Diensten und Ablaufdatum dokumentiert werden. Kosten, die vollständig durch kostenlose Credits gedeckt werden, sollten nicht zusätzlich als zahlungswirksame Projektkosten eingeplant werden. Entscheidend ist außerdem ein nachhaltiger Betrieb nach Auslaufen der Credits.

### Codex-Budget

Ein Codex-Budget ist als direkt zurechenbare Entwicklungs- und Testressource grundsätzlich argumentierbar, wenn es präzise beschrieben wird, zum Beispiel für:

- NaC- und MCP-Implementierung,
- Architektur- und Code-Reviews,
- Test- und Evaluationsautomatisierung,
- Sicherheits- und Datenschutzprüfungen,
- Dokumentation, SBOM/AI-SBOM und Open-Source-Release-Vorbereitung.

Nicht ausreichend wäre die Position „Codex-Budget für Weiterentwicklung“ ohne Mengengerüst. Benötigt werden Nutzerzahl, Laufzeit, erwartete Nutzung, Kostengrenze, zugehörige Arbeitspakete, Datenschutzgrenzen und messbare Ergebnisse. Codex darf außerdem nicht als unverzichtbare produktive Runtime oder fachlicher Entscheider dargestellt werden.

## Minimales förderfähiges Pilotprogramm

### AP1 - Architektur, Datenschutz und Governance

- verbindliche Cloud-/Edge-Systemgrenze,
- Datenklassen und Datenfluss,
- Rollen-, Akten-, Zweck- und Freigabemodell,
- AI-SBOM, Lizenz- und Exit-Matrix,
- Betriebs- und Löschkonzept.

### AP2 - NaC-Control-Plane und MCP

- NaC-Workflow-MCP,
- Access-/Grant-MCP,
- Audit-/Evidence-MCP,
- Azure-/M365-BFF,
- deterministische Prozess- und Human-in-the-loop-Gates.

### AP3 - AI-Q/NeMo-Integration

- versionierter AI-Q/NeMo-Workflow,
- lokaler Modellendpunkt,
- Evaluation und Profiling,
- gesicherte Logs ohne Mandatsinhalte,
- reproduzierbares Deployment.

### AP4 - GPU-Edge-Pilot

- Aufbau von drei, optional vier unterschiedlich begründeten Knoten,
- Dispatch, Update, Monitoring und Failover,
- Energie-, Kosten-, Latenz- und Auslastungsmessung,
- Offline-/Degraded-Mode und Wiederanlauf.

### AP5 - Zwei notarielle Use Cases

- zum Beispiel quellengebundene Dokumentprüfung und strukturierte Entwurfsvorbereitung,
- ausschließlich mit synthetischen beziehungsweise rechtlich freigegebenen Testdaten bis zum Pilot-Gate,
- fachliche Bewertung durch C&H,
- kein automatischer notarieller Rechtsakt.

### AP6 - Open Source, Transfer und Verwertung

- veröffentlichbare NaC-, MCP-, Evaluations- und Deployment-Artefakte,
- Betreiber- und Exit-Dokumentation,
- Transfer über notariat8.de und christmann-heise.de,
- zweiter Pilot-/Transferpartner,
- Geschäftsmodell für Integration, Betrieb, Support und Schulung.

## Pflicht-KPIs

- zwei vollständig definierte und pilotierte notarielle Prozesse,
- drei bis vier betriebsbereite GPU-Edge-Knoten mit klaren Rollen,
- null unautorisierte Übertragung von Mandatsinhalten an zentrale Dienste,
- messbare Zitattreue und Halluzinationsquote auf einem freigegebenen Testset,
- End-to-End-Latenz und Verfügbarkeit je Pilotprozess,
- Energieverbrauch und Kosten je Workflow beziehungsweise Modelllauf,
- dokumentierter Wiederanlauf nach Ausfall eines lokalen Knotens,
- vollständige Nachvollziehbarkeit von Tool-Aufruf, Freigabe und Ergebnis,
- mindestens ein zweiter Pilot- oder Transferpartner,
- veröffentlichte Open-Source-Artefakte und dokumentierter Weiterbetrieb nach Förderende.

Die konkreten Zielwerte dürfen nicht erfunden werden. Sie müssen nach einem Baseline-Lauf festgelegt und anschließend in der Skizze verbindlich gemacht werden.

## Unmittelbar benötigte Entscheidungen

1. Welche zwei notariellen Prozesse werden Pilot-Use-Cases?
2. Welche drei beziehungsweise vier Standorte erhalten einen GPU-Knoten?
3. Welche Workstation-Klasse und welches Mengengerüst sind vorgesehen?
4. Welche Funktionen der Control-Plane dürfen in Azure laufen?
5. Dürfen Rohdokumente Azure jemals erreichen, oder ausschließlich Metadaten und verschlüsselte Pointer?
6. Wie hoch sind Azure-Credits, Laufzeit und Ablaufdatum?
7. Welche Codex-Nutzer, Laufzeit und Kostengrenze werden benötigt?
8. Welcher zweite Pilot- oder europäische Partner kann bis zur Einreichung schriftlich eingebunden werden?
9. Welche Eigenanteile können die Partner nachweislich tragen?
10. Wer übernimmt Projektleitung, kaufmännische Verantwortung und spätere Betriebsverantwortung?

## Management-Fazit

**Die Lösung ist förderstrategisch plausibel und technisch anschlussfähig, wenn sie als offene Cloud-Edge-F&E-Plattform für regulierte notarielle Prozesse formuliert wird.** NaC liefert bereits einen ungewöhnlich starken Governance- und Prozesskern; AI-Q/NeMo kann daraus eine messbare agentische Runtime machen. Christmann & Heise liefert den realen Pilot- und Abnahmekontext. Die lokalen GPU-Systeme schaffen den geschützten Edge-Betrieb, Azure stellt die zentrale Integrations- und Steuerungsebene bereit, und Codex beschleunigt die nachvollziehbare Entwicklung.

Die Förderchance hängt jedoch nicht an der Produktliste, sondern an vier Nachweisen: **echte Innovation, klarer europäischer Mehrwert, belastbare Partner- und Eigenfinanzierung sowie messbare Pilotresultate**. Ohne diese Nachweise ist es ein IT-Beschaffungsprojekt. Mit ihnen kann es ein überzeugendes IPCEI-AI-assoziiertes Vorhaben und gegebenenfalls ein Anwendungs-/Partnerbeitrag zum IPCEI-CIC werden.

## Quellen und Prüfgrundlage

- Bundesanzeiger, BAnz AT 27.07.2026 B1, Förderrichtlinie IPCEI-AI, insbesondere Nummern 2, 3, 4, 5.2 bis 5.5 sowie 7.2 bis 7.4.
- BMWE-Informationsveranstaltung zur IPCEI-AI-Förderrichtlinie vom 14. Juli 2026.
- [BMWE: IPCEI Künstliche Intelligenz](https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Dossier/ipcei-ai.html)
- [BMWE: Ziele des IPCEI-AI](https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Dossier/IPCEI-AI/ipcei-ai-ziele.html)
- [BMWE: IPCEI-CIC - verteiltes Rechen-Kontinuum](https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Dossier/ipcei-cic.html)
- [BMWE: Interessenbekundungsverfahren für KI-Rechenknoten, 11. September 2026](https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Pressemitteilungen/2026/09/20260911-ki-rechenknoten-ipcei-cic.html)
- [NVIDIA AI-Q Blueprint](https://docs.nvidia.com/aiq-blueprint/latest/index.html)
- [NVIDIA NeMo Agent Toolkit](https://docs.nvidia.com/nemo/agent-toolkit/latest/)
- [NVIDIA NeMo Agent Toolkit - Evaluation](https://docs.nvidia.com/nemo/agent-toolkit/latest/workflows/evaluate.html)
- NaC-Zielarchitektur: `docs/de/architecture/nemo-agent-toolkit-aiq-m365.md` und `docs/de/architecture/microsoft-first-onprem-target-architecture.md` im NaC-Repository.

**Hinweis:** Dies ist eine technische und förderstrategische Vorprüfung, keine Förderzusage oder beihilfe-, steuer- beziehungsweise rechtsberatende Stellungnahme. Kostenarten, Förderquoten, Kumulation, KMU-Status und die Behandlung von Credits beziehungsweise Software-/API-Budgets müssen vor Einreichung mit Projektträger und fachkundiger Förderberatung bestätigt werden.

