---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 518
---

# Left Atrium

### Location and General Features
The left atrium is one of the four chambers of the heart, functioning as the primary receiving chamber for oxygenated blood returning from the lungs. 
*   It forms the major part of the **base of the heart** (the posterior surface).
*   It is situated essentially to the right of and posterior to the left ventricle. 
*   The left appendage or **auricle** projects anteriorly and to the left, overlapping the root of the pulmonary trunk.

### Internal Anatomy
The interior of the left atrium is structurally divided into two distinct parts: a larger smooth portion and a smaller rough portion. 

*   **Smooth Part:** Forms the majority of the internal surface. It receives the openings of the four pulmonary veins (two right and two left) which bring oxygenated blood from the lungs. 
*   **Rough Part (Atrial Chamber Proper):** Restricted almost entirely to the left auricle, which contains the muscular ridges known as musculi pectinati (pectinate muscles).
*   **Interatrial Septum:** The septal wall features the **foramen ovale** remnant, specifically the valve of the foramen ovale, which fuses with the septum secundum after birth.
*   **Outflow Tract:** Blood flows anteroinferiorly from the left atrium into the left ventricle through the left atrioventricular orifice, which is guarded by the bicuspid or **mitral valve**.

> [!warning] Diagram Alert
> internal features of the left atrium showing the pulmonary vein openings and valve of foramen ovale

### Relations of the Left Atrium
Because of its posterior position, the left atrium has critical anatomical relationships with structures in the posterior mediastinum.

*   **Anteriorly:** The left ventricle and the roots of the ascending aorta and pulmonary trunk.
*   **Posteriorly:** The esophagus and the descending thoracic aorta. 
*   **Pericardial Relation:** The posterior surface of the left atrium forms the anterior wall of the **oblique sinus** of the pericardium.

### Embryological Development
The left atrium develops from two different embryonic origins, which correspond to its dual internal texture (rough and smooth).

| Adult Structure | Embryological Origin |
| :--- | :--- |
| **Rough Part** (Left Auricle) | Left half of the primitive atrium. |
| **Smooth Part** | Incorporation of the dilated terminal parts of the pulmonary veins. |
| **Septal Wall** | Left half of the atrioventricular canal and the interatrial septum. |

### Clinical Anatomy and Applied Aspects

*   **Mitral Valve Disease:** Conditions such as mitral stenosis (narrowing) or mitral incompetence (leaking) lead to a poorly functioning valve. This causes abnormal pressure changes, resulting in increased pulmonary venous pressure, pulmonary edema, and significant enlargement (hypertrophy/dilation) of the left atrium.
*   **Esophageal Compression:** Because the left atrium forms the posterior surface of the heart, it lies immediately anterior to the esophagus. In cases of mitral stenosis, a massively enlarged left atrium presses backwards on the esophagus, which can cause **[[dysphagia]]** (difficulty in swallowing).
*   **Barium Swallow Test:** Radiologically, the enlargement of the left atrium can be visualized using a barium swallow study, which will show a distinct indentation and narrowing of the esophagus just posterior to the heart.

**Mnemonic to Remember Left Atrium Relations:**
**L-A-C-E**
*   **L**eft **A**trium
*   **C**ompresses
*   **E**sophagus
*(Helps you remember that an enlarged left atrium leads to esophageal compression and dysphagia).*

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
