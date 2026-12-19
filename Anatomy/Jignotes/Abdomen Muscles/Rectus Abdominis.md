---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 555
---

# Rectus Abdominis

The Rectus abdominis is a paired, long, and strap-like muscle extending along the entire length of the anterior abdominal wall. It is situated on either side of the midline [[linea alba]] and is characteristically widest in the proximal (upper) abdomen. 

> [!warning] Diagram Alert
> Gross anatomy of the anterior abdominal wall showing the Rectus Abdominis, its tendinous intersections, and its relation to the Rectus Sheath

#### Origin and Insertion
The muscle fibers run vertically upwards from the pelvis to the lower thorax. 

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises by two tendinous heads: <br>• *Lateral head:* Originates from the lateral part of the pubic crest. <br>• *Medial head:* Originates from the medial part of the pubic crest and the anterior pubic ligament. |
| **Insertion** | Inserts onto the front of the thoracic wall along a horizontal line passing laterally from the xiphoid process, specifically cutting the **7th, 6th, and 5th costal cartilages** in that order. |

#### Nerve Supply & Blood Supply
*   **Nerve Supply:** Innervated by the terminal branches of the lower six or seven thoracic spinal nerves (T7–T12).
*   **Blood Supply:** Primarily supplied by the superior and inferior epigastric arteries, which run longitudinally posterior to the muscle belly.

#### Actions
*   Acts as the principal flexor of the trunk/lumbar vertebral column.
*   Helps maintain the tone of the anterior abdominal wall and protects the underlying abdominal viscera.
*   Assists in depressing the ribs during forceful expiration.

#### Key Anatomical Features

**1. Tendinous Intersections**
The muscle fibers are interrupted by transverse fibrous bands called tendinous intersections (usually three, occasionally four). 
*   *Locations:* 
    1. One opposite the umbilicus.
    2. One opposite the free end of the xiphoid process.
    3. One midway between the xiphoid and the umbilicus.
    *(Occasionally, 1 or 2 incomplete intersections may be present below the umbilicus).*
*   *Anatomical Importance:* These bands rarely extend through the entire posterior thickness of the muscle. Instead, they blend tightly with the anterior layer of the [[rectus sheath]]. Functionally, they subdivide the muscle into shorter segments, making it significantly more powerful by increasing the number of functional muscle fibers.

**2. Relation to the Rectus Sheath**
The rectus abdominis is the largest content of the rectus sheath (formed by the aponeuroses of the flat abdominal muscles). 
*   *Above the arcuate line:* The muscle is completely enclosed anteriorly and posteriorly.
*   *Below the arcuate line:* The posterior wall of the sheath is deficient. Here, the rectus abdominis rests directly on the fascia transversalis and extraperitoneal connective tissue.

#### Mnemonic for Rectus Abdominis
To remember the vital attachments and nerve supply, use **FLEX 5-6-7**:
*   **F**lexes the trunk
*   **L**ower six or seven thoracic nerves (Nerve supply)
*   **E**nclosed in the rectus sheath
*   **X**iphoid process, along with **5th, 6th, and 7th** costal cartilages (Insertion)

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
