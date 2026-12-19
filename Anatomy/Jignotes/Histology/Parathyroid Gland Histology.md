---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 151
---

# Parathyroid Gland Histology

### General Architecture and Stroma
The [[Parathyroid Gland]] is a small, oval or lentiform endocrine gland (weighing ~50 mg, about the size of a split pea) situated along the posterior border of the [[Thyroid Gland]]. 

*   **Capsule and Septa:** Each gland is enclosed by a thin connective tissue capsule. Delicate intraglandular septa extend from this capsule into the gland, dividing the parenchyma into poorly defined lobules.
*   **Stroma:** The structural framework is formed by a network of reticular fibers. 
*   **Adipose Tissue:** A defining histological feature in adults is the presence of adipocytes within the stroma. Fat begins to accumulate just after puberty and eventually constitutes about one-third of the adult tissue mass, increasing further with age.
*   **Vascularity:** The glandular parenchyma is highly vascularized, containing a dense plexus of fenestrated sinusoidal capillaries that separate the cords of functional cells.

### Parenchymal Cells
The epithelial cells of the Parathyroid Gland are arranged in wide, irregular, interconnecting columns or cords. There are two distinct cell types:

#### 1. [[Chief Cells]] (Principal Cells)
*   **Abundance:** They are the most numerous cells in the gland.
*   **Size and Shape:** Small, polygonal cells measuring 7–10 µm.
*   **Nucleus:** Possess a centrally located, vesicular, spherical nucleus.
*   **Cytoplasm:** Generally stains pale or dark depending on activity. Based on the accumulation of [[glycogen]] and lipofuscin, they are subdivided into *light*, *dark*, and *clear cells*.
*   **Ultrastructure:** Active cells show abundant rough endoplasmic reticulum (rER), a prominent [[Golgi apparatus]], and numerous secretory vesicles.
*   **Function:** Synthesize and secrete [[Parathyroid Hormone]] (PTH), which acts to increase blood calcium levels and regulate phosphorus metabolism.

#### 2. [[Oxyphil Cells]] (Eosinophil Cells)
*   **Abundance:** Much fewer in number compared to chief cells. They occur singly or in small clusters.
*   **Size and Shape:** Significantly larger than chief cells.
*   **Appearance Timeline:** They are absent in early childhood and characteristically appear just before puberty.
*   **Cytoplasm:** Highly acidophilic (eosinophilic), staining deep pink on H&E.
*   **Ultrastructure:** The intense eosinophilia is driven by a massive accumulation of [[mitochondria]] in the cytoplasm. They lack secretory vesicles and have very little rER.
*   **Function:** They do not secrete Parathyroid Hormone. However, they may produce autocrine or paracrine factors such as PTH-related protein and calcitriol.

### Comparison of Parathyroid Cells

| Feature | Chief Cells | Oxyphil Cells |
| :--- | :--- | :--- |
| **Size** | Small (7–10 µm) | Large |
| **Quantity** | Most abundant | Few, scattered |
| **Cytoplasm Staining** | Basophilic to pale (light/dark/clear) | Deeply eosinophilic (acidophilic) |
| **Prominent Organelles** | Rough endoplasmic reticulum, Golgi apparatus, Secretory vesicles | Abundant mitochondria |
| **Age of Appearance** | Present from birth | Appear just before puberty |
| **Function** | Secrete Parathyroid Hormone | No PTH secretion; possible paracrine role |

### Embryological Origin
There are typically four parathyroid glands (two superior and two inferior). 
*   **Superior Parathyroid (Parathyroid IV):** Develops from the endoderm of the 4th pharyngeal pouch.
*   **Inferior Parathyroid (Parathyroid III):** Develops from the endoderm of the 3rd pharyngeal pouch.

### Clinical Correlation
*   **[[Hyperparathyroidism]]:** A condition caused by adenomas or hyperplasia leading to excessive secretion of Parathyroid Hormone. It results in increased bone resorption, leading to [[hypercalcemia]] (high blood calcium), weakened bones liable to fracture, and the formation of renal stones.
*   **[[Hypoparathyroidism]]:** Decreased PTH secretion, often due to accidental removal or damage during a thyroidectomy. This causes [[hypocalcemia]] (low blood calcium), leading to neuromuscular irritability, tetany (muscle spasms/convulsions), paresthesia, and classic signs like Chvostek's sign and Trousseau sign.

> [!warning] Diagram Alert
> histological section of parathyroid gland showing cords of small chief cells, scattered large eosinophilic oxyphil cells, fenestrated sinusoidal capillaries, and interspersed adipocytes

**Mnemonics:**
*   **Development:** *"Inferior is Superior in number, and Superior is Inferior in number"* 
    *   **Inferior** Parathyroid = **3rd** Pouch
    *   **Superior** Parathyroid = **4th** Pouch
*   **Histology:** *"**C**hiefs are **C**rucial (make PTH), **O**xyphils are **O**xygen-loving (packed with mitochondria, large, and pink)."*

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
