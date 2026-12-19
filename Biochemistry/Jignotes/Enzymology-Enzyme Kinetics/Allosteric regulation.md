---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 126
---

# Allosteric regulation

### Concept of Allosteric Regulation

Allosteric regulation refers to the control of enzyme activity through the reversible, non-covalent binding of a regulatory molecule (known as an allosteric modifier or effector) to a specific site other than the [[active site]]. The term "allosteric" is derived from the Greek words *allo* (other) and *steros* (space or site).

[[Allosteric enzymes]] typically function as the rate-limiting enzymes or key regulatory enzymes in metabolic pathways. They respond to metabolic signals to adjust the flow of substrates according to the physiological needs of the cell.

### Structural Features of Allosteric Enzymes

*   **Multiple Sites:** These enzymes possess a catalytic site (where the substrate binds) and one or more distinct allosteric sites (where the effector molecule binds).
*   **Subunit Structure:** Most allosteric enzymes are oligomeric proteins possessing a quaternary structure made up of multiple polypeptide subunits. 
*   **No Structural Analogy:** Unlike competitive inhibitors, allosteric modifiers are *not* structural analogs of the substrate.
*   **Conformational Changes:** Binding of the modifier at the allosteric site induces a three-dimensional conformational change in the enzyme, which alters the affinity of the active site for the substrate.

### Types of Allosteric Modifiers (Effectors)

Modifiers can either enhance or decrease enzyme activity based on the conformational changes they induce:
1.  **Positive Modifier (Allosteric Activator):** Induces a favorable conformational change at the active site, increasing the enzyme's affinity for the substrate.
2.  **Negative Modifier (Allosteric Inhibitor):** Induces an unfavorable conformational change, decreasing the enzyme's affinity for the substrate and preventing substrate binding.

#### Homotropic vs. Heterotropic Effects
*   **Homotropic Effect:** The substrate itself acts as an allosteric effector. This is almost always a positive effect and causes [[cooperative binding]] (e.g., binding of oxygen to [[hemoglobin]]).
*   **Heterotropic Effect:** The allosteric effector is a molecule completely different from the substrate. It can be either positive (activator) or negative (inhibitor).

> [!warning] Diagram Alert
> T (taut) state and R (relaxed) state transition of an allosteric enzyme upon binding an effector

### Enzyme Kinetics in Allosteric Regulation

Allosteric enzymes **do not** follow classical [[Michaelis-Menten theory|Michaelis-Menten kinetics]]. Their kinetic properties diverge in the following ways:
*   **Sigmoidal Curve:** When reaction velocity (V) is plotted against substrate concentration ([S]), it produces an S-shaped (sigmoidal) curve instead of a hyperbolic curve. This occurs due to cooperative binding among the subunits.
*   **$K_{0.5}$ Value:** Because they do not follow Michaelis-Menten rules, the term $K_m$ is technically invalid. Instead, the substrate concentration that gives half-maximal velocity ($V_{max}/2$) is termed the **binding constant** or **$K_{0.5}$**.
*   **Curve Shifts:**
    *   An allosteric activator shifts the sigmoidal curve to the **left** (decreasing $K_{0.5}$, increasing affinity).
    *   An allosteric inhibitor shifts the sigmoidal curve to the **right** (increasing $K_{0.5}$, decreasing affinity).

> [!warning] Diagram Alert
> substrate saturation curve of allosteric enzymes showing sigmoidal shape compared to hyperbolic shape of michaelis-menten enzymes and illustrating the left and right shifts caused by activators and inhibitors

### Classes of Allosteric Enzymes

Allosteric enzymes are broadly divided into two kinetic classes based on how the effector alters the reaction parameters:

| Feature | K-Class Enzymes | V-Class Enzymes |
| :--- | :--- | :--- |
| **Primary Effect** | Alters $K_{0.5}$ (Substrate affinity) | Alters $V_{max}$ (Maximal velocity) |
| **Secondary Effect** | $V_{max}$ remains constant | $K_{0.5}$ remains constant |
| **Kinetic Resemblance** | Similar to [[competitive inhibition]] | Similar to [[non-competitive inhibition]] |
| **Example** | [[Phosphofructokinase\|Phosphofructokinase-1]] | [[Acetyl-CoA carboxylase]] |

### Feedback Inhibition (End-Product Inhibition)

Allosteric regulation is the primary mechanism for [[feedback inhibition]] in biological systems. In a multi-enzyme metabolic pathway, the final end product often acts as a specific allosteric inhibitor to the first committed enzyme (the regulatory enzyme) of that sequence.
*   **Mechanism:** When the end product accumulates in excess of the cell's needs, it binds to the allosteric site of the first enzyme, shutting down the entire pathway and preventing the waste of metabolic resources.
*   **Example:** CTP (cytidine triphosphate) acts as a feedback allosteric inhibitor of Aspartate transcarbamoylase, the first enzyme in pyrimidine biosynthesis.

### Key Examples of Allosteric Enzymes in Metabolism

| Enzyme | Metabolic Pathway | Allosteric Activator | Allosteric Inhibitor |
| :--- | :--- | :--- | :--- |
| **Phosphofructokinase-1 (PFK-1)** | [[Glycolysis]] | [[Adenosine monophosphate\|AMP]], Fructose 2,6-bisphosphate | [[Adenosine Triphosphate\|ATP]], [[Citrate]], Low pH |
| **Acetyl-CoA Carboxylase** | Fatty acid synthesis | Citrate | Acyl-CoA (Long-chain fatty acids) |
| **[[Isocitrate Dehydrogenase]]** | [[Citric Acid Cycle\|TCA cycle]] | [[Adenosine Diphosphate\|ADP]], NAD+ | ATP, [[NADH]] |
| **[[HMG-CoA Reductase]]** | [[Cholesterol synthesis]] | None | [[Cholesterol]] |
| **Pyruvate Carboxylase** | [[Gluconeogenesis]] | Acetyl-CoA | ADP |
| **[[ALA Synthase]]** | [[Heme synthesis]] | None | [[Heme]] |
| **Aspartate Transcarbamoylase** | Pyrimidine synthesis | ATP | CTP |
| **Carbamoyl Phosphate Synthetase I** | [[Urea cycle]] | N-Acetylglutamate | None |

> **Mnemonic for PFK-1 Allosteric Regulation:** 
> *Think:* **"AMP Activates, ATP Arrests"** 
> (High AMP signals low energy, so it *Activates* glycolysis; High ATP signals abundant energy, so it *Arrests* glycolysis).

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
