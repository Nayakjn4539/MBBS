---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 757
---

# Lafutidine

*Note: Specific detailed pharmacological properties of Lafutidine are not explicitly described in the provided sources beyond its classification as a drug for peptic ulcer disease. The following notes detail the general class properties of [[H2 receptor antagonists]] derived from the sources, supplemented with specific external information on Lafutidine's unique mechanisms where explicitly marked. Please independently verify the external information.*

### Classification & Overview
Lafutidine belongs to the class of **H2 receptor antagonists** (commonly known as **H2 blockers**) which are primarily used in the management of **[[peptic ulcer disease]]** and **[[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]]** (**GERD**). 

### Mechanism of Action
The action of Lafutidine is dual-fold, involving both classical receptor blockade (source-supported) and mucosal protection (external knowledge):

*   **Classical H2 Blockade (Source-Based):**
    *   Acts as a competitive antagonist of **[[histamine]]** at the **H2 receptors** located on the **[[parietal cells]]** of the **stomach**.
    *   Dose-dependently suppresses all phases of **gastric acid secretion** (basal, psychic, neurogenic, and gastric), with a particularly profound suppression of nocturnal **acid secretion**.
    *   Reduces the total volume of **gastric juice** and **[[pepsin]]** content.
    *   Attenuates the secretory response to other secretagogues (like **[[acetylcholine]]** and **[[gastrin]]**) because it removes the permissive amplifying role of **histamine**.
*   **Gastroprotective Effect (External Knowledge - Verify Independently):**
    *   Unlike older generation **H2 blockers**, Lafutidine exerts an additional cytoprotective effect. It stimulates **mucin secretion** and increases **gastric mucosal blood flow** mediated through the release of **calcitonin gene-related peptide** (**CGRP**) and **[[nitric oxide]]**. 

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanism of action of Lafutidine showing both classical H2 receptor blockade on parietal cells decreasing acid secretion and CGRP/Nitric Oxide mediated mucosal protection increasing mucus and blood flow

### Pharmacokinetics of H2 Blockers
*   **Absorption:** Adequately absorbed via the oral route.
*   **Metabolism:** Undergoes **first-pass hepatic metabolism**, which can reduce overall bioavailability.
*   **Distribution:** Highly hydrophilic in nature, resulting in poor penetration across the **Blood-Brain Barrier**, which minimizes central nervous system side effects. It crosses the **placenta** and is secreted in **[[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]**.
*   **Excretion:** Eliminated primarily unchanged via **urine** and **[[bile]]**; dosage reduction is generally necessary in patients with **[[Acute renal failure|renal failure]]**.

### Therapeutic Uses
*   **[[Peptic Ulcer Disease\|Peptic ulcer]]**: Highly effective for ulcer healing and preventing **gastric ulceration** induced by stress and ulcerogenic drugs (e.g., **NSAIDs** or **NSAIDs**).
*   **Gastroesophageal reflux disease** (**GERD**): Provides symptomatic relief and aids in the healing of esophageal lesions, although **[[proton pump inhibitors]]** (**PPIs**) are generally considered superior.
*   **[[Zollinger-Ellison syndrome]]**: Used to manage the extreme gastric hypersecretion associated with this condition.
*   **[[Aspiration pneumonia]] prophylaxis**: Used prior to prolonged **general anaesthesia** to reduce gastric acidity and volume.

### Adverse Effects
Modern **H2 receptor antagonists** are generally very safe and well-tolerated. 
*   The overall incidence of side effects is low and often comparable to placebo.
*   Common, mild adverse events include:
    *   **Headache**
    *   **Dizziness**
    *   Bowel disturbances such as **[[Epidemiology & control of acute diarrheal disease|diarrhea]]** or **[[constipation]]**
*   Does *not* interfere with normal **[[Vitamin B12|vitamin B12]]** absorption, preventing deficiency even after prolonged use.

### Clinical Comparison: H2 Blockers vs. Proton Pump Inhibitors

| Feature | **H2 Receptor Antagonists** (e.g., Lafutidine, Ranitidine) | **Proton Pump Inhibitors** (e.g., Omeprazole, Pantoprazole) |
| :--- | :--- | :--- |
| **Primary Target** | **H2 receptors** on **parietal cells** | **H+K+ ATPase** (**proton pump**) |
| **Acid Suppression Efficacy** | Inhibits 60–70% of 24-hour **acid output** | Suppresses 80–98% of 24-hour **acid output** at steady state |
| **Role in GERD** | Used for mild-to-moderate or nocturnal symptoms | **Drugs of choice** for severe or complicated cases |
| **Bleeding Peptic Ulcer** | Limited evidence for acute bleeding management | Intravenous formulation is preferred to facilitate clot formation |

### Mnemonic
To remember the common **H2 receptor antagonists**:
**"Find Cheap Remedies Later"**
*   **F** - **[[Famotidine]]**
*   **C** - **[[Cimetidine]]**
*   **R** - **[[Ranitidine]]**
*   **L** - **Lafutidine**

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
