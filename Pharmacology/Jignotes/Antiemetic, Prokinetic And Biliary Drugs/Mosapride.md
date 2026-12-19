---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 805
---

# Mosapride

*Note: The specific details regarding Mosapride are not contained within the provided sources. The following information is drawn from general pharmacological knowledge, and you may want to independently verify it.*

### **Overview of Mosapride**
Mosapride is a modern, selective prokinetic agent belonging to the benzamide class. It is widely used in the management of upper gastrointestinal motility disorders. Unlike older prokinetics (e.g., [[cisapride]]), it lacks significant affinity for dopamine D2 receptors and does not block potassium channels in the heart, giving it a highly favorable safety profile.

### **Mechanism of Action**
*   **Primary Action:** It acts as a selective 5-HT4 receptor agonist located in the myenteric plexus (part of the [[enteric nervous system]]) of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Neurotransmitter Release:** Activation of these receptors facilitates the release of [[acetylcholine]] from enteric nerve endings.
*   **Motility Enhancement:** The increased acetylcholine binds to [[muscarinic receptors]] on the smooth muscle cells, leading to enhanced [[peristalsis]], accelerated [[gastric emptying]], and increased lower esophageal sphincter tone.
*   **Metabolite Activity:** Its major active metabolite, des-4-fluorobenzyl mosapride, acts as a weak 5-HT3 receptor antagonist, which may contribute to a mild antiemetic effect.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of mosapride at the 5-HT4 receptor in the myenteric plexus, leading to acetylcholine release and subsequent smooth muscle contraction

### **Pharmacokinetics**
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Rapidly absorbed from the gastrointestinal tract after oral administration. |
| **Metabolism** | Extensively metabolized in the liver primarily by the cytochrome P450 enzyme CYP3A4. |
| **Active Metabolite**| Des-4-fluorobenzyl mosapride (possesses 5-HT3 antagonistic properties). |
| **Excretion** | Excreted mainly via urine and feces. |
| **Half-life** | Approximately 2 hours. |

### **Therapeutic Indications**
1.  **Functional Dyspepsia:** Relieves symptoms such as epigastric pain, early satiety, bloating, and nausea.
2.  **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Used as an adjunct to [[proton pump inhibitors]] (PPIs) to improve esophageal clearance and prevent reflux episodes.
3.  **Gastroparesis:** Improves delayed gastric emptying, particularly in cases of diabetic gastroparesis or idiopathic gastroparesis.

### **Adverse Effects**
Mosapride is generally well-tolerated. The side effects are usually mild and transient:
*   **Gastrointestinal:** [[Acute Diarrhoeal Diseases|Diarrhea]], abdominal cramps, loose stools, and dry mouth.
*   **Central Nervous System:** Headache, dizziness, and insomnia (rare).
*   **Hepatic:** Mild, asymptomatic elevations in liver enzymes (aminotransferases).

**Key Safety Advantages (Exam High-Yield):**
*   *No Extrapyramidal Symptoms (EPS):* Due to the complete lack of dopamine D2 receptor blockade, it does not cause Parkinsonism, [[dystonia]], or[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] (a major advantage over [[metoclopramide]] or [[domperidone]]).
*   *No Cardiac Toxicity:* It does not block the hERG potassium channels, thus eliminating the risk of QT interval prolongation and Torsades de pointes (a fatal arrhythmia associated with the older prokinetic drug cisapride).

### **Contraindications and Precautions**
*   **Contraindications:** 
    *   Conditions where increased GI motility could be harmful (e.g., gastrointestinal hemorrhage, mechanical bowel obstruction, or gastrointestinal perforation).
    *   Known hypersensitivity to benzamide derivatives.
*   **Precautions:**
    *   Use with caution in patients with severe hepatic impairment or renal impairment.
    *   Since it is metabolized by CYP3A4, concurrent use of strong CYP3A4 inhibitors (like [[ketoconazole]] or [[erythromycin]]) can increase its plasma concentration.

### **Mnemonic for Mosapride**
**M-O-S-A**
*   **M** - **M**otility enhancer (Prokinetic)
*   **O** - **O**ral administration
*   **S** - **S**erotonin ([[5-HT receptors and signaling mechanisms#5-HT4 Receptor|5-HT4 receptor]]) agonist
*   **A** - **A**cetylcholine release increased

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
