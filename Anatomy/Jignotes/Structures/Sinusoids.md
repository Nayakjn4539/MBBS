---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 39
---

# Sinusoids

### Overview of Sinusoids

Sinusoids (also referred to as discontinuous capillaries) are specialized, enlarged, and irregular vascular spaces that replace standard capillaries in specific organs to allow for maximum exchange of substances between the [[blood]] and the surrounding parenchyma. 

### Histological Features

The structural architecture of sinusoids is uniquely adapted for high permeability and sluggish blood flow, facilitating the efficient transfer of large macromolecules and even whole cells. 

*   **Lumen Size and Shape:** They possess a remarkably wider lumen than typical capillaries, measuring up to 30 µm in diameter, and exhibit an irregular, tortuous shape.
*   **Endothelial Lining:** The wall is extremely thin and lined by discontinuous, fenestrated endothelial cells containing large pores or slits.
*   **Basal Lamina:** The underlying basal lamina is heavily discontinuous, incomplete, or entirely absent (as seen in the [[liver]]), preventing any barrier to large molecule transit.
*   **Connective Tissue Support:** Sinusoids lack any adventitial support.
*   **Associated Cells:** Phagocytic cells, specifically [[macrophages]], are frequently integrated into or distributed along the endothelial lining to perform active phagocytosis of debris and pathogens directly from the passing blood. 

> [!warning] Diagram Alert
> transverse and longitudinal cross-section of a sinusoid showing discontinuous endothelial cells, absent basal lamina, and associated macrophages

### Anatomical Locations

Sinusoids are predominantly located in organs involved in active filtration, hematopoiesis, and massive endocrine secretion. 

**Mnemonic to remember Sinusoid Locations:**
***"Lover's Spleen Bones Are Pumping Crazy"***
*   **L**over's = Liver
*   **S**pleen = [[Spleen]]
*   **B**ones = [[Bone marrow]]
*   **A**re = [[Adrenal cortex]] (and other endocrine glands like the [[parathyroid gland]])
*   **P**umping = [[Pituitary gland]] ([[adenohypophysis]])
*   **C**razy = Carotid bodies
*   *(Also heavily present in [[lymph nodes]])*.

### Organ-Specific Sinusoidal Features

#### 1. Liver Sinusoids
*   **Location & Flow:** Positioned directly between radiating plates of hepatocytes. They receive a mixture of arterial and venous blood, which flows sluggishly through the sinusoidal spaces before draining into the central vein.
*   **Barrier Characteristics:** The basal lamina is entirely absent. The endothelial wall is separated from the hepatocytes by a subendothelial gap known as the Space of Disse (perisinusoidal space). 
*   **Specialized Cells:** 
    *   **[[Kupffer cells]]**: Highly active macrophages resting on the luminal surface of the endothelium.
    *   **Ito cells** (hepatic stellate cells): Located within the Space of Disse, responsible for vitamin A and lipid storage, and involved in liver fibrogenesis during pathology.

#### 2. Splenic Sinusoids
*   **Location:** Found scattered throughout the red pulp of the spleen, running alongside the splenic cords (Cords of Billroth). 
*   **Endothelial Morphology:** The endothelial cells here possess a unique, elongated, "barrel-stave" shape.
*   **Filtration:** Large distinct gaps exist between these adjacent cells, forcing red blood cells to squeeze through them to re-enter circulation, effectively filtering out old or damaged erythrocytes. 

### Comparison: Standard Capillaries vs. Sinusoids

| Feature | Continuous Capillaries | Sinusoids (Discontinuous Capillaries) |
| :--- | :--- | :--- |
| **Lumen Diameter** | Narrow (typically 5-10 µm) | Wide and irregular (up to 30 µm) |
| **Endothelium** | Continuous | Discontinuous, large pores/slits |
| **Basal Lamina** | Continuous and intact | Discontinuous or completely absent |
| **Blood Flow** | Rapid | Sluggish |
| **Permeability** | Low (only small molecules pass) | Exceptionally high (allows cells and large proteins to pass) |
| **Phagocytic Cells** | Absent | Frequently present (e.g., Kupffer cells) |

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
