---
status: pending
tags: []
subject: Anatomy
topic: Lungs
up: 503
---

# Lingula of Lung

### Anatomical Features of the Lingula

The **lingula** (from the Latin word for "little tongue") is a small, distinct, tongue-like projection of pulmonary tissue found exclusively on the [[left lung]]. 

*   **Location:** It extends from the lowest part of the anterior border of the superior lobe of the left lung.
*   **Relationship to the Cardiac Notch:** It is situated immediately inferior to the [[cardiac notch]], which is a deep indentation on the anterior border of the left lung created by the apex of the heart.
*   **Morphological Significance:** Embryologically and morphologically, the lingula is considered the left-sided equivalent of the middle lobe of the right lung. Because the heart projects predominantly to the left side of the thoracic cavity, the would-be "middle lobe" of the left lung remains underdeveloped, leaving the lingula as its anatomical remnant.

> [!warning] Diagram Alert
> medial and costal surfaces of the left lung highlighting the cardiac notch and the tongue like lingula

### Bronchopulmonary Segments of the Lingula

Even though the left lung only has two anatomical lobes (superior and inferior), the lingula functions as a distinct sector with its own airway and vascular supply. It is aerated by the **lingular bronchus**, which arises from the left superior lobar bronchus. 

The lingula is divided into two distinct [[bronchopulmonary segments]]:
1.  **Superior lingular segment (S4):** Aerated by the superior lingular segmental bronchus (B4).
2.  **Inferior lingular segment (S5):** Aerated by the inferior lingular segmental bronchus (B5).

### Comparison: Right Lung vs. Left Lung

The presence of the lingula is a major differentiating feature when identifying the lungs in gross anatomy or radiological imaging. 

| Feature | Right Lung | Left Lung |
| :--- | :--- | :--- |
| **Total Lobes** | Three (Superior, Middle, Inferior) | Two (Superior, Inferior) |
| **Total Fissures** | Two (Oblique and Horizontal) | One (Oblique) |
| **Lingula** | Absent | Present (on the superior lobe) |
| **Cardiac Impression/Notch**| Shallow or absent | Deep cardiac notch present |

*[Source: 1122, 1187]*

### Easy to Remember Mnemonic

To remember the location and significance of the lingula during examinations, use the following memory aid:

**"Lingula is on the Left"**
*The lingula acts like an atrophied middle lobe. Because the lingula takes the place of a full lobe, the left lung has only two "true" lobes, whereas the right lung has three.*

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
