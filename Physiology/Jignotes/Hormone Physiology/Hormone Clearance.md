---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 813
---

# Hormone Clearance

### Overview of Hormone Clearance

Hormone clearance refers to the processes by which hormones are removed from the plasma, degraded, and excreted from the body. The concentration of a hormone in the blood is maintained by a delicate balance between the rate of hormone secretion and the rate of hormone degradation and disposal. The efficiency of this removal dictates the half-life of the hormone in the circulation.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathways of hormone clearance from the bloodstream via the liver, kidneys, and target tissues

### Mechanisms of Hormone Clearance

Hormones are cleared from the plasma through four primary pathways:

1. **Hepatic Excretion and Metabolism**: The liver is the major site of metabolism for lipid-soluble hormones. Enzymes in the liver structurally modify hormones to inactivate them and make them more water-soluble for excretion.
2. **Renal Excretion**: The kidneys filter free, unbound hormones and their water-soluble metabolites from the plasma, excreting them into the urine.
3. **Metabolic Degradation by Tissues**: Enzymes present in the blood or interstitial fluid break down the hormones (e.g., circulating peptidases rapidly degrade [[peptide hormones]]).
4. **Tissue Uptake and Internalization**: Target cells bind the hormone to their surface receptors and internalize the hormone-receptor complex via [[endocytosis]]. Inside the cell, the hormone is destroyed by lysosomal enzymes.

**Mnemonic for Hormone Clearance Pathways:** **M E L T**
* **M**etabolism by blood/tissue enzymes
* **E**xcretion by kidneys 
* **L**iver conjugation and biliary excretion
* **T**issue uptake and receptor internalization

### Role of Plasma Binding Proteins

The rate of hormone clearance is heavily influenced by whether a hormone circulates freely or is bound to [[plasma proteins]] (like [[albumin]] or [[thyroxine-binding globulin]]).

| Hormone Status | Characteristics | Clearance Rate | Half-Life |
| :--- | :--- | :--- | :--- |
| **Free Hormones** | Hydrophilic (e.g., [[catecholamines]], peptide hormones). Unbound and biologically active. | Rapid | Short (minutes to hours) |
| **Bound Hormones** | Hydrophobic (e.g., [[steroid hormones]], [[thyroid hormones]]). Bound to specific [[transport proteins]]. | Slow | Long (hours to days) |

*Important Note:* Protein binding acts as a circulating reservoir that protects the hormone from rapid renal filtration and hepatic degradation. Only the "free" or unbound fraction is biologically active and susceptible to clearance. 

### Clearance of Specific Hormone Classes

#### 1. Steroid Hormones
* **Examples**: [[Cortisol]], [[Aldosterone]], [[Testosterone]], [[Estrogen]].
* **Clearance Mechanism**: Degraded primarily in the liver. They undergo **conjugation** to form highly water-soluble, inactive derivatives (e.g., bound to [[glucuronic acid]] or sulfates). 
* **Excretion Route**: About 25% of these conjugates are excreted into the [[bile]] and subsequently eliminated in the feces. The remaining conjugates enter the circulation, avoid protein binding, are readily filtered by the kidneys, and are excreted in the urine.

#### 2. Catecholamines
* **Examples**: [[Epinephrine]], [[Norepinephrine]], [[Dopamine Precursor - Levodopa|Dopamine]].
* **Clearance Mechanism**: Rapidly metabolized in the liver, kidneys, and synaptic clefts by two key enzymes: Monoamine oxidase (MAO) and Catechol-O-methyltransferase (COMT).
* **Excretion Route**: The terminal metabolites, such as Vanillylmandelic acid (VMA) and metanephrines, are excreted in the urine. Urinary VMA is a major clinical marker of [[Autonomic Nervous System|sympathetic nervous system]] activity.

#### 3. Peptide and Protein Hormones
* **Examples**: [[Insulin]], [[Growth hormone]], [[Glucagon]].
* **Clearance Mechanism**: Rapidly degraded by circulating proteases/peptidases or internalized by target cell receptor-mediated endocytosis followed by lysosomal degradation.
* **Excretion Route**: Small peptide fragments and amino acids are filtered and excreted by the kidneys.

#### 4. Thyroid Hormones
* **Examples**: [[Thyroxine]] (T4), [[Triiodothyronine]] (T3).
* **Clearance Mechanism**: Heavily bound to plasma proteins, giving them the longest half-life (up to 6-7 days for T4). Cleared mainly through peripheral deiodination (enzymatic removal of iodine) in target tissues, converting T4 into active T3 or inactive reverse T3. Subsequent metabolites undergo hepatic conjugation.

### Clinical Significance of Altered Clearance

If the organs responsible for hormone degradation are diseased, hormone levels can accumulate, leading to hyperfunctional states. 
* **[[Chronic Liver Disease|Liver Disease]]**: Conditions like cirrhosis markedly depress the rate of inactivation of adrenocortical and gonadal hormones. For example, failure of the liver to metabolize estrogen results in hyperestrogenemia, manifesting in males as [[gynecomastia]] and spider angiomas.
* **[[Acute renal failure|Renal Failure]]**: Kidney diseases reduce the clearance of hydrophilic hormones and the inactive conjugates of steroid hormones, leading to an abnormally prolonged half-life and accumulation in the bloodstream.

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
