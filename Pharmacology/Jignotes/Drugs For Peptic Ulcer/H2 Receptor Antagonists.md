---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 753
---

# H2 Receptor Antagonists

## Overview
H2 receptor antagonists (often simply called H2 blockers) are a prominent class of acid-suppressing medications. While they have been largely overshadowed by the more potent [[proton pump inhibitors]] (PPIs) for severe acid-peptic disorders, they remain clinically valuable and are widely used. 

### Important Examples
*   **[[Cimetidine]]**: The prototype drug. Its use has heavily declined due to multiple side effects and drug interactions.
*   **[[Ranitidine]]** 
*   **[[Famotidine]]**: The most potent agent in this class.
*   **Nizatidine**
*   **[[Roxatidine]]**

## Mechanism of Action
*   **Receptor Blockade**: These agents are competitive, reversible antagonists of [[histamine]] at the H2 receptors located on the basolateral membrane of gastric parietal cells.
*   **Acid Inhibition**: By competing with histamine, they dose-dependently suppress all phases of gastric acid secretion (basal, psychic, neurogenic, and gastric). 
*   **Nocturnal Acid**: They are particularly highly effective at inhibiting basal and nocturnal gastric acid secretion (suppressing it by about 70%). This makes evening dosing highly effective for the healing of [[duodenal ulcers]].
*   **Other Secretions**: They decrease the total volume of gastric juice, [[pepsin]] content, and [[Vitamin B12|intrinsic factor]] secretion. However, the drop in intrinsic factor is not enough to cause [[vitamin B12 deficiency]] even with prolonged use.
*   **Selectivity**: They are highly selective for the H2 receptor and do not block H1 receptors or actions mediated by other autacoids. 

> [!warning] Diagram Alert
> Diagram of a gastric parietal cell illustrating the basolateral H2 receptor being blocked by an H2 antagonist, preventing the cAMP-dependent activation of the apical H+/K+ ATPase (proton pump).

## Pharmacokinetics
*   **Absorption**: Generally well absorbed after oral administration. However, cimetidine undergoes first-pass hepatic metabolism, reducing its oral bioavailability to 60-80%.
*   **Distribution**: They are widely distributed throughout the body, cross the placental barrier, and are secreted in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. Due to their hydrophilic nature, penetration across the Blood-Brain Barrier is relatively poor.
*   **Excretion**: They are primarily excreted unchanged in the urine via the kidneys. 
*   *Clinical Correlation*: **Dose adjustment** is necessary for patients with renal impairment due to the accumulation of the drug and increased half-life. 

## Therapeutic Uses
1.  **[[Peptic Ulcer Disease]]**: Utilized to promote the healing of gastric ulcers and duodenal ulcers. 
2.  **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD)**: Highly effective for mild, uncomplicated, or stage-1 GERD and for managing symptoms of heartburn.
3.  **Stress Ulcers and Erosive Gastritis**: Administered intravenously to prevent gastric erosions and gastrointestinal hemorrhage in critically ill patients (e.g., severe burns, trauma, intensive care).
4.  **Prophylaxis of [[Aspiration Pneumonia]]**: Given preoperatively to lower the volume and acidity of gastric contents, thereby preventing Mendelson's syndrome during general anesthesia.
5.  **Nonulcer Dyspepsia**: Affords symptomatic relief in functional dyspepsia.
6.  **[[Urticaria]]**: Used occasionally as an adjuvant alongside H1 receptor antagonists for allergic conditions that do not respond to H1 blockers alone.

## Adverse Effects
H2 blockers are exceptionally safe, and adverse effects are seen in fewer than 3% of patients.
*   **Minor Effects**: [[Acute Diarrhoeal Diseases|Diarrhea]], drowsiness, headache, fatigue, muscle pain, and [[constipation]].
*   **Central Nervous System (CNS) Effects**: Confusion, delirium, hallucinations, and slurred speech. These effects are rare but more likely to occur in the elderly or with high-dose intravenous therapy.
*   **Hematological Effects**: Rare instances of blood dyscrasias like [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Endocrine Effects (Specific to Cimetidine)**: 
    *   Cimetidine has an anti-androgenic effect (blocks androgen receptors) and increases [[prolactin]] secretion.
    *   This leads to [[gynecomastia]], galactorrhea, decreased sperm count, and impotence in males. These effects are dose- and time-dependent and reverse upon stopping the drug.

> **Mnemonic for Cimetidine toxicity**: **CIMETIDINE**
> **C** - Confusion (in elderly)
> **I** - Impotence
> **M** - Microsomal enzyme inhibition (CYP450)
> **E** - Enlarged breasts (Gynecomastia)
> **T** - Thrombocytopenia

## Drug Interactions
### The [[Cytochrome P450]] Inhibition Issue
*   **Cimetidine** is a potent inhibitor of several hepatic cytochrome P450 enzymes. 
*   It dangerously slows the metabolism (increasing the plasma levels and toxicity risk) of drugs with narrow therapeutic indices, such as:
    *   **Warfarin** (increased bleeding risk)
    *   **Theophylline** 
    *   **[[Phenytoin]]**
    *   **[[Anticonvulsants|Diazepam]]**
*   *Note*: Ranitidine, Famotidine, and Nizatidine do not significantly inhibit CYP450 enzymes and are free from these dangerous drug interactions.

### Interaction with Antacids
*   Simultaneous oral administration of antacids can reduce the gastrointestinal absorption of H2 blockers. It is advisable to stagger their administration.

## Pharmacological Comparison
| Feature | H2 Receptor Antagonists | Proton Pump Inhibitors (PPIs) |
| :--- | :--- | :--- |
| **Mechanism** | Reversibly block H2 receptors | Irreversibly inhibit H+/K+ ATPase pump |
| **Efficacy** | Suppress ~70% of 24h acid secretion | Suppress >90% of 24h acid secretion |
| **Onset of Action** | Faster onset for immediate relief | Takes 3-5 days of dosing to reach maximum effect |
| **Clinical Preference** | Mild GERD, mild dyspepsia, stress ulcer prophylaxis | Severe GERD, active peptic ulcer disease, H. pylori eradication, [[Zollinger-Ellison syndrome]] |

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
