---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 804
---

# Cisapride

*Please note: The specific information regarding Cisapride is not from my sources and is drawn from general pharmacological knowledge. You may want to independently verify this information. General context regarding [[prokinetic drugs]] and gastrointestinal disorders is supported by the sources.*

### Cisapride 

#### Overview and Classification
Cisapride is a gastrointestinal prokinetic agent originally developed to treat [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) and gastroparesis. It acts primarily on the [[enteric nervous system]] to enhance gastrointestinal motility and accelerate [[gastric emptying]].

#### Mechanism of Action
*   **Primary Action:** Acts as a selective [[5-HT receptors and signaling mechanisms#5-HT4 Receptor|5-HT4 receptor]] agonist in the myenteric plexus of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Downstream Effect:** Activation of 5-HT4 receptors stimulates the release of [[acetylcholine]] from enteric neurons. 
*   **Physiological Result:** Increased acetylcholine enhances the tone of the [[lower esophageal sphincter]] (LES) and promotes coordinated [[peristalsis]] in the stomach and intestines.
*   **Central Nervous System (CNS):** Unlike [[metoclopramide]], cisapride does not cross the Blood-Brain Barrier and lacks dopamine D2 receptor antagonism; therefore, it does not produce extrapyramidal symptoms or central antiemetic effects.

> [!warning] Diagram Alert
> Flowchart illustrating 5-HT4 receptor activation on enteric neurons leading to acetylcholine release and subsequent smooth muscle contraction in the GI tract

#### Pharmacokinetics
*   **Absorption:** Rapidly absorbed after oral administration.
*   **Metabolism:** Extensively metabolized in the liver by the cytochrome P450 system, specifically the CYP3A4 isoenzyme.
*   **Excretion:** Excreted as inactive metabolites in both urine and feces.

#### Clinical Indications (Historical Use)
Before severe safety concerns restricted its use, cisapride was indicated for:
1.  **Gastroesophageal reflux disease (GERD):** To prevent reflux by increasing LES tone.
2.  **Diabetic gastroparesis:** To accelerate delayed gastric emptying.
3.  **Intestinal pseudo-obstruction**: To stimulate bowel motility.
4.  **Chronic severe dyspepsia** and **[[constipation]]**.

#### Adverse Effects & Toxicity
*   **Gastrointestinal:** Abdominal cramps, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and borborygmi (due to exaggerated prokinetic pharmacodynamics).
*   **Cardiovascular Toxicity (Black Box Warning):** Cisapride blocks the hERG potassium channel (rapid delayed rectifier potassium channel) in the myocardium. 
    *   This leads to **QTc interval prolongation**.
    *   Prolonged QT predisposes patients to lethal [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]], most notably **Torsades de pointes** and ventricular fibrillation.

#### Contraindications & Drug Interactions
Due to its metabolism via CYP3A4, co-administration with CYP3A4 inhibitors leads to toxic accumulation of cisapride, drastically increasing the risk of fatal arrhythmias.

**Mnemonic to remember interacting CYP3A4 inhibitors:**
**"Don't put Cisapride on the MAP-G"**
*   **M**acrolides (e.g., [[erythromycin]], [[clarithromycin]])
*   **A**zole antifungals (e.g., [[ketoconazole]], [[itraconazole]])
*   **P**rotease inhibitors (e.g., [[ritonavir]], [[indinavir]])
*   **G**rapefruit juice

#### Comparison with Other Prokinetics

| Feature | Cisapride | Metoclopramide | [[Domperidone]] |
| :--- | :--- | :--- | :--- |
| **Primary Target** | 5-HT4 receptor agonist | D2 receptor antagonist & 5-HT4 receptor agonist | D2 receptor antagonist |
| **Crosses BBB?** | No | Yes | No (minimal) |
| **Antiemetic Effect** | No | Yes (Central action at CTZ) | Yes (Acts at CTZ outside BBB) |
| **Major Side Effect** | Torsades de pointes (Fatal arrhythmias) | Extrapyramidal symptoms (e.g., tardive dyskinesia) |[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] (e.g., galactorrhea) |

#### Current Regulatory Status
Due to the high risk of life-threatening cardiotoxicity, cisapride has been withdrawn from the general market in most countries. It is currently available only through strictly regulated, limited-access compassionate use programs for patients with severe GI motility disorders who have failed all other therapies.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
