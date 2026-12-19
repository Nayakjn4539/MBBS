---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 858
---

# Magnocellular Neurons

### Definition and Location
Magnocellular neurons are large neurosecretory cells whose cell bodies are located in two specific nuclei of the Adrenal Gland:
*   **Supraoptic nucleus (SON)**
*   **Paraventricular nucleus (PVN)**

### Anatomy and Projections
*   **Hypothalamohypophyseal tract**: The axons of magnocellular neurons project downward from the hypothalamus, pass through the infundibular stalk (pituitary stalk), and terminate directly in the posterior pituitary gland (also known as the [[neurohypophysis]] or pars nervosa).
*   **Capillary Bed Termination**: Unlike the anterior pituitary, which is controlled by hormones released into a portal vascular system, magnocellular axons terminate directly on a rich bed of fenestrated capillaries in the posterior lobe. Here, they secrete their neurohormones directly into the systemic circulation.
*   **Supporting Cells**: The axonal terminals are supported by specialized glial-like cells called pituicytes.

> [!warning] Diagram Alert
> Anatomy of the hypothalamohypophyseal tract showing cell bodies in the PVN and SON of the hypothalamus, with long axons projecting down the infundibular stalk and terminating on capillary beds in the posterior pituitary

### Hormones Synthesized
Individual magnocellular neurons are highly hormone-specific, producing only one of two small peptide hormones (each 9 amino acids long):
1.  **[[Antidiuretic hormone]] (ADH)**, also known as **Arginine vasopressin (AVP)**.
2.  **[[Oxytocin]]**.
*Note: Both the SON and PVN contain a mixture of oxytocin-producing and ADH-producing cells.*

### Biosynthesis, Transport, and Secretion
*   **Preprohormone Synthesis**: Hormones are initially synthesized in the ribosomes of the neuronal cell body as larger precursor molecules.
    *   **Preprovasophysin**: Precursor for ADH, consisting of a signal peptide, ADH, neurophysin II, and a glycopeptide.
    *   **Preprooxyphysin**: Precursor for oxytocin, consisting of a signal peptide, oxytocin, and neurophysin I (lacks the glycopeptide).
*   **Packaging**: The signal peptide is cleaved in the [[endoplasmic reticulum]]. The remaining prohormone is packaged into secretory granules within the [[Golgi apparatus]].
*   **Axonal Transport**: The secretory granules are transported down the axon along the infundibular stalk via a fast, ATP-dependent [[axonal transport]] mechanism.
*   **Proteolytic Cleavage**: During transit, the prohormones undergo proteolytic cleavage to produce equimolar amounts of the active hormone and its corresponding neurophysin carrier protein.
*   **Storage (Herring Bodies)**: The mature secretory granules are stored in the bulbous axonal termini in the posterior pituitary. Under light microscopy, these localized expansions filled with secretory granules are visible as **[[Herring bodies]]**.
*   **Exocytosis**: Upon arrival of an [[action potential]], the granules release their contents (free hormone and neurophysin) into the systemic circulation via calcium-dependent exocytosis.

> *Mnemonic for Neurophysins:* **O1 - V2**
> **O**xytocin pairs with Neurophysin **I**
> **V**asopressin (ADH) pairs with Neurophysin **II**

### Electrical Activity and Discharge Patterns
Like standard neurons, magnocellular neurons generate and conduct action potentials. At rest, they are either silent or discharge at low, irregular rates (0.1–3 spikes/second). When stimulated, they exhibit distinct firing patterns:
*   **Oxytocin-secreting neurons**: In response to a stimulus like suckling at the nipples, these neurons exhibit a synchronous, high-frequency discharge after a brief latency. This releases a massive pulse of oxytocin, driving the [[milk ejection reflex]].
*   **Vasopressin-secreting neurons**: In response to stimuli such as increased blood osmolality (dehydration) or loss of [[Blood Volume Measurement|blood volume]] (hemorrhage), these neurons exhibit an initial steady increase in firing rate, which transitions into a characteristic **phasic discharge** pattern to release ADH.

### Clinical Significance
#### Hypophysectomy vs. Pituitary Stalk Lesions
Because ADH and oxytocin are synthesized in the hypothalamus and merely stored in the pituitary, surgical removal of the pituitary gland (hypophysectomy) does not permanently stop the synthesis of these hormones. 
*   **Post-Hypophysectomy**: After a period of weeks, the severed proximal ends of the hypothalamohypophyseal tract undergo histological modification. Pituicytes form around the cut nerve endings, new secretory vacuoles develop, and hormone secretion directly into the bloodstream resumes, often returning to normal levels.
*   **High Stalk Lesions**: Conversely, if a lesion occurs high up on the pituitary stalk, it can cause retrograde degeneration, leading to the death of the neuronal cell bodies within the PVN and SON. This results in permanent hormone deficiency, manifesting clinically as Central Diabetes Insipidus.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
