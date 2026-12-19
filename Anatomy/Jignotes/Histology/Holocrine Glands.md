---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 60
---

# Holocrine Glands

### Mechanism of Secretion

Holocrine glands are a specific category of [[exocrine glands]] defined by their unique and destructive mode of secretion. In this mechanism, the secretory cells synthesize and accumulate the secretory product extensively within their [[cytoplasm]]. 

As the cell matures, it undergoes programmed cell death or [[apoptosis]]. The entire cell ultimately disintegrates, liberating both the accumulated mass of secretion and the dead cell debris into an adjacent duct or hair follicle. 

**Mnemonic:** 
**HOLO**crine glands = The w**HOLE** cell dies to release the secretion!

> [!warning] Diagram Alert
> illustration showing the holocrine mode of secretion from basal cell mitosis to apical cellular disintegration and release into a duct

### Key Examples in the Human Body

The most prominent examples of holocrine glands include:
*   **[[Sebaceous glands]]**: Located throughout the [[skin]], these glands secrete an oily substance called sebum into the hair follicle.
*   **Meibomian glands** (also known as **tarsal glands**): Specialized sebaceous glands located in the eyelids that prevent the evaporation of tears.

### Histological Features (Prototype: Sebaceous Gland)

The sebaceous gland serves as the classic histological model for understanding holocrine secretion. Under the microscope, it exhibits a distinct zonal architecture as cells progress from the base to the lumen:

*   **Duct Structure**: The gland features a broad, short duct lined by [[stratified squamous epithelium]].
*   **Basal Cells**: The outermost layer of the secretory alveolus consists of small, undifferentiated cells resting on the [[basement membrane]]. These cells divide mitotically to continuously replace the cells lost during the secretory process.
*   **Secretory Cells**: As basal cells divide and move inward, they differentiate into inner secretory cells. These are large polygonal cells featuring big, rounded nuclei. They heavily resemble multilocular adipocytes because their cytoplasm becomes heavily packed with lipid droplets.
*   **Appearance on H&E Stain**: Because lipid droplets are washed out and dissolved by solvents during routine tissue processing, the cytoplasm stains very lightly with eosin and takes on a characteristic **foamy appearance**.
*   **Cellular Disintegration**: Approaching the duct, the nuclei of the central cells become pyknotic (shrunken and dark) as the cells undergo apoptosis. The cell membranes rupture, releasing the [[lipids]] and cell remnants as sebum.

### Progression of Cells in a Holocrine Gland

| Cell Stage | Location within Gland | Histological Appearance on H&E stain | Primary Function |
| :--- | :--- | :--- | :--- |
| **Basal cells** | Periphery (resting on basement membrane) | Small, dark, dividing cells. | [[Mitosis]] to replace shed cells. |
| **Secretory cells** | Central portion of the alveolus | Large polygonal cells with pale, foamy cytoplasm and round nuclei. | Synthesis and accumulation of lipid droplets. |
| **Disintegrating cells** | Near the glandular duct | Ruptured cell membranes, pyknotic nuclei, and amorphous debris. | Undergo apoptosis to release sebum. |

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
