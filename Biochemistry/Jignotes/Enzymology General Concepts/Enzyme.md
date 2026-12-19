---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 92
---

# Enzyme

### Definition of [[Enzyme|Enzymes]]
Enzymes are specialized, highly complex [[Protein|proteins]] that act as biological catalysts in living organisms. Their primary function is to increase the rate (velocity) of a chemical reaction without themselves undergoing any overall chemical change during the process. 

### Chemical Nature of Enzymes
*   **Proteinaceous Nature:** With a few exceptions, almost all known enzymes are proteins with large molecular weights. They follow all the physical and chemical reactions inherent to proteins.
*   **Exceptions ([[Ribozymes]]):** Some RNA molecules possess catalytic activity and are termed ribozymes. 
    *   *Examples of Ribozymes:* Peptidyl transferase (in 28S rRNA) involved in [[Peptide bond formation|peptide bond]] formation, Sn RNA in the spliceosome involved in RNA splicing, and Ribonuclease P involved in tRNA processing.

> [!warning] Diagram Alert
> diagram illustrating the lock and key model and induced fit model of enzyme-substrate binding

### General Properties and Concepts
Enzymes possess several striking characteristics that make them unique compared to inorganic catalysts:
*   **Catalytic Power:** Enzymes have immense catalytic power, accelerating reactions at least a million times by significantly lowering the activation energy required to transition substrates to products.
*   **Heat Lability:** Being proteins, they are heat labile and generally lose their catalytic activity at temperatures above 70°C due to protein denaturation.
*   **Solubility:** They are mostly water-soluble and colloidal in nature.
*   **Precipitation:** They can easily be precipitated by protein precipitating agents such as ammonium sulfate or trichloroacetic acid.
*   **Nitrogen Content:** They contain approximately 16% nitrogen by weight.
*   **High Specificity:** Enzymes selectively channel reactants (substrates) into useful pathways and are highly specific in their action. They exhibit:
    *   *Absolute substrate specificity*: Acting only on one specific substrate (e.g., urease strictly acts on urea).
    *   *Stereochemical specificity*: Acting only on a specific optical or geometric isomer (e.g., D-amino acid oxidase acts exclusively on D-amino acids).
    *   *Reaction specificity*: Catalyzing only one specific type of reaction for a given substrate.

### Structural Composition of Enzymes
Based on their chemical composition, enzymes are divided into two broad categories:

1. **Simple Enzymes:** Composed entirely of [[amino acids]] (protein only) without any non-protein part. Examples include digestive enzymes like [[pepsin]], [[trypsin]], and chymotrypsin.
2. **Complex Enzymes (Holoenzymes):** Composed of a protein part and a non-protein part that is absolutely essential for catalytic activity.

| Component | Description | Characteristics/Examples |
| :--- | :--- | :--- |
| **[[Enzyme\|Apoenzyme]]** | The protein portion of a complex enzyme. | Heat labile; completely inactive on its own. |
| **[[Co-factors\|Cofactor]]** | The non-protein component required for activity. | Can be organic or inorganic; heat stable. |
| **[[Co-enzymes\|Coenzyme]]** | An organic, non-protein cofactor loosely bound to the enzyme. | Dialyzable, low molecular weight, often derived from B-complex vitamins (e.g., NAD+, FAD, Thiamine pyrophosphate). |
| **Prosthetic Group** | A coenzyme or metal ion that is tightly (often covalently) integrated into the apoenzyme. | Heat stable; e.g., FAD in succinate dehydrogenase, Heme iron in [[cytochromes]]. |
| **Metalloenzyme** | An enzyme containing a tightly bound metal ion essential for its structure and function. | e.g., $Zn^{2+}$ in carbonic anhydrase, $Fe^{2+}$ in [[catalase]]. |

*Mnemonic for Holoenzyme Components:* **HAC** — **H**oloenzyme equals **A**poenzyme plus **C**ofactor.
*Equation:* **Holoenzyme (Active) = Apoenzyme (Inactive protein) + Cofactor / Coenzyme (Non-protein activator)**.

> [!warning] Diagram Alert
> Flowchart showing the composition of a Holoenzyme broken down into Apoenzyme and its associated Cofactors/Coenzymes

### Related General Concepts
*   **Zymogens (Proenzymes):** Many enzymes are initially synthesized and secreted in an inactive precursor form called a zymogen or proenzyme. They are activated at their target site by the targeted cleavage of specific peptide bonds (e.g., inactive pepsinogen is activated to pepsin in the stomach).
*   **Isoenzymes (Isozymes):** These are physically distinct, multiple molecular forms of the same enzyme that catalyze the exact same biochemical reaction. They differ in physical, chemical, and kinetic properties, such as electrophoretic mobility, [[Michaelis-Menten theory\|Michaelis constant]] ($K_m$), and multi-subunit structure. 
    *   *Examples:* [[Lactate dehydrogenase]] (LDH) has 5 isoenzymes, and [[Creatine kinase]] (CK) has 3 isoenzymes, which are critically useful as diagnostic biomarkers.
*   **Metabolic Compartmentation:** Enzymes are localized in specific cellular organelles (e.g., [[mitochondria]], [[cytosol]], [[lysosomes]]) to sequester and regulate metabolic pathways efficiently, maximizing cellular economy and preventing simultaneous synthesis and degradation of the same metabolites.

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
