---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 862
---

# Herring Bodies

### Definition and Location
Herring bodies are dilated, bulbous expansions of the axonal termini located in the posterior pituitary gland (also known as the [[neurohypophysis]] or pars nervosa). They act as specialized storage sites for secretory granules packed with neurohormones before their release into the systemic circulation.

### Origin and Transport
*   **Source of Axons:** The axons that form Herring bodies originate from the large magnocellular neurons located in the supraoptic nucleus (SON) and the paraventricular nucleus (PVN) of the Adrenal Gland.
*   **Hormone Synthesis:** Precursor molecules, specifically preprovasophysin and preprooxyphysin, are initially synthesized in the [[ribosomes]] of these hypothalamic neurons.
*   **Packaging:** After the leader sequences are removed in the [[endoplasmic reticulum]], the resulting [[prohormones]] are packaged into secretory granules by the [[Golgi apparatus]].
*   **Axonal Transport:** The secretory granules are moved down the axons via a fast, ATP-dependent axoplasmic flow (axonal transport) traveling through the infundibular stalk (pituitary stalk) to reach the posterior pituitary.
*   **Hormone Processing:** During this transit down the hypothalamohypophysial tract, proteolytic cleavage of the precursor molecules occurs. By the time the granules pool in the axonal termini to form the visual structures known as Herring bodies, they contain fully processed, bioactive peptides.

### Contents of Herring Bodies
The secretory granules stored within Herring bodies contain a specific mixture of active Functional Organization Of The Human Body And Control Of Internal Environment, carrier proteins, and byproducts:

| Primary Hormone | Precursor Molecule | Carrier Protein (Neurophysin) | Additional Contents |
| :--- | :--- | :--- | :--- |
| **[[Oxytocin]]** | Preprooxyphysin | Neurophysin I | None |
| **[[Antidiuretic hormone]]** (ADH/[[Antidiuretic Hormone\|vasopressin]]) | Preprovasophysin | Neurophysin II | Glycopeptide |

*Note: The free hormones and their corresponding [[neurophysins]] are stored together and co-secreted into the blood upon stimulation.*

### Histology and Structure
*   Under light microscopy, Herring bodies are easily visible and readily stain in tissue sections of the posterior pituitary.
*   They are found in close physical association with a rich network of fenestrated capillaries, which allows the rapid diffusion of released hormones directly into the bloodstream.
*   The axonal termini and Herring bodies are physically supported by specialized glial cells called pituicytes. 

> [!warning] Diagram Alert
> Histologic section of the posterior pituitary gland showing Herring bodies, pituicytes, and fenestrated capillaries

### Mnemonic
**Herring HOV**
**H**erring bodies store the hormones:
**O**xytocin and
**V**asopressin (ADH)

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
