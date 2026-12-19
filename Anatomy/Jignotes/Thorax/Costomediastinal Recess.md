---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 452
---

# Costomediastinal Recess

### Definition
The costomediastinal recess is a slit-like potential space within the pleural cavity. It is formed at the anterior junction where the costal pleura abruptly reflects to become the mediastinal pleura. 

### Anatomical Location and Boundaries
*   **Location:** It is situated anteriorly within the thoracic cavity, lying directly directly behind the [[sternum]] and the costal cartilages.
*   **Boundaries:**
    *   **Anteriorly:** Costal pleura (which lines the inner aspect of the anterior [[thoracic wall]]).
    *   **Posteriorly/Medially:** Mediastinal pleura (which covers the structures of the [[mediastinum]], primarily the [[pericardium]]).

> [!warning] Diagram Alert
> Transverse cross-section of the anterior thorax showing the reflection of the parietal pleura and the potential space of the costomediastinal recess near the sternum

### Salient Features
*   **Asymmetry and Left-sided Prominence:** The recess is present on both sides but is much larger and more obvious on the left side. 
*   **Relation to the Heart:** The left-sided prominence exists to accommodate the [[heart]]. It corresponds directly to the area of the [[cardiac notch]] of the [[left lung]]. 
*   **Topographical Extent (Left Side):** It is most distinct to the left of the sternum, extending vertically between the 4th and 6th costal cartilages.
*   **Physiological Role:** It serves as a vital reserve space. During quiet breathing, this recess remains unoccupied. However, during deep [[inspiration]], the sharp anterior borders of the lungs expand and glide into this space to allow for maximum lung inflation. 

### Clinical Anatomy
*   **[[Pleural Effusion]]:** While fluid primarily gravitates to the more dependent [[costodiaphragmatic recess]], a massive accumulation of inflammatory exudate or transudate can also obliterate the costomediastinal recess. 
*   **[[Pneumothorax]]:** When air enters the pleural cavity, it tends to rise. If a patient is in a supine position, air will preferentially accumulate anteriorly in the costomediastinal recess.
*   **Surgical and Procedural Importance:** Precise knowledge of the costomediastinal reflection is crucial when performing parasternal surgeries, pericardiocentesis, or inserting a chest tube. Inserting instruments too close to the sternal border without recognizing this recess can lead to inadvertent puncture of the [[pleura]] or underlying pericardium.

### Comparison of Pleural Recesses

| Feature | Costomediastinal Recess | Costodiaphragmatic Recess |
| :--- | :--- | :--- |
| **Location** | Anteriorly, behind the sternum and costal cartilages | Inferiorly, along the lower limit of the thoracic cavity |
| **Pleural Layers Involved** | Between the costal pleura and mediastinal pleura | Between the costal pleura and diaphragmatic pleura |
| **Prominence** | Much larger on the left side | Equal on both sides (deepest parts of the pleural cavity) |
| **Associated Lung Structure** | Anterior borders of the lungs (specifically the cardiac notch on the left) | Inferior borders of the lungs |
| **Primary Clinical Relevance** | Evaluated for anterior pneumothorax and parasternal surgical approaches | First site of fluid accumulation in pleural effusion due to gravity |

### Mnemonic
To remember why the recess is larger on the left, remember: **C**ostal and **M**ediastinal meet where the **C**ardiac **M**argin retreats!
*(The Costo-Mediastinal recess is largest where the lung margin retreats to form the cardiac notch).*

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
