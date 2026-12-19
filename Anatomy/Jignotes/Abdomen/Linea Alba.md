---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 574
---

# Linea Alba

### Definition and Location
The linea alba (Latin for "white line") is a single, midline tendinous raphe located on the anterior abdominal wall. It forms a central vertical groove separating the right and left halves of the abdominal wall, lying directly between the two [[rectus abdominis]] muscles.

### Extent and Attachments
*   **Superior Attachment:** It is attached superiorly to the xiphoid process of the sternum.
*   **Inferior Attachments:** At its distal end, it has a dual attachment to the pelvis:
    *   *Superficial fibers* attach to the [[pubic symphysis]].
    *   *Deep fibers* form a triangular lamella that attaches posteriorly to the pubic crests on both sides; this specific deep attachment is known as the **adminiculum lineae albae**.
*   **Additional Muscle Attachment:** The small, triangular *pyramidalis* muscle attaches directly to the suprapubic part of the linea alba.

### Formation and Composition
The linea alba is created by the highly organized interlacing and decussation (crossing over) of the aponeuroses of the three flat muscles of the anterolateral abdominal wall. 
These muscles include:
1.  **External abdominal oblique** 
2.  **Internal abdominal oblique** 
3.  **Transversus abdominis** 

**Mnemonic:**
To remember the three flat muscles whose aponeuroses form the linea alba, remember: **E.I.T.** 
**E**at **I**n **T**ime (to keep your linea alba flat and fine!)
*   **E**xternal oblique
*   **I**nternal oblique
*   **T**ransversus abdominis

> [!warning] Diagram Alert
> midline view of the anterior abdominal wall showing the linea alba, bilateral rectus abdominis muscles, and tendinous intersections

### Morphology and Variations
*   **Visibility:** In lean and muscular individuals, it is visible externally as a shallow longitudinal midline groove.
*   **Width Variations:** The width of the linea alba changes along its vertical descent:
    *   It is significantly **wider superior to the umbilicus** and narrows inferiorly.
    *   It reaches its maximum width exactly at the level of the umbilicus.
*   **Demographic Variations:** The linea alba is naturally wider and thinner in women compared to men, particularly in multiparous women, individuals over 50 years of age, and those with obesity. 
*   **Vascularity:** It is a relatively bloodless (avascular) structure, though it is crossed superficially from side to side by a few small blood vessels.

### Clinical Anatomy

| Clinical Condition | Anatomical Basis & Presentation |
| :--- | :--- |
| **Surgical Incisions (Laparotomy)** | Because the linea alba is relatively bloodless and devoid of major nerves, a median/midline incision through it is frequently used to enter the abdominal cavity. However, because it relies on fibrous healing rather than muscle apposition, midline incisions are more prone to postoperative incisional hernias. |
| **[[Epigastric hernia]]** | Occurs through structural weaknesses in the upper part of the linea alba, where the raphe is naturally wider and thinner. |
| **Diastasis Recti (Divarication of Recti)** | The linea alba can pathologically thin and widen, causing the left and right rectus abdominis muscles to separate. This is common due to chronic straining, obesity, or pregnancy. Abdominal viscera may protrude beneath this thinned tissue as a broad, midline lenticular bulge when intra-abdominal pressure increases, though the layers of the wall remain intact (not a true hernia). |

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
