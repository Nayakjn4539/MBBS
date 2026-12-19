---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 58
---

# Merocrine Glands

### Merocrine Glands: Overview and Mechanism

Merocrine glands are a major functional classification of [[exocrine glands]] based on their specific mode of secretion. They are the most common type of exocrine gland in the human body. 

*   **Mechanism of Secretion:** 
    1.  The secretory product (often protein-rich or mucinous) is synthesized by the [[ribosomes]] on the rough endoplasmic reticulum.
    2.  The product is transported to the [[Golgi apparatus]] for post-translational modification and packaging.
    3.  The modified product is sealed into membrane-bound vesicles known as secretory vesicles or secretory granules.
    4.  These vesicles migrate to the apical cell membrane.
    5.  The vesicle membrane fuses with the [[plasma membrane]], and the contents are released into the glandular lumen via **[[exocytosis]]**.
*   **Cellular Integrity:** The distinguishing feature of merocrine secretion is that the host cell remains completely intact. No part of the cellular cytoplasm or [[cell membrane]] is lost during the secretory process.

> [!warning] Diagram Alert
> mechanism of merocrine secretion showing exocytosis of secretory vesicles at the apical cell membrane

### Histological Features

When viewed under a light microscope or [[electron microscope]], cells utilizing merocrine secretion exhibit distinct morphological traits reflecting their high synthetic and secretory activity:
*   **Basal Basophilia:** The basal portion of the cell stains darkly with basic dyes (like hematoxylin) due to the high concentration of rough endoplasmic reticulum required for protein synthesis.
*   **Apical Eosinophilia or Vacuolation:** The apical portion contains numerous secretory vesicles. Depending on the product, these may stain pink with eosin (e.g., zymogen granules in serous cells) or appear empty/foamy if the product is washed out during tissue processing (e.g., mucinogen granules in mucous cells).
*   **Intact Apical Surface:** Unlike [[apocrine glands]], the apical border of the cell appears smooth and uninterrupted after the release of the product.

### Examples of Merocrine Glands

*   **Eccrine Sweat Glands:** Often referred to directly as merocrine sweat glands, these are simple coiled tubular glands distributed across almost the entire body surface, playing a crucial role in [[thermoregulation]].
*   **Pancreatic Acinar Cells:** The exocrine portion of the [[pancreas]] utilizes merocrine secretion to release digestive enzymes into the pancreatic duct system.
*   **[[Salivary Glands]]:** The [[parotid gland]], [[submandibular gland]], and [[sublingual gland]] all release their serous and mucous contents via exocytosis.
*   **[[Goblet Cells]]:** These unicellular glands located in the respiratory tract and gastrointestinal tract primarily secrete mucus using the merocrine mode. 
*   *Recent Histological Update:* Advanced transmission electron microscopy has revealed that the so-called **apocrine sweat glands** (found in the axilla and pubic regions) actually secrete their products via merocrine secretion (exocytosis), despite their historical misclassification.

### Comparison of Secretory Modes

To fully understand merocrine glands, it is essential to contrast them with other secretory modes found in exocrine glands.

| Feature | Merocrine Glands | Apocrine Glands | [[Holocrine Glands]] |
| :--- | :--- | :--- | :--- |
| **Mode of Secretion** | Exocytosis of secretory vesicles. | Pinching off of the apical portion of the cell. | Disintegration of the entire cell. |
| **Cellular Integrity** | Cell remains completely intact. | Apical cytoplasm is lost; cell survives and regenerates the lost part. | Cell dies and is sloughed off with the secretion (programmed cell death). |
| **Secretory Product** | Watery, protein-rich, or mucinous. | Protein and lipid-rich. | Lipid-rich cellular debris (sebum). |
| **Classic Examples** | Eccrine sweat glands, [[pancreatic acini]], salivary glands. | Lactating mammary gland, ceruminous glands. | [[Sebaceous glands]], Meibomian glands (tarsal glands). |

### Mnemonic for Secretory Modes

To remember the mechanism of the three major modes of secretion, use the **"M-A-H"** rule:
*   **M**erocrine = **M**erely secretes (secretes via exocytosis, cell stays intact).
*   **A**pocrine = **A**pex is lost (apical portion pinches off).
*   **H**olocrine = **H**ole cell is lost (entire cell disintegrates). 

To remember the major Merocrine examples, remember **P.S.S.**:
*   **P**ancreas
*   **S**alivary glands
*   **S**weat glands (eccrine)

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
