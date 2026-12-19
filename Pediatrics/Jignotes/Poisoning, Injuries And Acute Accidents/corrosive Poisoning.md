---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 551
---

# corrosive Poisoning

[Context: Poisoning, Injuries And Acute Accidents]
corrosive Poisoning

### Overview of Corrosive Poisoning

Corrosive ingestion is a common pediatric emergency, particularly in toddlers who accidentally consume household cleaning products. The severity of the injury depends on the nature, concentration, and volume of the substance ingested. Corrosives are broadly classified into acidic and alkaline agents, each causing distinct pathophysiological damage.

#### Types of Corrosive Agents
*   **Alkalis:** Found in bleaching agents (sodium hypochlorite), drain cleaners, paint removing agents (sodium hydroxide/[[KOH Mount|potassium hydroxide]]), laundry/dishwasher detergents, and soaps.
*   **Acids:** Found in toilet bowl cleaners, batteries, and various household or industrial products.
*   **Others:** Phenol (used as an antiseptic).

---

### Pathophysiology

The mechanism of tissue destruction differs significantly between acids and alkalis:
*   **Alkalis:** Cause liquefaction necrosis. This allows the chemical to penetrate deeply into tissues, making alkalis particularly devastating to the esophagus.
*   **Acids:** Cause coagulation necrosis. This creates a protective eschar (scar) that typically limits deeper tissue penetration, but often leads to severe damage in the stomach followed by [[fibrosis]] and stricture formation.

> **Mnemonic:** 
> **A-C**cids = **C**oagulation necrosis 
> **A-L**kalis = **L**iquefaction necrosis

---

### Clinical Manifestations

#### Immediate Effects
*   **Gastrointestinal:** Burning pain at the site of ingestion/spill, excessive salivation (drooling), [[dysphagia]] (difficulty swallowing), odynophagia (painful swallowing), [[hematemesis]], and epigastric pain.
*   **Respiratory:** Laryngeal edema resulting in hoarseness of voice, [[stridor]], and [[Common Respiratory symptoms#Dyspnea|dyspnea]]. May progress to [[Hemodynamic Pulmonary Edema|pulmonary edema]] or chemical pneumonitis.
*   **Local Signs:** Presence of oral burns confirms ingestion but does not reliably predict the extent of downstream esophageal damage. 
*   **Severe Complications:** Risk of esophageal perforation or gastric perforation, potentially leading to mediastinitis or [[peritonitis]].

#### Delayed and Systemic Effects
*   **Delayed:** Esophageal stricture, laryngeal stricture, and pulmonary fibrosis.
*   **Systemic:** [[Metabolic acidosis]], hepatic dysfunction, and renal dysfunction.

---

### Diagnosis and Evaluation

*   **Imaging:** Chest radiograph and abdominal radiograph or [[Computed Tomographyscan|computed tomography]] (CT) are indicated to screen for esophageal perforation or intestinal perforation.
*   **Endoscopy:** Upper gastrointestinal endoscopy should be performed within 24 hours of ingestion to directly assess and grade the extent of the esophageal injury.
    *   *Contraindications to Endoscopy:* Hemodynamic compromise, evidence of peritonitis or mediastinitis, or cases of confirmed mild ingestion with normal oral/upper airways.

#### Zargar Classification of Corrosive Injury
Used during endoscopy to grade the severity of mucosal damage:

| Grade | Endoscopic Findings |
| :--- | :--- |
| **Grade 0** | Normal mucosa |
| **Grade 1** | Erythema, hyperemia |
| **Grade 2a** | Superficial ulceration, erosion, hemorrhage |
| **Grade 2b** | Grade 2a findings PLUS deep discrete or circumferential ulcers |
| **Grade 3a** | Scattered necrosis |
| **Grade 3b** | Extensive, circumferential necrosis of mucosa |

---

### Management Principles

> [!warning] Diagram Alert
> algorithm for the acute management of a child with corrosive ingestion

#### 1. Emergency and Supportive Care
*   **Observation:** All patients require admission and observation for at least 24 hours.
*   **Airway Protection:** Laryngeal edema can progress rapidly over minutes to hours. Elective intubation is prioritized if there is respiratory distress, hoarseness, or severe oral burns. The medical team must be prepared to perform an emergency tracheostomy or [[cricothyrotomy]] during intubation attempts.
*   *Note on Medications:* Intravenous corticosteroids or nebulized epinephrine have **no role** in reducing the need for intubation. Steroid treatment does not minimize the formation of scar tissue or strictures.

#### 2. Contraindicated Interventions
*   **DO NOT induce emesis.**
*   **DO NOT attempt neutralization.**
*   **DO NOT perform [[gastric lavage]] or insert a blind nasogastric tube.** These procedures dramatically increase the risk of mechanical injury and esophageal perforation.
    *   *Exception:* Gastric lavage may be considered ONLY in rare cases of ingestion of mercury chloride, zinc chloride, or phenol, where the profound systemic toxicity outweighs the risk of local perforation.

#### 3. Nutritional Management
Patients are initially kept nil per os (NPO) and managed with intravenous fluids. Subsequent nutrition depends on the Zargar classification grade:
*   **Grade 1 & 2a:** Allowed oral feeds.
*   **Grade 2b & 3a:** Enteral feeding via a nasogastric tube (must be placed under direct endoscopic vision).
*   **Grade 3b:** Fed via gastrostomy; some may require total parenteral nutrition (TPN) prior to gastrostomy placement.

#### 4. Stricture Management
*   **Dilatation Therapy:** For esophageal stricture, serial dilatation using bougies passed over endoscopically placed guidewires is performed 3 to 6 weeks after the injury.
*   **Surgery:** Esophageal replacement surgery (resection and esophageal bypass) is reserved for strictures refractory to repeated dilatations.

---

### Special Scenario: Button Batteries (Disc Batteries)

The widespread use of small electronic devices has increased the incidence of button battery ingestion.
*   **Toxicity Mechanism:** These batteries contain alkalis in high enough concentrations to cause severe caustic injuries (burns and pressure necrosis). They also contain mercuric oxide; however, upon leakage, it converts to elemental mercury, which is poorly absorbed and essentially non-toxic.
*   **Management:** 
    *   Most battery ingestions are benign and pass spontaneously through the GI tract without intervention.
    *   **Indications for Endoscopic Removal:** Batteries must be urgently removed by [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]] if they are lodged in the esophagus, or if they have been retained in the stomach for >3 hours.
    *   Evaluation and treatment of the resulting burns follow the same protocol as other alkali ingestions.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
