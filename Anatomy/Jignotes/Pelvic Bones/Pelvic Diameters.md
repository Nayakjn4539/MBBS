---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 682
---

# Pelvic Diameters

### Internal Pelvic Diameters

The internal dimensions of the female pelvis are crucial for understanding the birth canal's capacity and mechanics during labor. The pelvis is divided into three distinct planes: the Pelvic inlet, the Pelvic cavity, and the Pelvic outlet. Each plane has an anteroposterior, transverse, and oblique diameter.

> [!warning] Diagram Alert
> Sagittal section of the female pelvis showing the planes and axes of the pelvic inlet, cavity, and outlet

#### 1. Pelvic Inlet (Superior Aperture)
*   **Anteroposterior diameter (True conjugate):** Measured from the midpoint of the sacral promontory to the upper border of the [[pubic symphysis]]. 
    *   *Average:* **11 cm**
*   **Transverse diameter:** The maximum distance across the inlet. 
    *   *Average:* **13 cm**
*   **Oblique diameter:** Measured from one iliopubic (iliopectineal) eminence to the opposite sacroiliac joint. 
    *   *Average:* **12 cm**

#### 2. Pelvic Cavity
*   **Anteroposterior diameter:** Measured from the midpoint of the third sacral vertebra (S3) to the posterior surface of the pubic symphysis.
    *   *Average:* **12 cm**
*   **Transverse diameter:** The widest point across the pelvic cavity.
    *   *Average:* **12 cm**
*   **Oblique diameter:** Measured from the lowest point of one sacroiliac joint to the midpoint of the opposite obturator membrane.
    *   *Average:* **12 cm**

#### 3. Pelvic Outlet (Inferior Aperture)
*   **Anteroposterior diameter:** Measured from the tip of the coccyx to the inferior margin of the pubic symphysis.
    *   *Average:* **13 cm** (maximum)
*   **Transverse diameter (Bituberous diameter):** Measured between the inner aspects of the two ischial tuberosities.
    *   *Average:* **11 cm**
*   **Oblique diameter:** Measured from the midpoint of the sacrotuberous ligament on one side to the junction of the ischiopubic rami on the other side.
    *   *Average:* **12 cm**

| **Pelvic Plane** | **Anteroposterior** | **Transverse** | **Oblique** |
| :--- | :--- | :--- | :--- |
| **Inlet** | 11 cm | 13 cm | 12 cm |
| **Cavity** | 12 cm | 12 cm | 12 cm |
| **Outlet** | 13 cm | 11 cm | 12 cm |

> **Mnemonic / Memory Trick for Internal Pelvic Diameters:**
> Remember the **11-12-13 Rule**! 
> *   **A**nteroposterior diameters **A**scend as you go down the pelvis: 11 -> 12 -> 13
> *   **T**ransverse diameters **T**aper as you go down the pelvis: 13 -> 12 -> 11
> *   **O**blique diameters are **O**nly 12 everywhere!

### External Pelvic Diameters

External measurements are primarily used to assess the overall size and shape of the bony pelvis from the outside. 

*   **Interspinous diameter:** The distance between the two anterior superior iliac spines.
    *   *Measurement:* **22–25 cm**
*   **Intercristal diameter:** The widest distance between the outer borders of the two iliac crests.
    *   *Measurement:* **25–28 cm**
*   **External conjugate (Baudelocque’s diameter):** The distance between the tip of the spinous process of the fifth sacral vertebra (S5) and the upper border of the pubic symphysis.
    *   *Measurement:* **Not less than 19 cm**
*   **Intertuberous diameter:** The distance between the lowermost and innermost points on the two ischial tuberosities. 
    *   *Measurement:* **10 cm** (can vary up to 11 cm as the transverse diameter of the pelvic outlet).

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
