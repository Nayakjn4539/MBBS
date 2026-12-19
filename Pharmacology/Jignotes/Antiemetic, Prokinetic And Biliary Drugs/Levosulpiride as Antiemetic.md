---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 807
---

# Levosulpiride as Antiemetic

*Please note that detailed information regarding [[Levosulpiride]] is from outside of the given sources and you may want to independently verify that information. The provided sources only mention it briefly in the index. The following medical notes integrate external pharmacological expertise with the general principles of antiemetics and [[prokinetic drugs]] described in the sources.*

### Levosulpiride: General Overview
Levosulpiride is the purified levorotatory enantiomer of sulpiride. It belongs to the substituted benzamides class of drugs. In clinical pharmacology, it is primarily utilized as a highly efficacious prokinetic agent and antiemetic, though it also possesses atypical antipsychotic properties at higher doses. 

### Mechanism of Action
The pharmacological efficacy of Levosulpiride is driven by a dual mechanism of action affecting both the [[central nervous system]] (CNS) and the [[enteric nervous system]] (ENS):

1. **Antiemetic Action (Central):** 
   * It acts as a selective antagonist at the D2 receptors (dopamine type 2 receptors) located in the chemoreceptor trigger zone (CTZ) of the area postrema in the medulla oblongata. 
   * Because the CTZ lacks an effective Blood-Brain Barrier, it is directly exposed to blood-borne toxins and drugs. Blocking D2 receptors here prevents the transmission of emetogenic signals to the vomiting center.
2. **Prokinetic Action (Peripheral):**
   * **D2 Receptor Blockade:** By blocking presynaptic D2 receptors in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], it removes the inhibitory effect of [[Dopamine Precursor - Levodopa|dopamine]] on gastrointestinal motility.
   * **[[5-HT receptors and signaling mechanisms#5-HT4 Receptor|5-HT4 Receptor]] Agonism:** It acts as a moderate agonist at 5-HT4 receptors on the intrinsic primary afferent neurons.
   * *Net Result:* These combined actions enhance the release of [[acetylcholine]] from the myenteric plexus, significantly increasing lower esophageal sphincter tone, accelerating [[gastric emptying]], and promoting intestinal transit.

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanism of action of Levosulpiride on D2 and 5-HT4 receptors in the gastrointestinal tract and chemoreceptor trigger zone

### Therapeutic Indications
Because of its modulatory effects on gut motility and the emetic reflex, Levosulpiride is indicated in various gastrointestinal disorders:

* **Functional Dyspepsia:** Relieves symptoms like bloating, early satiety, and epigastric pain.
* **Diabetic Gastroparesis:** Accelerates delayed gastric emptying secondary to autonomic neuropathy in [[diabetes mellitus]].
* **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD):** Used as an adjunct to [[proton pump inhibitors]] (PPIs) to increase lower esophageal sphincter tone and prevent acid reflux.
* **Chemotherapy-Induced Nausea and Vomiting (Antiemetic):** Used as a rescue or adjunctive antiemetic.
* **[[Irritable Bowel Syndrome]] (IBS):** Especially useful in the constipation-predominant or mixed variants.

### Adverse Effects & Toxicity
While generally well-tolerated, Levosulpiride can cause adverse effects primarily linked to its dopamine-blocking properties.

**Remember the adverse effects with the mnemonic:** **LEVO**
* **L** - **Lactation and Endocrine Issues:**[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] (due to D2 receptor blockade in the anterior pituitary), leading to galactorrhea, [[amenorrhea]], and [[gynecomastia]].
* **E** - **Extrapyramidal Symptoms (EPS):** Includes acute dystonia, akathisia, and drug-induced parkinsonism. Less common than with [[metoclopramide]], but possible with prolonged use or high doses.
* **V** - **Visual disturbances & [[Vertigo]]:** Mild dizziness or blurred vision.
* **O** - **Oversedation:** Drowsiness, fatigue, and mild CNS depression.

### Contraindications
Administration of Levosulpiride should be avoided in the following clinical scenarios:
* *[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]]:** Substituted benzamides can precipitate a severe hypertensive crisis.
* **Gastrointestinal Hemorrhage, Obstruction, or Perforation:** Prokinetic stimulation can exacerbate the underlying structural damage.
* **[[Epilepsy]] or Manic States:** Can lower the seizure threshold or exacerbate psychiatric conditions.
* **Pregnancy and Lactation:** Safety is not well-established; crosses into breast milk.

### Comparative Table: Prokinetics and Antiemetics
The following table compares Levosulpiride with other common drugs in its class, such as Metoclopramide and [[Domperidone]].

| Feature | Levosulpiride | Metoclopramide | Domperidone |
| :--- | :--- | :--- | :--- |
| **Primary Receptors** | D2 receptors (Antagonist), 5-HT4 receptors (Agonist) | D2 receptors (Antagonist), 5-HT4 receptors (Agonist), 5-HT3 receptors (Antagonist at high doses) | D2 receptors (Antagonist) |
| **Blood-Brain Barrier Crossing** | Moderate | High (Significant central effects) | Low (Mainly peripheral and CTZ action) |
| **Risk of Extrapyramidal Symptoms** | Moderate | High | Very Low |
| **Risk of Hyperprolactinemia** | High | High | High |
| **Cardiac Risk (QT prolongation)** | Low | Low | Moderate to High |
| **Major Clinical Utility** | Functional dyspepsia, Gastroparesis | CINV, Postoperative nausea and vomiting, Gastroparesis | Nausea associated with [[Parkinson's disease]] therapy |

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
