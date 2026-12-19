---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 850
---

# Corticotropes

### Overview and Histology
*   **Location:** Corticotropes are specialized endocrine cells located in the anterior pituitary gland (also known as the [[adenohypophysis]] or pars distalis).
*   **Population:** They constitute approximately 10% of the total secretory cells in the anterior pituitary.
*   **Staining:** They are classified histologically as **basophils** (along with thyrotropes and gonadotropes).
*   **Primary Secretion:** Their main secretory product is [[adrenocorticotropic hormone]] (ACTH), which is released into the systemic circulation to act on the [[adrenal cortex]].

**Mnemonic:** To remember which anterior pituitary hormones are secreted by basophilic cells (including corticotropes), use **B-FLAT**:
*   **B**asophils secrete:
*   **F**SH
*   **L**H
*   **A**CTH
*   **T**SH

### Embryology and Differentiation
*   The differentiation of corticotropes from precursor cells in the Rathke pouch relies heavily on the transcription factor TPIT. 
*   TPIT acts in concert with other transcription factors to promote the specific corticotrope lineage and induce the expression of the POMC gene.
*   **Clinical Application:** Mutations in the human TPIT gene lead to isolated ACTH deficiency. This manifests clinically as a form of secondary adrenal insufficiency, requiring the patient to receive lifelong replacement therapy with [[glucocorticoids]].

### Synthesis and Processing of ACTH
*   **Precursor Molecule:** Corticotropes synthesize a large precursor polyprotein called proopiomelanocortin (POMC).
*   POMC contains the amino acid sequences for several bioactive peptides, including ACTH and melanocyte-stimulating hormone (MSH).
*   **Proteolytic Cleavage:** The processing of POMC is tissue-specific based on the presence of prohormone convertase enzymes. 
    *   Pituitary corticotropes express exclusively prohormone convertase 1 (PC1). 
    *   PC1 cleaves the POMC precursor to release ACTH as the primary bioactive peptide.
    *   *(Note: In contrast, other cell types like specific neurons and keratinocytes express both PC1 and PC2, allowing further cleavage of ACTH into MSH).*

> [!warning] Diagram Alert
> Flowchart demonstrating the synthesis of proopiomelanocortin (POMC) in corticotropes and its specific proteolytic cleavage by PC1 to yield biologically active ACTH

### Regulation of Secretion (The Hypothalamic-Pituitary-Adrenal Axis)
The secretion of ACTH from corticotropes is tightly regulated by the Adrenal Gland, systemic feedback loops, and higher brain centers.

#### 1. Hypothalamic Stimulation
*   **Trigger:** [[Corticotropin-releasing hormone]] (CRH or CRF) is the primary stimulator of corticotropes.
*   **Source:** CRH is a 41-amino-acid peptide produced by magnocellular neurons in the paraventricular nucleus of the hypothalamus.
*   **Delivery:** It is secreted into the primary capillary plexus in the median eminence and travels directly to the anterior pituitary via the hypothalamohypophysial portal vessels.

#### 2. Negative Feedback
*   The primary inhibitor of corticotrope secretion is [[cortisol]] (the end-product glucocorticoid secreted by the adrenal cortex).
*   Elevated systemic levels of cortisol exert negative feedback on both the hypothalamus (decreasing CRH release) and directly on the corticotropes in the anterior pituitary (decreasing ACTH release).

#### 3. Physiologic Modulators
*   **Stress:** Severe emotional and physical stress (e.g., fear, anxiety, surgery, or injury) causes marked increases in ACTH secretion. This is mediated by afferent nerve pathways from the [[amygdala]] and reticular formation converging on the paraventricular nucleus to stimulate CRH release.
*   **Circadian Rhythm:** There is a distinct diurnal rhythm to corticotrope activity, which is driven by excitatory inputs from the [[suprachiasmatic nucleus]] of the hypothalamus. In healthy individuals, ACTH and cortisol levels peak in the early morning just before waking and reach their lowest points in the late evening.
*   **Baroreceptors:** Input from arterial baroreceptors exerts an inhibitory effect on the axis via the nucleus of the tractus solitarius.

> [!warning] Diagram Alert
> Schematic of the Hypothalamic-Pituitary-Adrenal (HPA) axis showing CRH release from the hypothalamus stimulating pituitary corticotropes, subsequent ACTH release stimulating the adrenal cortex, and cortisol exerting negative feedback on both the pituitary and hypothalamus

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
