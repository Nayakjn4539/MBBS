---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 504
---

# Cardiac Impression

### Location and General Features
The cardiac impression is a prominent anatomical concavity located on the mediastinal surface (medial aspect) of both lungs. It is formed to accommodate the heart and its enclosing pericardium within the thoracic cavity. Because the heart is situated asymmetrically—projecting more towards the left side of the thoracic cavity—the cardiac impression exhibits distinct differences in depth and related structures between the right and left lungs.

### Differences Between Right and Left Lungs

#### Right Lung
The cardiac impression on the right lung is relatively shallow. It is situated anterior and anteroinferior to the hilum of the lung.
The specific cardiac structures forming the impression on the right lung include:
1.  **Anterolateral surface of the [[right atrium]]** (primary relation).
2.  **Anterior surface of the right auricle**.
3.  **A small portion of the right ventricle** (anterior surface).
4.  *Adjacent vessels:* The impression is continuous superiorly with the wide groove for the superior vena cava and right brachiocephalic vein, and posteroinferiorly with the short groove for the inferior vena cava.

#### Left Lung
The cardiac impression on the left lung is substantially deep, excavating a large portion of the lung's mediastinal surface. It is positioned anterior and inferior to the pulmonary hilum.
The specific cardiac structures forming the impression on the left lung include:
1.  **Anterolateral surface of the [[left ventricle]]** (primary relation).
2.  **Left auricle**.
3.  **Conus arteriosus (infundibulum)** and the adjoining part of the right ventricle, which relate to the lung as the pulmonary trunk ascends anterior to the hilum.
4.  *Adjacent vessels:* The impression continues superiorly into the groove for the arch of the aorta and the descending thoracic aorta.

### Summary of Cardiac Impressions

| Feature | Right Lung | Left Lung |
| :--- | :--- | :--- |
| **Depth** | Shallow | Deep |
| **Primary Cardiac Chamber** | Right atrium | Left ventricle |
| **Auricular Relation** | Right auricle | Left auricle |
| **Ventricular Relation** | Small part of right ventricle | Major part of left ventricle, conus arteriosus |
| **Associated Border Feature** | Straight anterior border | Interrupts anterior border to form the cardiac notch |

> [!warning] Diagram Alert
> Mediastinal surfaces of the right and left lungs highlighting the cardiac impressions and their specific structural relations

### Clinical Anatomy
*   **The [[cardiac notch]] and Superficial Cardiac Dullness:** Because the cardiac impression is so deep on the left lung, it significantly interrupts the anterior border, forming a wide indentation known as the cardiac notch (located below the level of the fourth costal cartilage). 
*   **Bare Area of the Pericardium:** In the region of the cardiac notch, the heart and pericardium are *not* covered by lung tissue, leaving only a double layer of pleura over the pericardium. Clinically, this area sounds dull upon percussion and is referred to as the *area of superficial cardiac dullness*.
*   **Pericardiocentesis:** The exposure of the pericardium at the cardiac notch provides a safe anatomical window for procedures like pericardiocentesis (draining fluid from the pericardial cavity) without the risk of puncturing the lung or pleura.

**Mnemonic to Remember Primary Relations:**
*   **R**ight lung rests on the **R**ight atrium.
*   **L**eft lung leans on the **L**eft ventricle (and is **L**arger/deeper).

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
