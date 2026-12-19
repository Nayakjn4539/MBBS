---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 76
---

# Threonine

### Chemistry and Classification of Threonine

Threonine is a standard, protein-forming alpha-amino acid with distinct biochemical properties. 

*   **Chemical Nature:** It is an aliphatic, neutral, and polar amino acid. 
*   **Functional Group:** It contains a hydroxyl group (-OH) in its side chain, similar to [[serine]] and [[tyrosine]].
*   **Nutritional Requirement:** It is an **[[Amino Acid|essential amino acid]]**, meaning it cannot be synthesized by the human body and must be supplied through the diet.
*   **Metabolic Fate:** It is primarily a **glucogenic amino acid** (yielding precursors for [[gluconeogenesis]]), though some pathways also yield small amounts of ketogenic precursors depending on the specific enzyme pathway utilized.

**Mnemonic for Essential Amino Acids:**
> **PVT TIM HALL** 
> *Phenylalanine, Valine, Threonine, Tryptophan, Isoleucine, Methionine, Histidine, Arginine, Leucine, Lysine.*

**Mnemonic for Hydroxyl-Containing Amino Acids:**
> **S**ome **T**hings **Y**ield -OH 
> *Serine, Threonine, Tyrosine*

---

### Metabolism of Threonine

A unique and highly testable feature of threonine is that it **does not undergo transamination** to initiate its catabolism. Instead, it undergoes direct deamination or cleavage.

> [!warning] Diagram Alert
> Flowchart showing the dual catabolic pathways of Threonine: one leading to Succinyl-CoA via Alpha-ketobutyrate and the other leading to Glycine and Acetaldehyde via Threonine aldolase.

#### 1. Dehydration and Deamination Pathway
*   **Enzyme:** Threonine dehydratase (an amino acid dehydrase requiring pyridoxal phosphate / PLP as a coenzyme).
*   **Process:** Undergoes non-oxidative deamination by dehydration.
*   **Intermediates & End Products:** 
    1. Converted to alpha-ketobutyrate and [[ammonia]].
    2. Alpha-ketobutyrate undergoes oxidative decarboxylation to form [[propionyl-CoA]].
    3. Propionyl-CoA is subsequently converted to succinyl-CoA, which enters the [[Citric Acid Cycle|TCA cycle]] (making it glucogenic).

#### 2. Aldolase Cleavage Pathway
*   **Enzyme:** Threonine aldolase.
*   **Process:** Direct cleavage of the amino acid structure.
*   **End Products:** [[Glycine]] and acetaldehyde. 
    *   *Note:* The generated glycine can further enter [[one-carbon metabolism]] or be converted to serine.

| Enzyme | Coenzyme / Cofactor | End Products | Metabolic Fate |
| :--- | :--- | :--- | :--- |
| **Threonine dehydratase** | Pyridoxal phosphate | Alpha-ketobutyrate, Ammonia | Enters TCA cycle via Succinyl-CoA |
| **Threonine aldolase** | Pyridoxal phosphate | Glycine, Acetaldehyde | Gluconeogenesis / One-carbon metabolism |

---

### Biological and Clinical Significance of Threonine

#### 1. Protein Phosphorylation and Regulation
Because threonine possesses a free hydroxyl group, it serves as a critical site for reversible **phosphorylation**. 
*   **Action:** Specific protein kinases add a phosphate group to the -OH of threonine, and protein phosphatases remove it.
*   **Significance:** This covalent modification acts as a biological switch, activating or deactivating enzymes, receptors, and downstream signaling cascades.

#### 2. O-Linked Glycosylation
Threonine and serine are the primary attachment sites for **O-linked glycosylation** in the [[Golgi apparatus]].
*   **Mechanism:** Sugar residues (such as N-acetylgalactosamine) are attached to the oxygen atom of the hydroxyl group.
*   **Significance:** Essential for the formation of [[glycoproteins]], mucins (providing lubrication in the GI and respiratory tracts), and determining [[blood group antigens]].

#### 3. PEST Sequence and Protein Degradation
Threonine is an integral component of the **PEST sequence**.
*   **Components:** **P**roline, **E** (Glutamate), **S**erine, **T**hreonine.
*   **Significance:** Proteins containing this amino acid sequence in their N-terminal region are targeted for rapid, [[ubiquitin]]-mediated degradation in the [[proteasome]]. This is crucial for regulating short-lived proteins like cyclins during the cell cycle.

#### 4. Synthesis of Specialized Compounds
*   **[[Vitamin B12]] Structure:** Threonine undergoes decarboxylation to form **propanolamine**, which is a vital structural constituent of cobalamin (Vitamin B12).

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
