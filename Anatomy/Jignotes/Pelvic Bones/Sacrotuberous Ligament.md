---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 680
---

### The Sacrotuberous Ligament

**Overview**
The sacrotuberous ligament is a long and strong fibrous band located in the posterior region of the bony pelvis. It plays a crucial role in stabilizing the pelvic girdle and delineating key anatomical spaces and foramina.

**Attachments**
*   **Superior/Medial Attachments:** It attaches extensively to the posterior iliac spines, as well as the lateral margins of the sacrum and coccyx.
*   **Inferior/Lateral Attachment:** It descends obliquely from the posterior pelvis to attach to the medial margin of the ischial tuberosity.

**Anatomical Relations**
*   **Relation to Sacrospinous Ligament:** The sacrotuberous ligament lies superficial to the [[sacrospinous ligament]], which is a shorter, thicker, and triangular band situated deep to it. 
*   **Muscular Relations:** It is situated between the [[gluteus maximus]] muscle dorsally and the coccygeus muscle ventrally.
*   **Muscle Origins:** The lower portion of the sacrotuberous ligament provides a site of origin for the long head of the [[biceps femoris]] muscle.

**Functional and Structural Significance**
*   **Formation of Foramina:** Together with the sacrospinous ligament, it bridges the anatomical gap between the hip bone and the sacrum. This structural arrangement converts the greater and lesser sciatic notches into the greater and lesser sciatic foramina, respectively.
*   **Pelvic Outlet Boundary:** It forms the posterolateral boundary of the pelvic outlet.
*   **Perineum Boundary:** It constitutes the deep posterolateral boundary of the perineum, bridging the space between the ischial tuberosities and the tip of the coccyx.

> [!warning] Diagram Alert
> posterior and lateral views of the bony pelvis demonstrating the sacrotuberous and sacrospinous ligaments, highlighting the formation of the greater and lesser sciatic foramina

### Summary of Major Pelvic Ligaments

| Feature | Sacrotuberous Ligament | Sacrospinous Ligament |
| :--- | :--- | :--- |
| **Shape** | Long and strong | Short, thick, and triangular |
| **Lateral Attachment** | Medial margin of the ischial tuberosity | Ischial spine |
| **Relative Position** | Superficial (posterior) | Deep (anterior) |

**Mnemonic**
To easily remember the lateral attachments of these two major ligaments, use the "S-S and T-T" rule:
*   Sacro**spinous** attaches to the Ischial **spine**.
*   Sacro**tuberous** attaches to the Ischial **tuberosity**.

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
