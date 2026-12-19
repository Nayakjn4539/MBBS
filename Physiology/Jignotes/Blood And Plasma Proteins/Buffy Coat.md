---
status: pending
tags: []
subject: Physiology
topic: Blood And Plasma Proteins
up: 404
---

# Buffy Coat

### Formation and Location
When [[blood]] is collected in an anticoagulated tube and allowed to settle via centrifugation, it visibly separates into three distinct layers. The buffy coat is the very thin middle layer that serves as a boundary separating the upper plasma layer from the lower red cell mass. 

> [!warning] Diagram Alert
> layers of centrifuged blood in a test tube showing plasma at the top, a thin buffy coat in the middle, and red blood cells at the bottom

### Composition
The buffy coat fraction contains the lighter formed elements of the blood. Specifically, it consists of:
1. **Leucocytes** (white blood cells).
2. **[[Platelets]]** (thrombocytes).

These cellular components are less dense than [[Red Cells|erythrocytes]] but more dense than the liquid plasma, which dictates their centralized position following centrifugation.

### Layers of Centrifuged Blood

| Layer | Primary Composition | Relative Position |
| :--- | :--- | :--- |
| **Plasma** | Water, [[plasma proteins]] (albumin, globulin, fibrinogen), and dissolved solutes | Top layer (approx. 55% of total blood volume) |
| **Buffy Coat** | Leucocytes and platelets | Thin middle layer |
| **Red Cell Mass** | Erythrocytes | Bottom layer |

### Clinical Significance
The examination of the buffy coat is a highly valuable diagnostic tool in hematology. 
* **Detection of Pathology:** In various systemic diseases and hematological disorders, abnormal cells accumulate in the buffy coat. 
* **Concentrated Analysis:** Because leucocytes and platelets represent a very small fraction of total [[Blood Volume Measurement|blood volume]], isolating the buffy coat creates a concentrated sample. This makes it significantly easier to detect circulating tumor cells, immature blast cells (in conditions like [[leukemia]]), or blood-borne microorganisms.

### Mnemonic
To easily remember the order of layers in a centrifuged blood sample from top to bottom, use:
**P**lease **B**ring **R**esults
* **P** = **Plasma** (Top)
* **B** = **Buffy Coat** (Middle)
* **R** = **Red Blood Cells** (Bottom)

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
