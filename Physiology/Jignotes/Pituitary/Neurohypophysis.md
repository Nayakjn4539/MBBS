---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 842
---
# Neurohypophysis

### Neurohypophysis (Posterior Pituitary)

The neurohypophysis, commonly known as the posterior lobe of the [[pituitary gland]], is a vital neuroendocrine structure responsible for the storage and release of key hormones synthesized in the Adrenal Gland. It accounts for approximately 20% of the pituitary gland.

#### Embryological Development
*   Develops as a downward growth from the floor of the third ventricle of the brain.
*   Derived entirely from neural tissue, which explains its histological appearance as nonmyelinated nerve fibers.

#### Anatomical Parts
The neurohypophysis consists of three distinct anatomical regions:
1.  **Median eminence**
2.  **Infundibular stem** (part of the pituitary stalk)
3.  **Pars nervosa** (the main bulk of the posterior lobe)

> [!warning] Diagram Alert
> Histological section of the neurohypophysis showing the relationship between magnocellular neurons, pituicytes, Herring bodies, and fenestrated capillaries

#### Histology and Cellular Organization
Unlike the [[adenohypophysis]] (anterior pituitary), the neurohypophysis is not a true glandular organ. It acts as a neurovascular storage and release center. 

*   **[[Magnocellular neurons]]:** The cell bodies of these large neurosecretory neurons are located in the hypothalamus. Their axons project down the infundibular stalk to form the hypothalamohypophyseal tract, which terminates in the pars nervosa.
*   **Pituicytes:** These are modified astrocytes (glial-like support cells) that make up the bulk of the posterior pituitary tissue. They do not secrete hormones themselves but act as a supporting structure for the terminal nerve fibers.
*   **[[Herring bodies]]:** The bulbous, expanded axonal termini of the magnocellular neurons where secretory granules filled with hormones are stored prior to release.
*   **Fenestrated capillaries:** The posterior pituitary is extensively vascularized by a rich capillary bed with fenestrated endothelium, allowing rapid diffusion of released neurohormones directly into the systemic circulation.

#### Hormones of the Neurohypophysis
The neurohypophysis stores and releases two 9-amino-acid peptide hormones. These hormones are synthesized in the hypothalamus and are often referred to as neurohormones.

| Feature | [[Antidiuretic Hormone]] (ADH / [[Antidiuretic Hormone\|Vasopressin]]) | [[Oxytocin]] |
| :--- | :--- | :--- |
| **Primary Synthesis Site** | Supraoptic Nucleus (SON) (approx. 5/6th) and Paraventricular Nucleus (PVN) (1/6th) | Paraventricular Nucleus (PVN) (approx. 5/6th) |
| **Precursor Molecule** | Prepropressophysin | Prepro-oxyphysin |
| **Carrier Protein** | Neurophysin II | Neurophysin I |
| **Additional Peptide** | Contains a glycopeptide | Lacks a glycopeptide |

> *Mnemonic to remember the synthesis sites:* **SAD POX** 
> **S**upraoptic = **AD**H
> **P**araventricular = **OX**ytocin

#### Synthesis, Transport, and Secretion 
1.  **Synthesis:** The hormones are synthesized as larger precursor molecules (preprohormones) at the [[ribosomes]] in the cell bodies of the hypothalamus. 
2.  **Processing:** The N-terminal signal peptide is cleaved as the polypeptide enters the [[endoplasmic reticulum]]. The resulting prohormones are packaged into secretory granules in the [[Golgi apparatus]].
3.  **Transport:** The secretory granules travel down the hypothalamohypophyseal tract via fast ATP-dependent axonal transport (axoplasmic flow) at a rate of millimeters per hour. During transit, proteolytic cleavage yields equimolar amounts of the active hormone and its corresponding neurophysin.
4.  **Storage & Secretion:** The processed hormones are stored in the Herring bodies. When action potentials reach the nerve terminals, calcium influx triggers [[exocytosis]], releasing both the hormone and its neurophysin into the capillary circulation via a neurohumoral reflex.

#### Applied Physiology and Clinical Correlates
*   **Hypophysectomy and Stalk Transection:** Because the hormones are synthesized in the hypothalamus, surgical removal of the pituitary (hypophysectomy) or transection of the pituitary stalk does not permanently halt hormone secretion. Although secretion drops immediately, the severed proximal ends of the hypothalamohypophyseal tract undergo histological modification. Pituicytes form around the severed nerve terminals, new secretory vacuoles accumulate, and hormone secretion eventually resumes. However, lesions higher up in the stalk can cause retrograde degeneration of the magnocellular neurons in the SON and PVN.
*   **[[Diabetes Insipidus]] (Central/Neurohypophyseal):** A condition characterized by the deficient secretion of Antidiuretic Hormone (ADH). It presents with polyuria and polydipsia, often resulting from head injury, meningitis, [[Rabies|encephalitis]], or tumors like [[Pituitary Gland#Craniopharyngioma|craniopharyngioma]] pressing on the hypothalamo-pituitary axis.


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
