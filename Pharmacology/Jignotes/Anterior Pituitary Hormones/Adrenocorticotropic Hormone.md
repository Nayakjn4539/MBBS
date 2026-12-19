---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 236
---

# Adrenocorticotropic Hormone

### Adrenocorticotropic Hormone ([[Adrenocorticotropic Hormone|ACTH]])

#### Overview
*   **Synonyms**: Corticotropin.
*   **Source**: Secreted by specialized cells known as corticotrophs, which reside in the anterior pituitary gland. These cells constitute approximately 20% of the total anterior pituitary cells.
*   **Target Organ**: Primarily targets the [[adrenal cortex]].

#### Synthesis and Processing
ACTH is not synthesized directly as a standalone peptide but is cleaved from a much larger precursor molecule.
*   **Precursor**: Synthesized from a large precursor polypeptide known as proopiomelanocortin (POMC).
*   **Enzymatic Cleavage**: In the anterior pituitary, POMC undergoes proteolytic processing mediated by enzymes, specifically prohormone convertase 1/3 (PCSK1/3), to yield biologically active ACTH.
*   **Co-secreted Peptides**: The cleavage of POMC simultaneously generates several other important bioactive peptides alongside ACTH, which include:
    *   Melanocyte-stimulating hormones (e.g., Î±-MSH, Î²-MSH, Î³-MSH).
    *   Lipotropins (e.g., Î²-LPH, Î³-LPH).
    *   Î²-endorphin (an endogenous opioid peptide).

> [!warning] Diagram Alert
> Flowchart showing the proteolytic processing of the precursor proopiomelanocortin (POMC) into ACTH, melanocyte-stimulating hormones, lipotropins, and beta-endorphin within the corticotrophs

#### Regulation of Secretion
The regulation of ACTH is a classic example of a neuroendocrine feedback loop, formally known as the hypothalamic-pituitary-adrenal axis (HPA axis).
*   **Stimulation**: The Adrenal Gland secretes [[corticotropin-releasing hormone]] (CRH or CRF), which travels through the portal circulation to the anterior pituitary to stimulate the synthesis and release of ACTH.
*   **Inhibition (Negative Feedback)**: Circulating [[Topical and Systemic Corticosteroids|corticosteroids]] (such as [[cortisol]] and corticosterone) exert a negative feedback effect on both the hypothalamus and the anterior pituitary, inhibiting further release of CRF and ACTH to maintain homeostasis.

#### Physiological Actions
*   **Adrenal Stimulation**: The primary physiological role of ACTH is to act on the adrenal cortex to control the synthesis and release of corticosteroids, predominantly [[glucocorticoids]] like cortisol. 

#### Clinical Pharmacology and Uses
While ACTH is a critical endogenous hormone, its direct therapeutic application is limited.
*   **Diagnostic Agents**: Cosyntropin, a synthetic derivative of ACTH, is widely used in clinical practice for the diagnostic assessment of adrenal cortex function. It is administered to test the adrenal glands' ability to produce cortisol (e.g., ACTH stimulation test for diagnosing adrenal insufficiency).
*   **Therapeutic Agents**: For systemic therapeutic purposes requiring anti-inflammatory or immunosuppressive effects, synthetic corticosteroids (such as prednisone or [[dexamethasone]]) are routinely preferred and utilized rather than administering exogenous ACTH.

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
