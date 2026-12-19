---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 450
---

# Pulmonary Ligament

The pulmonary ligament is a thin, almost vertically aligned, double-layered fold of [[pleura]] located in the thoracic cavity. It represents a downward extension of the pleural sleeve surrounding the root of the lung. 

#### Formation and Extent
*   **Continuity:** It is formed where the visceral pleura covering the lung becomes continuous with the mediastinal part of the parietal pleura.
*   **Superior limit:** It is continuous superiorly with the pleura encircling the lung hilum and the root of the lung.
*   **Inferior limit:** The two layers of pleura join inferiorly to end in a free sickle-shaped contour.
*   **Connections:** It extends inferiorly from the lung hilum, connecting the mediastinal surface of the inferior lobe of the lung to the lateral aspect of the [[mediastinum]] (in the region of the [[oesophagus]]) and the respiratory diaphragm.

> [!warning] Diagram Alert
> sagittal view of the medial surface of the lung showing the hilum and the downward extension of the pulmonary ligament

#### Contents
Unlike the main root of the lung, the pulmonary ligament does not contain major neurovascular structures. It predominantly encloses:
*   A thin layer of loose areolar tissue.
*   A few lymphatic vessels.

#### Clinical and Physiological Functions
The pulmonary ligament serves vital mechanical and physiological roles during the dynamic phases of respiration and cardiovascular exertion.
*   **Expansion of Pulmonary Veins:** It provides a crucial dead space into which the [[pulmonary veins]] can comfortably expand during states of increased [[venous return]], such as during intense physical exercise.
*   **Descent of Lung Roots:** It acts as a slack fold that permits the lung roots to descend freely alongside the contraction and descent of the respiratory diaphragm during deep inspiration.

**Mnemonic:**
To remember the dynamic functions of the pulmonary ligament, remember **VEDA**:
*   **V**eins **E**xpand
*   **D**iaphragm **A**llows (roots to descend)

#### Quick Reference Summary

| Feature | Description |
| :--- | :--- |
| **Structure** | Double-layered fold of pleura |
| **Location** | Extends inferiorly from the lung hilum to the respiratory diaphragm |
| **Contents** | loose areolar tissue, sparse lymphatics |
| **Primary Role** | Accommodates expansion of pulmonary veins and descent of lung roots |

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
