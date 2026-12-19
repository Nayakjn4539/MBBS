---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 674
---

# Biotin

### Overview and Synonyms
[[Vitamin B7|Biotin]] is a water-soluble B-complex vitamin essential for the metabolism of carbohydrates, lipids, and amino acids. 
*   **Synonyms:** Vitamin B7, Vitamin H, Coenzyme R, Anti-egg white injury factor.

### Chemistry and Structure
*   **Core Structure:** Consists of two fused rings (an imidazole ring and a thiophene ring) with a valeric acid side chain. (Chemical name: Hexahydro-2-oxo-1-thieno-3,4-imidazole-4 valeric acid).
*   **Active Form:** Biocytin (also known as $\epsilon$-N-biotinyl-lysine or Carboxybiotin). 
*   **Linkage:** The carboxyl group of the valeric acid side chain forms an amide linkage with the $\epsilon$-amino group of a specific [[lysine]] residue in the target apoenzyme.

> [!warning] Diagram Alert
> Chemical structure of Biotin showing the fused imidazole and thiophene rings with a valeric acid side chain covalently linked to a lysine residue

### Dietary Sources and Requirements
*   **Dietary Sources:** Widely distributed in both animal and plant foods. Richest sources include liver, [[kidney]], egg yolk, [[milk]], tomatoes, and grains. 
*   **Endogenous Synthesis:** Humans cannot synthesize biotin themselves, but it is actively synthesized by the normal intestinal microflora (bacterial flora), which provides a significant portion of the body's daily requirement.
*   **Required Daily Allowance (RDA):** Approximately 25-50 Âµg/day for adults. 
*   **Increased Requirement:** Required in higher amounts during pregnancy, [[Physiology of Lactation|lactation]], and during prolonged antibiotic therapy (which destroys the biotin-synthesizing gut bacteria).

### Biochemical Functions and Coenzyme Role
Biotin primarily acts as a coenzyme for **ATP-dependent carboxylation reactions** (Carbon dioxide fixation). It serves as a carrier for $CO_2$, facilitating the transfer of carboxyl groups to substrates. It also plays a role in gene expression via histone biotinylation.

*Mnemonic for Biotin-dependent reactions:* Remember the **"ABC"** of Carboxylation:
**A** = **A**TP required
**B** = **B**iotin acts as a coenzyme
**C** = **C**O2 is added to the substrate

| Enzyme | Substrate $\rightarrow$ Product | Metabolic Pathway / Significance |
| :--- | :--- | :--- |
| **Pyruvate carboxylase** | [[Pyruvate]] $\rightarrow$ [[Oxaloacetate]] | Crucial first step in [[Gluconeogenesis]]; replenishes TCA cycle intermediates. |
| **[[Acetyl-CoA carboxylase]]** | Acetyl-CoA $\rightarrow$ Malonyl-CoA | Rate-limiting step in Fatty acid synthesis (Lipogenesis). |
| **Propionyl-CoA carboxylase** | [[Propionyl-CoA]] $\rightarrow$ D-methylmalonyl-CoA | Required for the metabolism of odd-chain fatty acids and branched-chain amino acids. |
| **Beta-methyl-crotonyl-CoA carboxylase** | Beta-methylcrotonyl-CoA $\rightarrow$ Beta-methylglutaconyl-CoA | Essential for the catabolism of [[Leucine]] (a branched-chain amino acid). |

#### Biotin-Independent Carboxylation Reactions
Not all carboxylases use biotin. It is highly important for exams to distinguish biotin-*independent* reactions:
*   Carbamoyl phosphate synthetase I and II (Urea cycle and Pyrimidine synthesis)
*   Malic enzyme
*   Phosphoribosylaminoimidazole carboxylase (Purine synthesis)
*   Vitamin K-dependent $\gamma$-carboxylation of [[glutamic acid]]

### Avidin and "Egg-White Injury"
*   **Avidin**: A heat-labile glycoprotein found in raw egg white.
*   **Mechanism of Toxicity:** Avidin binds non-covalently to biotin with extremely high affinity, preventing its absorption from the intestine.
*   **Egg-white injury**: Consuming large quantities of raw egg whites (e.g., >20 eggs/day) induces a severe biotin deficiency. 
*   *Note:* Boiling or cooking the egg denatures the avidin, destroying its biotin-binding capacity and eliminating the risk.

### Deficiency Manifestations
Biotin deficiency is rare due to its widespread availability in food and continuous synthesis by intestinal bacteria. However, it can be induced by prolonged consumption of raw egg whites or prolonged use of broad-spectrum oral antibiotics.

**Clinical Signs & Symptoms:**
1.  **Dermatological:** Scaly, [[seborrheic dermatitis]], and erythematous rash.
2.  **Hair loss:** Thinning of hair, graying of hair, and circumocular alopecia (hair loss around the eyes, leading to a "spectacled-eye" appearance).
3.  **Neurological:** Depression, hallucinations, lethargy, muscle pain (myalgia), and generalized fatigue.
4.  **Leiner's disease (Erythroderma desquamativum):** A severe exfoliative dermatitis seen in young, breast-fed infants. It is often associated with persistent diarrhea. This is caused by low biotin content in human milk coupled with poor intestinal absorption.
5.  **Multiple carboxylase deficiency:** A rare inborn error where the body cannot properly attach or detach biotin to its target enzymes, leading to severe metabolic ketoacidosis and neurological issues. 

### Diagnostic Assessment of Biotin Deficiency
*   Decreased urinary biotin concentration.
*   Elevated serum and urine propionic acid levels (due to impaired Propionyl-CoA carboxylase).
*   Decreased activity of biotin-dependent enzymes in cultured lymphocytes.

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
