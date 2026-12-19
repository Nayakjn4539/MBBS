---
status: pending
tags: []
subject: Biochemistry
topic: Minerals
up: 687
---

# Molybdenum

### Molybdenum Overview
Molybdenum (Mo) is an essential trace element (micromineral) required by the human body in minute quantities. It acts as a crucial cofactor for a select group of oxidoreductase enzymes, participating intimately in internal electron transfers during biological oxidation-reduction reactions.

---

### Dietary Sources and Daily Requirements
*   **Dietary Sources:** Widely distributed in both plant and animal foods. 
    *   *Animal sources:* Liver and [[kidney]] (good sources).
    *   *Plant sources:* Whole grains, legumes, cereals, and leafy vegetables. (Note: Content in grains varies based on the soil where they are grown).
*   **Recommended Dietary Allowance (RDA):** 
    *   Adults: Approximately **75-250 Âµg/day** (or 0.15-0.5 mg/day).
    *   Children: 0.05 to 0.3 mg/day.

---

### Absorption, Storage, and Excretion
*   **Absorption:** Dietary Molybdenum is highly and effectively absorbed (60%-70%) by the small intestine.
*   **Storage:** Minimal tissue storage in the body. The highest concentration is found in the liver, followed by kidney and bone.
*   **Excretion:** Primarily excreted via urine and [[bile]]. 
    *   *Note:* Diets high in [[Protein|protein]] and [[cysteine]] increase the urinary excretion of Molybdenum.

---

### Biochemical Functions & Molybdoenzymes
Molybdenum is biologically active as a component of molybdoprotein (a substituted pterin to which molybdenum is bound by two sulfur atoms). It serves as a vital cofactor for several specific enzymes.

**Mnemonic to remember Molybdenum-dependent enzymes:**
> **"MOly plays the SAX"**
> **MO**lybdenum is required for:
> **S** - Sulfite oxidase
> **A** - Aldehyde oxidase
> **X** - Xanthine oxidase

| Enzyme | Metabolic Function | Clinical Significance |
| :--- | :--- | :--- |
| **Xanthine oxidase** | Catalyzes the oxidation of hypoxanthine to xanthine, and xanthine to [[Uric Acid Synthesis Inhibitors\|uric acid]] in purine catabolism. | Contains Mo, Iron, Sulfur, and FAD. Inhibition of this enzyme by allopurinol is used to treat gout. |
| **Sulfite oxidase** | Oxidizes inorganic sulfite to sulfate, a critical step in the catabolism of sulfur-containing amino acids ([[methionine]] and cysteine). | Contains Mo and heme. Deficiency leads to severe neurological abnormalities. |
| **Aldehyde oxidase** | Oxidizes various aldehydes to their corresponding carboxylic acids. | Important in the metabolism of certain drugs and xenobiotics. |

> [!warning] Diagram Alert
> flowchart showing the role of molybdenum-dependent enzymes in purine and sulfur amino acid metabolism

---

### Interaction with Copper
There is a complex, antagonistic metabolic relationship between Molybdenum and [[Copper]]:
*   **Synergism (Low Doses):** Trace amounts of Mo help in the proper utilization of copper.
*   **Antagonism (High Doses):** High dietary intake of Molybdenum significantly impairs copper absorption in the intestine. It binds to copper, forming insoluble complexes that prevent its utilization. This can induce a secondary [[Copper#Copper Deficiency|copper deficiency]], manifesting as [[Hypochromic Microcytic Anemia|microcytic anemia]] and low tissue copper levels. 
*   *Therapeutic application:* Because of this antagonism, Mo compounds (like tetrathiomolybdate) are sometimes investigated/utilized in the treatment of [[Wilson's disease]] to reduce toxic copper loads.

---

### Clinical Disorders Associated with Molybdenum

#### 1. Molybdenum Deficiency
Because Molybdenum is ubiquitous in foods, isolated dietary deficiency is exceedingly rare in humans but can occur in patients on long-term total parenteral nutrition without trace mineral supplementation. 
*   **Biochemical Hallmarks:** 
    *   Decreased xanthine oxidase activity $\rightarrow$ Xanthinuria (increased urinary xanthine) and **hypouricemia** (low plasma and urinary uric acid).
    *   Decreased sulfite oxidase activity $\rightarrow$ accumulation of toxic sulfites.
*   **Clinical Presentation:** 
    *   Severe neurologic abnormalities (due to sulfite oxidase dysfunction).
    *   Increased incidence of [[Alcohol - Acute and Chronic|esophageal cancer]] has been epidemiologically linked to Mo-deficient soils in certain geographic regions.

#### 2. Molybdenum Toxicity (Molybdenosis)
Excessive intake of Mo results in a toxic state known as molybdenosis.
*   **Pathogenesis:** Mainly due to the antagonistic depletion of copper. 
*   **Clinical Features:**
    *   Growth retardation
    *   [[Definition and Classification of Anemia|Anemia]] (secondary to copper deficiency)
    *   Diarrhea
*   **Management:** Administration of copper and cysteine is highly effective in removing excess Mo from the body and reversing toxicity symptoms.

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
