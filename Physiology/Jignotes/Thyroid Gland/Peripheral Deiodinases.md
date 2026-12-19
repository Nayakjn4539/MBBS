---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 881
---

# Peripheral Deiodinases

Peripheral metabolism and degradation of [[thyroid hormones]] are primarily mediated by a specific group of enzymes known as deiodinases. These enzymes are responsible for the peripheral activation of the prohormone tetraiodothyronine (T4) into the biologically active [[triiodothyronine]] (T3), as well as its inactivation into [[reverse triiodothyronine]] (RT3). The majority of the circulating T3 and RT3 is formed from the peripheral deiodination of T4 within various tissues, whereas only very small amounts are secreted directly by the thyroid gland.

> [!warning] Diagram Alert
> Flowchart demonstrating the peripheral conversion of T4 into active T3 or inactive RT3 by deiodinase enzymes in target tissues

#### Biochemical Composition
A unique structural feature of all deiodinases is that they contain the rare amino acid [[selenocysteine]]. The trace element [[selenium]] present within this amino acid is strictly essential for the oxidoreductive catalytic activity of these enzymes. 

#### Types and Distribution of Deiodinases
There are three main types of deiodinases, which are distributed selectively across various organs and tissues in the body to regulate local and systemic thyroid hormone availability.

| Enzyme Type | Primary Tissue Locations |
| :--- | :--- |
| **Type 1 (D1)** | Liver, [[kidney]], thyroid gland, and [[pituitary gland]]. |
| **Type 2 (D2)** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], brain, pituitary gland, placenta, and [[brown fat]]. |
| **Type 3 (D3)** | Brain and reproductive tissues. |

**Special Functional Roles of Type 2 Deiodinase (D2):**
*   **Hypothalamic-Pituitary Feedback:** The pituitary gland expresses high-affinity Type 2 deiodinase (D2), which converts circulating T4 that enters the thyrotropes into intracellular T3. This intracellular T3 mediates the negative-feedback loop that inhibits the secretion of [[thyroid-stimulating hormone]] (TSH).
*   **Neurological Function:** Within the [[central nervous system]], astrocytes utilize D2 to convert T4 into T3 for brain tissue use. Following a thyroidectomy, there is a sharp compensatory increase in brain D2 activity to maintain local thyroid hormone levels.

#### Pharmacological and Clinical Relevance
Peripheral deiodinases are important therapeutic targets in the treatment of severe[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] or thyroid storm. 
*   The antithyroid drug propylthiouracil actively inhibits D2 deiodinase, which effectively reduces the peripheral conversion of T4 into the more potent T3 across many extrathyroidal tissues. 
*   Conversely, another common antithyroid drug, methimazole, does *not* inhibit peripheral deiodinase activity.

> **Mnemonic for Deiodinase Locations!**
> To remember where the different deiodinases are located, use the phrase: **"1 Filter, 2 Brawn & Brains, 3 Baby Brains"**
> *   **D1 (1 Filter):** Found in the major "filtering" and processing organs (Liver, Kidney) + Thyroid/Pituitary.
> *   **D2 (2 Brawn & Brains):** Found in muscles and central controllers (Skeletal muscle, Brown fat, Brain, Pituitary, Placenta).
> *   **D3 (3 Baby Brains):** Found in Reproductive tissues (making babies) and the Brain.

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
