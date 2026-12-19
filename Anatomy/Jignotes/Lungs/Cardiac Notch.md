---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 502
---

# Cardiac Notch

### Definition and Location
The **cardiac notch** is a prominent, wide indentation located on the Anterior border of the left lung. This notch accommodates the asymmetrical bulge of the heart within the thoracic cavity. 

> [!warning] Diagram Alert
> anterior surface of the left lung demonstrating the cardiac notch and the exposed area of the pericardium

### Anatomical Boundaries and Surface Marking
The surface projection of the cardiac notch follows a specific pathway along the left chest wall:
*   The notch begins on the anterior border of the left lung below the level of the **fourth costal cartilage**.
*   From the fourth costal cartilage, it deviates laterally for about **3.5 cm** from the left sternal margin.
*   It then curves downwards and medially to reach the **sixth costal cartilage** at a distance of **4 cm** from the median plane.

### Clinical and Diagnostic Significance
The presence of the cardiac notch leaves a specific portion of the anterior chest wall devoid of lung tissue. This structural arrangement has notable clinical implications:
1.  **Exposed Pericardium:** In the region of the cardiac notch, the heart and its [[Pericardium]] are not covered by lung tissue. 
2.  **Pleural Covering:** The heart in this specific area is covered only by a double layer of pleura rather than interposed lung parenchyma.
3.  **Superficial Cardiac Dullness:** Because the air-filled lung does not overlap the dense, fluid-filled heart in this notch, percussion over this specific area yields a dull sound. Clinically, this region is referred to as the area of **Superficial cardiac dullness**.

### Distinguishing the Right and Left Lungs
The cardiac notch is a key anatomical landmark used to differentiate the [[Left lung]] from the right lung during gross anatomical examination. 

| Feature | Right Lung | Left Lung |
| :--- | :--- | :--- |
| **Anterior Border** | Straight and uninterrupted | Interrupted by the wide cardiac notch |
| **Associated Lobe** | Middle lobe | Superior lobe (contains the lingula just below the notch) |

> **Mnemonic:** 
> To remember which lung features the notch: The **L**eft lung has a **L**ittle **L**ess tissue (the notch) to leave room for the **L**ove organ (the heart).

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
