---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 556
---

# Pyramidalis

### Pyramidalis Muscle

The **pyramidalis** is a small, triangular-shaped muscle located in the lower anterior abdominal wall. It is considered rudimentary in humans and varies considerably in size. 

> [!warning] Diagram Alert
> Anterior abdominal wall showing the distal rectus abdominis, the rectus sheath, and the small triangular pyramidalis muscle attaching to the linea alba

#### Anatomical Location and Relations
*   **Position:** It lies superficial (anterior) to the distal part of the [[rectus abdominis]] muscle.
*   **Containment:** Both the rectus abdominis and the pyramidalis are enclosed within the lower portion of the [[rectus sheath]].
*   **Variations:** It is highly variable. The muscle may be larger on one side than the other, completely absent on one or both sides (in up to 20% of individuals), or occasionally duplicated.

#### Attachments
*   **Origin (Inferior):** Arises by tendinous fibres from the antero-superior margin (anterior surface) of the body of the pubis, as well as from ligamentous fibres anterior to the [[pubic symphysis]].
*   **Insertion (Superior):** The muscle fibres travel upwards and medially, tapering into a pointed apex that inserts into the [[linea alba]]. This insertion point frequently lies halfway between the umbilicus and the pubis, though it can extend higher.

#### Neurovascular Supply
*   **Nerve Supply:** It is innervated by the **subcostal nerve** (ventral ramus of T12).
*   **Blood Supply:** It receives its vascular supply from branches of the [[inferior epigastric artery]]. A small arterial branch frequently crosses the midline posterior to the muscle belly to anastomose with the corresponding vessel on the opposite side.

#### Action and Clinical Significance
*   **Action:** When it contracts, it acts to **tense the linea alba**. 
*   **Clinical Relevance:** Because it is a rudimentary muscle, the functional necessity of tensing the linea alba is unclear, making the muscle of very little clinical or surgical significance. 

#### Summary Table

| Feature | Description |
| :--- | :--- |
| **Shape** | Small, triangular |
| **Origin** | Anterior surface of the body of pubis and anterior to pubic symphysis |
| **Insertion** | Linea alba (usually midway between umbilicus and pubis) |
| **Nerve Supply** | Subcostal nerve (T12) |
| **Blood Supply** | Branches of the inferior epigastric artery |
| **Action** | Tenses the linea alba |

**Mnemonic to Remember Nerve and Action:**
*“**T**welve **Pyramids** **Tense** the **Line**”* 
(The **T12** nerve supplies the **Pyramidalis**, which **Tenses** the **Linea** alba).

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
