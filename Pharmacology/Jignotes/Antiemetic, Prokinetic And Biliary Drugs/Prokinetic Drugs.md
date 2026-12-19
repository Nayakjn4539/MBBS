---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 801
---

# Prokinetic Drugs

### Overview of Prokinetic Drugs

Prokinetic drugs are a class of pharmacological agents that enhance the coordinated transit of contents through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] by stimulating gastrointestinal motility. Unlike classic purgatives, they do not induce fluid secretion but instead facilitate coordinated physiological muscular contractions, accelerating [[gastric emptying]] and enhancing intestinal transit.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of prokinetic drugs at the enteric nervous system, specifically highlighting D2 antagonism, 5-HT4 agonism, and Motilin receptor activation

### Mechanisms of Action

Prokinetics exert their effects through various receptor interactions within the [[enteric nervous system]] and the chemoreceptor trigger zone (CTZ):
1.  **Dopamine D2 Receptor Antagonism:** Normally, [[Dopamine Precursor - Levodopa|dopamine]] inhibits gastrointestinal motility by decreasing [[acetylcholine]] release. Blocking D2 receptors in the gut removes this inhibition, enhancing acetylcholine release and promoting motility. Central D2 blockade at the CTZ provides an antiemetic effect.
2.  **Serotonin 5-HT4 Receptor Agonism:** Stimulation of 5-HT4 receptors on presynaptic enteric neurons facilitates the release of acetylcholine, which stimulates [[smooth muscle contraction]] in the GI tract.
3.  **Serotonin 5-HT3 Receptor Antagonism:** Blocks visceral sensory signaling to the CTZ, contributing to the antiemetic properties and modifying vagal tone.
4.  **Motilin Receptor Agonism:** Directly stimulates motilin receptors on GI smooth muscle cells, initiating the [[migrating motor complex]] (MMC). 

### Classification of Prokinetic Drugs

The drugs can be classified chemically and mechanistically into the following major groups:

*   **Substituted Benzamides:** [[Metoclopramide]], [[Cisapride]], [[Mosapride]], [[Itopride]], [[Levosulpiride]]
*   **Benzimidazole Derivatives:** [[Domperidone]]
*   **Macrolide Antibiotics:** [[Erythromycin]]

### Individual Drug Profiles

#### 1. Metoclopramide
*   **Mechanism:** It is a potent central and peripheral D2 receptor antagonist, a 5-HT4 receptor agonist, and at higher doses, a 5-HT3 receptor antagonist. 
*   **Pharmacokinetics:** It readily crosses the Blood-Brain Barrier (Blood-Brain Barrier), allowing it to exert prominent central effects at the CTZ and the [[basal ganglia]].
*   **Adverse Effects:**
    *   *Neurological:* Causes significant extrapyramidal symptoms (EPS) including acute dystonia, akathisia, and drug-induced parkinsonism.
    *   *Endocrine:* Due to D2 blockade in the anterior pituitary, it causes [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]], leading to galactorrhea, [[gynecomastia]], and menstrual irregularities.
    *   *GI:* [[Acute Diarrhoeal Diseases|Diarrhea]] and abdominal cramps.

#### 2. Domperidone
*   **Mechanism:** A selective D2 receptor antagonist acting peripherally and at the CTZ (which lacks a complete BBB).
*   **Pharmacokinetics:** It poorly crosses the blood-brain barrier, making it virtually devoid of central psychoactive and extrapyramidal side effects. 
*   **Adverse Effects:** Better tolerated neurologically, but still induces hyperprolactinemia and subsequent endocrine disturbances.

#### 3. Newer Benzamides (Cisapride, Mosapride, Itopride, Levosulpiride)
*   **Cisapride:** Acts purely via 5-HT4 receptor agonism. It has been widely withdrawn or restricted because it causes fatal [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] (Torsades de pointes) by prolonging the [[QT interval]], especially when administered with drugs that inhibit CYP3A4 enzymes (e.g., macrolides, azole antifungals).
*   **Mosapride:** A selective 5-HT4 agonist similar to Cisapride but lacks affinity for potassium channels, meaning it carries no risk of QT prolongation.
*   **Itopride:** Functions through dual action: D2 receptor antagonism and acetylcholinesterase inhibition, raising local acetylcholine levels.
*   **Levosulpiride:** A newer agent with prokinetic and antiemetic actions, also used broadly in non-ulcer dyspepsia.

#### 4. Erythromycin
*   Primarily a macrolide antibiotic, it acts as an agonist at motilin receptors in the GI tract.
*   Particularly useful for short-term treatment of severe diabetic gastroparesis. Rapid tachyphylaxis (tolerance) develops, limiting its long-term use.

### Clinical Indications

*Mnemonic for Indications:* **GERD**
*   **G**astroparesis: Especially diabetic gastroparesis and post-operative gastric stasis.
*   **E**mesis: Management of nausea and vomiting induced by radiation, chemotherapy, or surgery (using agents acting at the CTZ).
*   **R**eflux Disease: Used as an adjunct to [[Proton Pump Inhibitors]] (PPIs) in [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) to increase [[lower esophageal sphincter]] (LES) tone and promote esophageal clearance.
*   **D**yspepsia: Treatment of non-ulcer dyspepsia to relieve symptoms of bloating, early satiety, and upper abdominal pain.

### Comparison Table: Metoclopramide vs. Domperidone

| Feature | Metoclopramide | Domperidone |
| :--- | :--- | :--- |
| **Chemical Class** | Substituted benzamide | Benzimidazole derivative |
| **Primary MOA** | D2 antagonist, 5-HT4 agonist, 5-HT3 antagonist | Selective D2 antagonist |
| **Blood-Brain Barrier Penetration** | Yes | Poor |
| **Antiemetic Efficacy** | High | Moderate to High |
| **Extrapyramidal Symptoms (EPS)** | High risk (especially in children/young adults) | Negligible risk |
| **Prokinetic Efficacy** | High (upper GI tract) | Moderate |
| **Endocrine Side Effects** | Hyperprolactinemia | Hyperprolactinemia |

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
