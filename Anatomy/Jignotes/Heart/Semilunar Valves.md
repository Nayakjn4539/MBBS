---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 522
---

# Semilunar Valves

### Semilunar Valves of the Heart

**Overview and Function**
*   The semilunar valves are located at the bases of the two large arteries leaving the heart: the aorta and the pulmonary trunk.
*   **Function:** They prevent the backflow of blood from the arteries into the ventricles during ventricular diastole (relaxation). 
*   **Heart Sound:** The closure of the semilunar valves produces the Second heart sound.

**General Structure of Semilunar Valves**
*   **Cusps:** Each semilunar valve consists of three pocket-like, half-moon-shaped cusps (leaflets) attached to the fibrous rings of the cardiac skeleton.
*   **Absence of specific structures:** Unlike the atrioventricular (AV) valves, the semilunar valves do *not* possess chordae tendineae or papillary muscles.
*   **Free margins:** The free edge of each cusp has two key anatomical features:
    *   *Lunule:* The thin, crescent-shaped lateral margin of the cusp.
    *   *Nodule:* A central thickened fibrous nodule at the apex of the free edge that ensures complete closure and prevents leakage.

> [!warning] Diagram Alert
> superior view of the aortic and pulmonary valves showing the arrangement of their three semilunar cusps, nodules, and lunules

**Aortic Valve**
*   **Location:** Situated at the junction of the left ventricular outflow tract (vestibule) and the ascending aorta.
*   **Cusps:** It consists of three cusps named according to their relation to the coronary circulation:
    *   *Right coronary leaflet*
    *   *Left coronary leaflet*
    *   *Non-adjacent leaflet* 
*   **Aortic Sinuses (of Valsalva):** Above each cusp, the aortic wall balloons outwards to form the aortic sinuses. The right and left Coronary Arteries originate directly from the right and left aortic sinuses, respectively. The non-adjacent sinus does not give rise to any artery.

**Pulmonary Valve**
*   **Location:** Situated at the junction of the right ventricular outflow tract (infundibulum or conus arteriosus) and the pulmonary trunk.
*   **Cusps:** It consists of three cusps:
    *   *Non-adjacent leaflet*
    *   *Right-adjacent leaflet*
    *   *Left-adjacent leaflet*

**Comparison of Heart Valves**

| Feature | Atrioventricular (AV) Valves | Semilunar Valves |
| :--- | :--- | :--- |
| **Examples** | Mitral (Bicuspid), Tricuspid | Aortic Valve, Pulmonary Valve |
| **Chordae Tendineae** | Present | Absent |
| **Papillary Muscles** | Present | Absent |
| **Heart Sound Produced** | First heart sound (S1) | Second heart sound (S2) |

**Clinical Anatomy**
*   **Stenosis:** Narrowing of the valve orifice (e.g., aortic stenosis) due to fusion or stiffening of the cusps, which restricts forward blood flow.
*   **Incompetence (Regurgitation):** Dilatation of the valve orifice or stiffening of the cusps that causes imperfect closure, leading to the backflow of blood into the ventricles (e.g., aortic regurgitation).

**Mnemonic**
To easily remember the four valves of the heart, use the following:
*   **"Try Pulling My Aorta"**
    *   **Tr**y = **Tr**icuspid Valve
    *   **Pull**ing = **Pul**monary Valve
    *   **M**y = **M**itral Valve
    *   **Aorta** = **Aort**ic Valve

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
