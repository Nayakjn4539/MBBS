---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 760
---

# Suspensory Ligament of Penis

**Overview and Location**
The suspensory ligament of the penis is a strong, triangular band of fibrous connective tissue that provides critical support to the male external genitalia. It is located in the perineum at the junction between the fixed root of the penis and the free, pendulous body. 

> [!warning] Diagram Alert
> Sagittal section of the male pelvis and perineum showing the attachments of the suspensory and fundiform ligaments to the pubic symphysis and penis

**Anatomical Attachments**
*   **Superior Attachment (Origin):** Arises from the anterior aspect of the [[pubic symphysis]].
*   **Inferior Attachment (Insertion):** Extends downwards and blends intimately with the deep fascia of the penis (Buck's fascia) on either side of the penis.

**Key Characteristics and Relations**
*   **Composition:** It is composed primarily of dense elastic fibers, which allow it to accommodate changes in the size and position of the penis.
*   **Relationship to Fundiform Ligament:** It is positioned strictly ***deep*** to the fundiform ligament of the penis. The fundiform ligament descends from the linea alba and splits to form a sling around the penis, sitting superficial to the suspensory ligament.

**Functional Significance**
*   **Structural Anchorage:** It anchors the pendulous portion of the penis securely to the bony pelvis, supporting its weight.
*   **Role in Erection:** By maintaining a firm attachment to the pubic symphysis, the suspensory ligament holds the erect penis close to the pubic bone, maintaining its upward and stable anatomical trajectory during erection.

**Comparison of Penile Ligaments**

| Feature | Suspensory Ligament | Fundiform Ligament |
| :--- | :--- | :--- |
| **Position** | Deep | Superficial |
| **Superior Attachment** | Anterior aspect of pubic symphysis | Linea alba (lower part) |
| **Inferior Attachment** | Blends with deep fascia of the penis | Splits to enclose the penis like a sling |
| **Primary Composition** | Mostly elastic fibers | Fibrous/fascial continuation |

**Mnemonic**
To remember the arrangement of the supporting ligaments of the penis from superficial to deep, remember: 
***F**un **S**tuff!*
*   **F**undiform is in **F**ront (Superficial, descending from the linea alba).
*   **S**uspensory is **S**nug against the bone (Deep, attached to the pubic symphysis).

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
