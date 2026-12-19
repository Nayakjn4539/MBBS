---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 808
---
# Cinitrapide

*(Note: The specific details regarding Cinitrapide are not explicitly covered in the provided sources. The following information is drawn from external pharmacological knowledge and should be independently verified.)*

### **Overview of Cinitrapide**
Cinitrapide is a substituted benzamide derivative that acts primarily as a prokinetic agent and a mild antiemetic drug. It is structurally and pharmacologically related to other prokinetics such as [[metoclopramide]] and [[cisapride]], designed to stimulate gastrointestinal motility and accelerate gastric emptying.

### **Mechanism of Action**
Cinitrapide exerts its gastrointestinal prokinetic effects through a triple mechanism of action acting on the [[enteric nervous system]]:
1. **[[5-HT receptors and signaling mechanisms#5-HT4 Receptor|5-HT4 receptor]] Agonism:** Stimulates 5-HT4 receptors located in the myenteric plexus. This leads to the local release of [[acetylcholine]], which actively enhances [[gastric emptying]] and intestinal propulsion.
2. **5-HT2 receptor Antagonism:** Blocks 5-HT2 receptors, preventing serotonin-induced smooth muscle relaxation and thereby favoring forward peristaltic movement in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
3. **Dopamine D2 receptor Antagonism (Weak):** Blocks presynaptic D2 receptors in the gut and the chemoreceptor trigger zone (CTZ). This action increases [[lower esophageal sphincter]] (LES) tone, prevents gastrointestinal relaxation, and provides a mild antiemetic effect.

> [!warning] Diagram Alert
> Flowchart showing Cinitrapide acting on 5-HT4 (agonist), 5-HT2 (antagonist), and D2 (antagonist) receptors, leading to increased acetylcholine release and subsequent enhanced GI smooth muscle contraction.

### **Pharmacokinetics**
*   **Absorption:** Rapidly and well-absorbed after oral administration.
*   **Metabolism:** Undergoes extensive first-pass metabolism in the liver, primarily mediated by the cytochrome P450 enzyme system (specifically the CYP3A4 isoenzyme).
*   **Excretion:** Eliminated primarily via feces and urine in the form of metabolites.
*   **Administration:** Because of its pharmacokinetic profile, it is typically taken 15 minutes before meals to maximize its effect on postprandial digestion.

### **Clinical Indications**
*   **Functional dyspepsia / Non-ulcer dyspepsia:** The primary indication. It rapidly relieves early satiety, postprandial bloating, nausea, and upper abdominal discomfort.
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal reflux disease]] (GERD):** Used as an adjunct therapy alongside [[proton pump inhibitors]] (PPIs) or [[H2 receptor antagonists]]. It helps clear acidic gastric contents by increasing LES tone and accelerating gastric emptying.
*   **Gastroparesis:** Improves symptoms in patients suffering from delayed motility (e.g., diabetic gastroparesis).

### **Adverse Effects**
Because it has a much lower penetration through the Blood-Brain Barrier compared to metoclopramide, it boasts a more favorable central nervous system safety profile.
*   **Gastrointestinal:** Mild [[Epidemiology & control of acute diarrheal disease|diarrhea]] and abdominal cramps (a direct extension of its prokinetic motility-enhancing action).
*   **Central Nervous System:** Mild headache, drowsiness, or dizziness.
*   **Neurological:** Exceptionally rare incidence of extrapyramidal symptoms (EPS) or tardive dyskinesia, making it much safer than older benzamides.
*   **Cardiac:** Although significantly less arrhythmogenic than cisapride, it should still be used with caution regarding potential QTc prolongation.

### **Contraindications & Precautions**
| Clinical Condition / Interaction | Rationale for Precaution |
| :--- | :--- |
| **Gastrointestinal hemorrhage** | Increased peristaltic motility may aggravate bleeding, leading to severe complications. |
| **Mechanical bowel obstruction or GI perforation** | Stimulation of gut motility against a physical obstruction can cause severe pain, ischemic damage, or outright perforation. |
| **Use with CYP3A4 inhibitors** | Co-administration with drugs like [[erythromycin]], [[ketoconazole]], or [[ritonavir]] increases blood levels of cinitrapide, elevating the risk of [[cardiac arrhythmias]]. |
| **[[Parkinson's disease]]** | Even weak central D2 receptor blockade can theoretically exacerbate parkinsonian motor symptoms. |

### **Mnemonic for Cinitrapide Mechanism & Uses**
**"C-I-N-I"**
*   **C** - **C**holinergic release is enhanced (via 5-HT4 agonism)
*   **I** - **I**nhibits 5-HT2 and D2 receptors 
*   **N** - **N**on-ulcer dyspepsia is the prime indication
*   **I** - **I**ncreases LES tone and gastric emptying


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
