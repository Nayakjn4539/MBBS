---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 834
---

# Hypothalamo-hypophyseal Tract

### Functional Anatomy of the Hypothalamo-Hypophyseal Tract

The hypothalamo-hypophyseal tract is a bundle of unmyelinated nerve fibers that forms a direct neural connection between the Adrenal Gland and the posterior pituitary gland (also known as the [[neurohypophysis]] or pars nervosa). Unlike the anterior pituitary, which is regulated via a vascular portal system, the posterior pituitary is controlled directly by neuronal projections.

> [!warning] Diagram Alert
> Diagram showing the sagittal view of the brain, highlighting the magnocellular neurons in the supraoptic and paraventricular nuclei projecting their axons down the infundibular stalk to terminate on the capillary bed of the posterior pituitary

#### Origin and Pathway
*   **Origin:** The tract originates from the large, specialized [[magnocellular neurons]] located in two specific [[hypothalamic nuclei]]:
    *   **Supraoptic nucleus (SON):** Primarily responsible for synthesizing [[antidiuretic hormone]] (ADH, also called vasopressin).
    *   **Paraventricular nucleus (PVN):** Primarily responsible for synthesizing [[oxytocin]].
*   **Course:** The axons from these cell bodies converge and travel downward through the infundibular stalk (pituitary stalk).
*   **Termination:** The axons bypass the anterior pituitary entirely and terminate directly on a rich network of fenestrated capillaries in the pars nervosa of the posterior pituitary.

> **Mnemonic:** To remember which nucleus synthesizes which hormone, use **SAD POX**:
> **S**upraoptic = **AD**H
> **P**araventricular = **OX**ytocin

### Synthesis, Transport, and Storage of Hormones

The hormones of the posterior pituitary are not synthesized in the pituitary itself; rather, they are produced in the hypothalamus and transported down the tract. 

*   **Synthesis:** ADH and oxytocin are synthesized as larger preprohormones in the rough endoplasmic reticulum of the magnocellular neurons.
*   **Packaging:** As they pass through the Golgi apparatus, they are packaged into secretory granules along with specific carrier proteins called [[neurophysins]].
    *   **Neurophysin I:** Co-secreted with oxytocin.
    *   **Neurophysin II:** Co-secreted with ADH.
*   **Axonal Transport:** The secretory granules undergo fast, ATP-dependent [[axonal transport]] down the hypothalamo-hypophyseal tract via [[microtubules]] to the axon terminals. During transit, the preprohormones are proteolytically cleaved into the active hormones and their respective neurophysins.
*   **Storage:** The fully processed peptides are stored in bulbous expansions at the axon terminals called [[Herring bodies]], which lie closely apposed to the capillary walls.
*   **Supporting Cells:** The axon terminals are supported by specialized glial-like cells called pituicytes, which do not secrete hormones but provide physical and metabolic support to the tract.

### Mechanism of Secretion (Neurohumoral Reflex)

The release of hormones from the hypothalamo-hypophyseal tract is an example of a neurohumoral reflex, where a neural stimulus directly triggers the release of a hormone into the bloodstream.

1.  **Stimulus Reception:** Sensory signals (e.g., suckling of the breast for oxytocin, or increased blood osmolarity detected by [[osmoreceptors]] for ADH) stimulate the magnocellular neurons in the hypothalamus.
2.  **Action Potential Generation:** Nerve impulses (action potentials) are generated and propagated down the axons of the hypothalamo-hypophyseal tract.
3.  **Calcium Influx:** The arrival of the action potential at the axon terminals depolarizes the membrane, opening voltage-gated calcium channels.
4.  **Exocytosis:** The resulting calcium influx causes the secretory granules to fuse with the presynaptic membrane, emptying ADH or oxytocin along with their respective neurophysins into the interstitial space.
5.  **Systemic Circulation:** The hormones readily diffuse into the adjacent fenestrated capillaries and are carried away in the systemic circulation to reach their distant target organs (e.g., kidneys, uterus, mammary glands).

### Clinical Significance

Disruption or pathology affecting the hypothalamo-hypophyseal tract has profound clinical consequences, primarily related to the loss of ADH or oxytocin regulation:

| Condition | Pathophysiology | Clinical Presentation |
| :--- | :--- | :--- |
| **Central Diabetes Insipidus** | Trauma, surgery, or tumors (e.g., [[Pituitary Gland#Craniopharyngioma\|craniopharyngioma]]) severing the infundibular stalk or damaging the supraoptic nucleus. Results in a failure to synthesize or release ADH. | Polyuria (excessive urination of dilute urine), polydipsia (excessive thirst), and potential [[hypernatremia]]. |
| **Syndrome of Inappropriate Antidiuretic Hormone (SIADH)** | Abnormal, continuous stimulation of the tract or ectopic production (e.g., [[paraneoplastic syndrome]]), leading to excess ADH release despite low plasma osmolarity. | [[Hyponatremia]], concentrated urine, fluid retention, and neurological symptoms due to cerebral edema. |
| **Pituitary Stalk Transection Syndrome** | Physical severing of the tract (often from head trauma). | Transient or permanent Central Diabetes Insipidus. Interestingly, if the cell bodies in the hypothalamus remain intact, they can eventually regenerate new endings and resume hormone secretion into the systemic circulation. |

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
