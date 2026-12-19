---
status: pending
tags: []
subject: Physiology
topic: Formation Of Adenosine Triphosphate
up: 722
---
# Cellular Energy Currency

### [[Adenosine Triphosphate]] (ATP): The Cellular Energy Currency

Adenosine Triphosphate (ATP) is the ubiquitous energy-transfer molecule within the human body. It acts as the functional "energy currency" that can be gained through the oxidation of nutrients and spent repeatedly to drive almost all intracellular physiological processes. 

#### Chemical Structure of ATP
ATP is a [[nucleotide]] composed of three fundamental building blocks:
*   **Adenine**: A nitrogenous purine base.
*   **Ribose**: A 5-carbon pentose sugar.
*   **Phosphate Radicals**: Three phosphate groups connected by highly labile, high-energy phosphate bonds (represented by the symbol ~). 

*Energy Content*: Under the physical and chemical conditions of the body, each high-energy phosphate bond contains approximately **12,000 calories (12 kcal) of energy per mole**. These bonds are easily cleaved instantly on demand to release energy for intracellular reactions.

> **Mnemonic:** To remember the components of ATP, think **"A Real Powerhouse!"**
> **A** = Adenine
> **R** = Ribose
> **P** = Phosphates (Three of them)

#### Interconversions of the Adenylic Acid System
ATP transfers its energy by donating its terminal phosphate radicals. The loss of these phosphates converts the molecule into lower-energy states, which can later be recharged by nutrient oxidation.
1.  **ATP** $\rightarrow$ **[[Adenosine Diphosphate\|ADP]]** (Adenosine Diphosphate) + $P_i$ + Energy
2.  **ADP** $\rightarrow$ **Adenosine monophosphate** (Adenosine Monophosphate) + $P_i$ + Energy

> [!warning] Diagram Alert
> Flowchart demonstrating the cyclical interconversion of AMP, ADP, and ATP, highlighting the input of energy from food oxidation and the output of energy for cellular work

---

### Formation of Adenosine Triphosphate 

The extraction of energy from macronutrients ([[carbohydrates]], [[fats]], and [[Protein|proteins]]) heavily relies on their chemical reaction with oxygen. Inside the cell, these substrates are channeled into specialized enzymatic pathways to generate ATP. 

#### 1. [[Glycolysis]] (Cytosolic Phase)
*   **Process:** [[Glucose]] entering the cell is enzymatically broken down into pyruvic acid.
*   **Location:** [[Cytoplasm]].
*   **Energy Yield:** Anaerobic process; accounts for **less than 5%** of the cell's overall ATP production.
*   **Efficiency:** Generates a net yield of 2 moles of ATP per mole of glucose. To avoid releasing all energy as heat, the cell splits glucose gradually in small enzymatic steps.

#### 2. The [[Citric Acid Cycle]] / Krebs Cycle
*   **Pre-requisite step:** Pyruvic acid (from carbohydrates), [[fatty acids]] (from lipids), and deaminated [[amino acids]] (from proteins) are converted into **Acetyl-coenzyme A** (Acetyl-CoA).
*   **Location:** Mitochondrial matrix.
*   **Process:** Acetyl-CoA undergoes a sequence of enzymatic dissolutions. During these chemical reactions, hydrogen atoms are extracted in packets of two, catalyzed by specific dehydrogenase enzymes. 
*   **Coenzyme Function:** The extracted hydrogen atoms immediately combine with **Nicotinamide adenine dinucleotide** (NAD+) to form reduced NADH.

#### 3. [[Oxidative Phosphorylation]]
*   **Location:** Cristae (infoldings of the inner mitochondrial membrane).
*   **Process:** Generates about **95% of the cell's ATP**. The hydrogen atoms (via NADH) react with oxygen through the [[electron transport chain]]. 
*   **Mechanism:** As electrons move through the enzyme complexes (Complexes I-IV), protons ($H^+$) are pumped into the intermembrane space. The protons then diffuse back into the matrix through **[[ATP synthase]]** (Complex V), which utilizes this gradient to convert ADP to ATP.
*   **Total Yield:** Complete oxidation of 1 mole of glucose yields **38 moles of ATP**.

#### Summary Table of Cellular ATP Production

| Metabolic Pathway | Intracellular Location | Primary Substrate(s) | End Product / Intermediates | ATP Yield Contribution |
| :--- | :--- | :--- | :--- | :--- |
| **Glycolysis** | Cytoplasm | Glucose | Pyruvic acid, NADH | < 5% |
| **Citric Acid Cycle** | Mitochondrial matrix | Acetyl-CoA | $CO_2$, NADH, $FADH_2$, GTP | Moderate (mostly supplies electron carriers) |
| **Oxidative Phosphorylation** | Inner Mitochondrial Membrane | NADH, $FADH_2$, Oxygen | $H_2O$, ATP | ~ 95% |

---

### Utilization of Cellular Energy 

The ATP generated is transported out of the [[mitochondria]] and diffuses throughout the cell to power essential physiological functions:

1.  **Active Ion Transport**: Powers membrane pumps like the **Na+/K+ ATPase** which maintains the [[resting membrane potential]] in excitable tissues (nerves, muscles) and regulates cell volume.
2.  **Muscle Contraction**: Supplies energy for the cross-bridge cycling between [[actin]] and [[myosin]] filaments in skeletal, cardiac, and smooth muscle.
3.  **Synthesis of Molecules**: Drives the synthesis of proteins (via [[ribosomes]]), [[phospholipids]], [[cholesterol]], and purines/pyrimidines for DNA and RNA.
4.  **Glandular Secretion**: Provides energy required to concentrate and package solutes in secretory vesicles within the [[endoplasmic reticulum]] and [[Golgi apparatus]].
5.  **Nerve Conduction**: Energy is required to re-establish ion gradients after the propagation of an [[action potential]].
6.  **Cell Division and Growth**: Facilitates DNA replication and the physical division of cells.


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
