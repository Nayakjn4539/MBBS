---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 95
---
# Co-enzymes

### Understanding Co-enzymes

A co-enzyme is a low molecular weight, heat-stable, non-protein organic molecule that is essential for the biological activity of certain complex enzymes. They often act as a "second substrate" or "co-substrate" because they directly participate in the chemical reaction by binding to the enzyme active site, undergoing a chemical change, and then being released.

#### The Holoenzyme Concept
To understand where co-enzymes fit in the broader picture of [[Co-enzymes|enzymology]], it is essential to look at the structural components of a complex enzyme:
*   **[[Enzyme|Apoenzyme]]**: The protein portion of the enzyme. It is heat-labile and biologically inactive on its own.
*   **Co-factor / Co-enzyme**: The non-protein component required for activity. 
*   **Holoenzyme**: The active, complete enzyme formed by the combination of the apoenzyme and its co-enzyme/co-factor.

**Equation:**
`Apoenzyme (inactive protein) + Co-enzyme (active non-protein) = Holoenzyme (active complex)`

> [!warning] Diagram Alert
> flowchart showing the combination of an inactive apoenzyme and an organic coenzyme to form a fully functional holoenzyme complex

#### Key Properties of Co-enzymes
*   **Composition**: They are organic molecules, heavily derived from water-soluble vitamins, predominantly the [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]].
*   **Physical traits**: They have a low molecular weight, are highly dialyzable, and are remarkably heat-stable (unlike the protein apoenzymes, which are heat-labile).
*   **Versatility**: A single type of co-enzyme molecule can act as a partner for many different, highly specific apoenzymes.

---

### Classification of Co-enzymes

Co-enzymes are generally classified based on the functional groups or atoms they transfer during enzymatic reactions.

#### 1. Co-enzymes for Transfer of Groups (Other than Hydrogen)
These co-enzymes facilitate the transfer of specific chemical groups (e.g., amine, acyl, methyl, phosphate, or carbon dioxide groups) from one substrate to another. 
*   **Thiamine pyrophosphate (TPP)**: Transfers hydroxyethyl groups.
*   **Pyridoxal phosphate (PLP)**: Transfers amino groups.
*   **Co-enzyme A (CoA)**: Transfers acyl groups.
*   **[[Vitamin B7|Biotin]]**: Transfers carbon dioxide (carboxyl groups).
*   **Tetrahydrofolate (FH4 / THFA)**: Transfers one-carbon groups.
*   **[[Adenosine triphosphate]] (ATP)**: Transfers phosphate groups.

#### 2. Co-enzymes for Transfer of Hydrogen (Electrons)
These co-enzymes are critical for oxidation-reduction reactions catalyzed by [[oxidoreductases]]. They act as electron carriers.
*   **Nicotinamide adenine dinucleotide (NAD+)** and **NADP+**.
*   **Flavin adenine dinucleotide (FAD)** and **Flavin mononucleotide (FMN)**.

---

### Important Co-enzymes, Their Vitamin Precursors, and Associated Reactions

The vast majority of co-enzymes are derivatives of vitamins. The table below outlines the relationship between the dietary [[vitamins]], their active co-enzyme forms, and the specific metabolic reactions they assist.

| Vitamin Precursor | Active Co-enzyme Form | Principle Enzymatic Reaction / Function |
| :--- | :--- | :--- |
| **[[Vitamin B1\|Thiamine]]** (Vitamin B1) | Thiamine pyrophosphate (TPP) | Oxidative decarboxylation, Transketolase reactions |
| **[[Vitamin B2\|Riboflavin]]** (Vitamin B2) | Flavin adenine dinucleotide (FAD), Flavin mononucleotide (FMN) | Oxidation-reduction reactions (ETC, dehydrogenase actions) |
| **[[Vitamin B3\|Niacin]]** (Vitamin B3) | Nicotinamide adenine dinucleotide (NAD+), NADP+ | Oxidation-reduction reactions (Most dehydrogenases) |
| **[[Pantothenic acid]]** (Vitamin B5) | Co-enzyme A (CoA) | Transfer of acyl group |
| **[[Vitamin B6\|Pyridoxine]]** (Vitamin B6) | Pyridoxal phosphate (PLP) | [[Transamination]], Amino acid decarboxylation, Trans-sulfuration |
| **Biotin** (Vitamin B7/B8) | Biocytin | Carboxylation (CO2 fixation) |
| **[[Folic Acid\|Folic acid]]** (Vitamin B9) | Tetrahydrofolate (THFA/FH4) | One carbon transfer |
| **[[Vitamin B12\|Cobalamin]]** (Vitamin B12) | Methylcobalamin, Adenosylcobalamin | Transmethylation, Isomerization (Methyl-malonyl CoA mutase) |
| **Ascorbic acid** (Vitamin C) | Ascorbate | Hydroxylation reactions |
| *None (Synthesized in body)* | Lipoamide / Lipoate | Oxidative decarboxylation |

> **Funny & Easy Mnemonic for B-Complex Vitamins:** 
> *To remember the sequential order of B-Vitamins that form essential Co-enzymes:*
> **"T**he **R**omans **N**ever **P**ainted **P**yramids **B**efore **F**inding **C**leopatra"
> **T**hiamine (B1) âž” **R**iboflavin (B2) âž” **N**iacin (B3) âž” **P**antothenic Acid (B5) âž” **P**yridoxine (B6) âž” **B**iotin (B7) âž” **F**olic Acid (B9) âž” **C**obalamin (B12)

---

### Differentiating Related Terms: Co-enzyme vs. Prosthetic Group vs. Co-factor

While these terms are sometimes used interchangeably, medical enzymology strictly defines them based on their integration with the apoenzyme and their chemical nature:

1.  **Co-enzyme**: An organic, non-protein molecule that is *loosely* bound to the enzyme and frequently acts as a transport molecule (e.g., NAD+, CoA). It diffuses readily from the active site after the reaction.
2.  **Prosthetic group**: A non-protein organic molecule (often a co-enzyme or metalloenzyme component) that is *tightly or covalently integrated* into the apoenzyme structure (e.g., FAD, [[Heme]], Biotin).
3.  **Co-factor**: Often used to describe *inorganic molecules*, predominantly mineral ions or metal ions (e.g., Zn2+, Mg2+, Fe2+, Cu2+) that assist in enzyme function. They can be tightly integrated (metalloenzymes) or loosely associated (metal-activated enzymes).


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
