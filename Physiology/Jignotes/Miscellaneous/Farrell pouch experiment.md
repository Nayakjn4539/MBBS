---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1518
---

# Farrell pouch experiment

### Farrell Pouch Experiment and Gastric Secretion Models

The **Farrell pouch** is one of the classic experimental surgical models historically used to study the mechanisms of gastric acid secretion, specifically focusing on the gastric phase of digestion. 

To fully understand the Farrell pouch, it is best studied within the context of other gastric pouch experiments designed by early physiologists to isolate gastric juice collection. 

#### Types of Experimental Gastric Pouches
The gastric phase of gastric secretion was historically studied by creating five different types of isolated pouches in animal models:
1.  **Pavlov pouch**
2.  **Heidenhain pouch**
3.  **Bickel pouch**
4.  **Farrell pouch**
5.  **Ivy pouch**

#### The Farrell Pouch: Specifics
*(Please note: The specific anatomic and physiological details of the Farrell pouch are not explicitly detailed in the provided sources and should be independently verified).*
*   **Concept:** A Farrell pouch is a completely denervated and transplanted gastric pouch. 
*   **Mechanism:** By transplanting a piece of the stomach to a different anatomical location (such as the subcutaneous tissue) and establishing a completely new blood supply, physiologists ensured that the pouch had absolutely no connections to the [[enteric nervous system]] or the vagus nerve. 
*   **Physiological Significance:** When the main stomach was fed, the isolated Farrell pouch also secreted [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]]. This definitively proved the existence of blood-borne, humoral factors (such as the hormone [[gastrin]]) that regulate gastric secretion independent of neural pathways.

#### Comparison of the Major Gastric Pouches
To differentiate the neural and chemical factors regulating the stomach, different pouches were utilized based on their nerve and blood supply status.

| Type of Gastric Pouch | Innervation Status | Primary Physiological Purpose |
| :--- | :--- | :--- |
| **Pavlov pouch** | Intact nerve and blood supply | To study the combined effects of **neural (vagal)** and **chemical factors** on gastric secretion. |
| **Heidenhain pouch** | Denervated (nerves are cut) | To isolate and study the purely **chemical/hormonal factors** influencing gastric secretion. |
| **Farrell pouch** | Completely denervated and transplanted *(verified externally)* | To definitively prove that gastric secretion is stimulated by blood-borne factors (e.g., gastrin). |

> [!warning] Diagram Alert
> Flowchart illustrating the different gastric pouches (Pavlov, Heidenhain, Farrell) showing the presence or absence of vagal nerve innervation and systemic blood supply connecting to the isolated pouch.

#### Current Relevance
*   While these experimental designs were groundbreaking in discovering how gastrointestinal hormones and the vagus nerve control digestion, the **pouch experiment** is not performed nowadays. 
*   They are currently considered to be primarily of **academic and historical importance**. Modern medicine relies on [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]], biomarker assays, and molecular techniques to study gastric function.

#### 🧠 Mnemonic to Remember the 5 Classic Gastric Pouches
**P**hysiologists **H**ave **B**een **F**inding **I**nsights:
*   **P** = Pavlov pouch
*   **H** = Heidenhain pouch
*   **B** = Bickel pouch
*   **F** = Farrell pouch
*   **I** = Ivy pouch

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
