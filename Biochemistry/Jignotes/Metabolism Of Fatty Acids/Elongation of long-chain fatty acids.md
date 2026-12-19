---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 367
---

### Elongation of Long-Chain Fatty Acids

The primary end product of De novo fatty acid synthesis (catalysed by the [[Fatty acid synthase complex]]) is the 16-carbon saturated fatty acid Palmitate. However, cellular structures, particularly Membrane lipids and [[Sphingolipids]], require longer fatty acids (e.g., 18C to 24C). To synthesize these, cells utilize specialized elongation systems. 

The elongation of fatty acids occurs via two distinct subcellular pathways:
1. **Microsomal elongation system** (Major pathway)
2. **Mitochondrial elongation system** (Minor pathway)

---

### 1. Microsomal Elongation System
This is the predominant pathway for fatty acid elongation in human cells and is highly active in the Liver, [[Kidney]], Brain, and Adipose tissue.

*   **Location:** [[Cytoplasm and its organelles|Smooth Endoplasmic Reticulum]] (SER) / Microsomes.
*   **Enzyme System:** Fatty acid elongase system.
*   **Carbon Donor:** Malonyl-CoA provides the 2-carbon units for the growing chain.
*   **Reducing Equivalents:** [[NADPH]] provides the necessary hydrogen atoms.
*   **Carrier Molecule:** The growing fatty acyl chain is attached to Coenzyme A (forming Fatty acyl-CoA), *not* to the Acyl Carrier Protein (ACP) seen in de novo synthesis.
*   **Substrates:** Both saturated and unsaturated Fatty acyl-CoA molecules (typically 10C and upwards) can serve as substrates.
*   **Clinical Significance:** This system is remarkably active in the Brain during Myelination. It rapidly elongates fatty acids up to 22C or 24C (e.g., Lignoceric acid, Nervonic acid) which are heavily incorporated into [[Sphingomyelin]] and [[Glycolipids]] of the Myelin sheath.

**Mechanism of Microsomal Elongation:**
The chemical steps closely mirror the repetitive four-step sequence of de novo synthesis:
1. **Condensation:** Fatty acyl-CoA condenses with Malonyl-CoA (driven by the release of CO2) to form 3-Ketoacyl-CoA.
2. **Reduction:** 3-Ketoacyl-CoA is reduced to 3-Hydroxyacyl-CoA using NADPH.
3. **Dehydration:** Water is removed to form a double bond, yielding Enoyl-CoA.
4. **Reduction:** The double bond is reduced utilizing another NADPH to form an elongated Fatty acyl-CoA (now 2 carbons longer).

---

### 2. Mitochondrial Elongation System
This is a secondary pathway primarily used for elongating pre-existing short- or medium-chain fatty acids. 

*   **Location:** [[Mitochondria]].
*   **Enzyme System:** Mitochondrial elongase.
*   **Carbon Donor:** Acetyl-CoA provides the 2-carbon units (unlike the microsomal system, it does *not* use Malonyl-CoA).
*   **Reducing Equivalents:** Both [[NADH]] and NADPH are utilized.
*   **Substrates:** Primarily acts on shorter fatty acids (typically <16 carbons) to form long-chain fatty acids like Stearoyl-CoA (18C). 
*   **Conditions:** The pathway operates best under conditions of Anaerobiosis and is highly favored by a high NADH/NAD+ ratio.
*   **Purpose:** Primarily produces long-chain fatty acids for direct incorporation into Mitochondrial lipids.

**Mechanism of Mitochondrial Elongation:**
The mitochondrial elongation pathway essentially operates as the reverse of [[Beta-oxidation of fatty acids]], utilizing independent enzymes. The key difference is that the final reduction step (reducing the enoyl double bond) uses an NADPH-dependent Enoyl-CoA reductase rather than the FAD-linked enzyme of catabolism.

> [!warning] Diagram Alert
> flowchart comparing the sequential biochemical steps of the microsomal and mitochondrial fatty acid elongation pathways

---

### Comparison of Elongation Systems

| Feature | Microsomal elongation system | Mitochondrial elongation system |
| :--- | :--- | :--- |
| **Primary Location** | Smooth Endoplasmic Reticulum | Mitochondria |
| **Major Role** | Elongation of C16 and pre-existing PUFAs | Elongation of short/medium chain fatty acids (<C16) |
| **Carbon Donor** | Malonyl-CoA | Acetyl-CoA |
| **Reducing Equivalents**| NADPH | NADH and NADPH |
| **Carrier Molecule** | Coenzyme A | Coenzyme A |
| **Dependence** | Aerobic conditions | Favored by Anaerobiosis and high NADH/NAD+ ratio |

---

### Funny & Easy Mnemonic
To easily remember the distinct carbon donors for the two different elongation systems, remember:
> **"Micro M & Mito A"**
> *   **Micro**somes use **M**alonyl-CoA
> *   **Mito**chondria use **A**cetyl-CoA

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
