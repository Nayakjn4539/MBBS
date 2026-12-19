---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 451
---

# Costodiaphragmatic Recess

The costodiaphragmatic recess is a potential space within the pleural cavity located at the posterolateral and inferior junction where the costal pleura reflects onto the respiratory diaphragm to become the diaphragmatic pleura. 

#### Anatomical Boundaries and Surface Marking
The recess is formed because the inferior border of the parietal pleura extends further downwards than the inferior border of the lungs. 

*   **Depth:** The recess is approximately 4 to 5 cm deep in the normal adult.
*   **Surface Anatomy of the Recess:** The recess lies between the lower border of the lungs and the lower margin of the parietal pleura. The exact vertebral and rib levels differ depending on the anatomical line of reference,:

| Anatomical Line | Inferior Border of Lungs | Inferior Border of Parietal Pleura | 
| :--- | :--- | :--- | 
| **Midclavicular line** | 6th rib | 8th rib | 
| **Midaxillary line** | 8th rib | 10th rib | 
| **Lateral border of erector spinae / Paravertebral line** | 10th rib | 12th rib |

*Mnemonic to remember the borders:* 
**"Lungs leave at 6-8-10, Pleura parks at 8-10-12"** (Midclavicular, Midaxillary, and Paravertebral lines respectively).

> [!warning] Diagram Alert
> coronal section of the lower thorax showing the lung margins parietal pleura and the empty potential space of the costodiaphragmatic recess

#### Physiological Function
*   During quiet respiration, the costodiaphragmatic recess is mostly empty, containing only a minimal amount of serous fluid for lubrication.
*   During forced inspiration, the lungs expand and their inferior borders descend into this recess, allowing for maximal lung capacity and aeration.

#### Clinical Anatomy and Applied Significance

**1. Pleural Effusion and the Costophrenic Angle**
*   Because the costodiaphragmatic recess is the most dependent (lowest) part of the pleural cavity in an upright individual, pathological fluids—such as transudates, exudates ([[pleural effusion]]), blood (haemothorax), or pus (empyema)—accumulate here first. 
*   On a normal posteroanterior (PA) chest radiograph, the junction of the ribs and the diaphragm forms a sharp, distinct costophrenic angle. 
*   Accumulation of fluid results in the blunting or obliteration of this normally sharp costophrenic angle, which is a hallmark radiological sign of a pleural effusion.

**2. Paracentesis Thoracis (Thoracocentesis / Pleural Tap)**
*   Paracentesis thoracis is a clinical procedure performed to aspirate fluid from the pleural cavity for diagnostic or therapeutic purposes.
*   **Site of Insertion:** The needle is typically inserted in the 8th or 9th intercostal space in the midaxillary line.
*   **Safety Precautions:** The needle must be passed through the *lower part* of the intercostal space, just above the superior border of the lower rib. This avoids injury to the principal neurovascular bundle (intercostal vein, intercostal artery, and intercostal nerve), which runs in the costal groove along the inferior border of the upper rib.
*   **Structures Pierced:** To reach the costodiaphragmatic recess, the needle pierces the following layers in order: Skin ➔ [[Superficial fascia]] ➔ Deep fascia ➔ Serratus anterior muscle ➔ External intercostal muscle ➔ Internal intercostal muscle ➔ Innermost intercostal muscle ➔ Endothoracic fascia ➔ Parietal pleura. The visceral pleura is not pierced, protecting the lung parenchyma.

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
