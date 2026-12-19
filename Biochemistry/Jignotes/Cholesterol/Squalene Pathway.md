---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 383
---
# Squalene Pathway

### The Squalene Pathway in Cholesterol Biosynthesis

The squalene pathway represents the later stages of cholesterol biosynthesis, specifically focusing on the conversion of 5-carbon isoprenoid units into the 30-carbon linear molecule squalene, followed by its cyclization to form the first cyclic sterol, lanosterol. This sequence occurs in the [[cytosol]] and the [[Cytoplasm and its organelles|smooth endoplasmic reticulum]] (SER) of primarily the liver, but also the [[adrenal cortex]], testes, [[ovaries]], and intestine.

> [!warning] Diagram Alert
> Flowchart demonstrating the condensation of 5-carbon isoprenoid units (IPP and DPP) up to 30-carbon Squalene, followed by its cyclization to Lanosterol, and eventually Cholesterol

#### Stage 1: Formation of Isoprenoid Units (Prerequisite Step)
Before squalene can be synthesized, the body must generate 5-carbon building blocks from [[Mevalonate Pathway|mevalonate]] (6C), which is the product of the rate-limiting enzyme [[HMG-CoA reductase]].
*   Mevalonate is phosphorylated by [[Adenosine Triphosphate|ATP]] and decarboxylated to form two active 5-carbon (isoprenoid) units:
    1.  **Isopentenyl pyrophosphate (IPP)**
    2.  **Dimethylallyl pyrophosphate (DPP)** (an isomer of IPP)

#### Stage 2: Condensation to Squalene (30C)
The assembly of the 30-carbon squalene requires the sequential condensation of six 5-carbon isoprenoid units. Each condensation step is driven by the hydrolysis and release of pyrophosphate ($PP_i$), making the reactions metabolically irreversible.

1.  **Formation of Geranyl pyrophosphate (10C):**
    *   One molecule of isopentenyl pyrophosphate (5C) condenses in a head-to-tail manner with one molecule of dimethylallyl pyrophosphate (5C).
    *   **Enzyme:** Geranyl transferase (or prenyl transferase).
    *   **Product:** Geranyl pyrophosphate (GPP) (10C) + $PP_i$.
2.  **Formation of Farnesyl pyrophosphate (15C):**
    *   Another molecule of isopentenyl pyrophosphate (5C) condenses head-to-tail with the newly formed geranyl pyrophosphate (10C).
    *   **Product:** Farnesyl pyrophosphate (FPP) (15C) + $PP_i$.
3.  **Formation of Squalene (30C):**
    *   Two molecules of farnesyl pyrophosphate (15C) undergo a head-to-head condensation and a simultaneous reduction.
    *   **Enzyme:** Squalene synthase (a microsomal enzyme).
    *   **Cofactors:** [[NADPH]] (acting as the reducing agent) and $Mg^{2+}$ or $Mn^{2+}$.
    *   **Product:** Squalene (30C) + 2 $PP_i$.

#### Stage 3: Cyclization of Squalene to Lanosterol
Squalene is a non-phosphorylated, highly hydrophobic, linear molecule that requires an intracellular sterol carrier protein to keep it soluble in the aqueous cytosol.

1.  **Epoxidation of Squalene:**
    *   Squalene reacts with molecular oxygen ($O_2$) and NADPH to form an epoxide intermediate.
    *   **Enzyme:** Squalene epoxidase (also called squalene monooxygenase).
    *   **Reaction:** Squalene + $O_2$ + NADPH + $H^+$ $\rightarrow$ Squalene 2,3-epoxide + $H_2O$ + $NADP^+$.
2.  **Cyclization to Lanosterol:**
    *   The hydroxylation at C3 triggers a complex cascade of electron shifts that results in the closure of four fused rings.
    *   **Enzyme:** Lanosterol cyclase (or oxidosqualene cyclase).
    *   **Product:** Lanosterol (30C).
    *   *Significance:* Lanosterol is the very first cyclic intermediate (first sterol) in the cholesterol biosynthesis pathway.

#### Stage 4: Conversion of Lanosterol to Cholesterol (Summary)
The conversion of lanosterol (30C) to cholesterol (27C) is a multi-step process involving approximately 19 enzymatic reactions within the [[endoplasmic reticulum]].
*   **Key modifications include:**
    1.  Removal of three methyl groups (one from C14 and two from C4), releasing them as $CO_2$ (or formate).
    2.  Migration of the double bond from C8-C9 to C5-C6.
    3.  Saturation of the double bond in the hydrocarbon side chain.
*   **End Product:** Cholesterol (27C).

---

### Summary of Intermediates in the Squalene Pathway

| Substrate | Added Reactant | Enzyme | Product Generated | Carbon Count |
| :--- | :--- | :--- | :--- | :--- |
| Isopentenyl pyrophosphate | Dimethylallyl pyrophosphate | Geranyl transferase | Geranyl pyrophosphate | 10C |
| Geranyl pyrophosphate | Isopentenyl pyrophosphate | Geranyl transferase | Farnesyl pyrophosphate | 15C |
| 2 $\times$ Farnesyl pyrophosphate | NADPH | Squalene synthase | Squalene | 30C |
| Squalene | $O_2$, NADPH | Squalene epoxidase | Squalene 2,3-epoxide | 30C |
| Squalene 2,3-epoxide | - | Lanosterol cyclase | Lanosterol | 30C |
| Lanosterol | Multiple steps | Series of 19 enzymes | Cholesterol | 27C |

> **Mnemonic for the Squalene Pathway Intermediates:**
> "* **I** **D**on't **G**et **F**at **S**weating **L**ately *"
> * **I** = Isopentenyl pyrophosphate (5C)
> * **D** = Dimethylallyl pyrophosphate (5C)
> * **G** = Geranyl pyrophosphate (10C)
> * **F** = Farnesyl pyrophosphate (15C)
> * **S** = Squalene (30C)
> * **L** = Lanosterol (30C)

### Alternative Fates of Isoprenoid Intermediates
The intermediates formed during the synthesis of squalene serve as crucial branch points for the synthesis of other essential biological molecules:
*   **From Farnesyl pyrophosphate (15C):**
    *   **[[Coenzyme Q]] (Ubiquinone):** Essential [[Squalene Pathway|electron carrier]] in the mitochondrial electron transport chain.
    *   **Dolichol:** A long-chain isoprenoid required for N-linked glycosylation of proteins.
    *   **Prenylation of proteins:** Farnesyl (15C) or geranylgeranyl (20C) groups are covalently attached to certain intracellular proteins (like GTP-binding proteins), allowing them to anchor to lipid membranes and facilitating protein trafficking.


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
