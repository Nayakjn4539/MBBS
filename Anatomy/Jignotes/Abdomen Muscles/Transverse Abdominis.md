---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 553
---

# Transverse Abdominis

### Transversus Abdominis

The transversus abdominis is the deepest of the three large flat muscles located in the anterolateral aspect of the abdominal wall. It plays a critical role in core stability, protecting the abdominal viscera, and contributing to the formation of major fascial structures in the abdomen. 

#### Muscle Attachments, Nerve Supply, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Interdigitates with the fibers of the thoracoabdominal diaphragm; also arises from the anterior border of the ilium and the sheath of the iliopsoas. |
| **Insertion** | The fibers end in an extensive aponeurosis that reaches the midline to insert into the linea alba; distally, it unites with the internal oblique to form the [[Conjoint tendon]] (conjoined aponeurosis), which attaches to the pubic crest and pecten pubis. |
| **Nerve Supply** | Innervated by the ventral rami of the distal six thoracic and first lumbar spinal nerves. This includes terminal branches of the distal five intercostal nerves, the subcostal nerve, the iliohypogastric nerve, and the ilioinguinal nerve. |
| **Actions** | Primarily contributes to the maintenance of abdominal tone and increases intra-abdominal pressure. |

#### Key Structural Relationships

**1. Contribution to the Rectus Sheath**
The aponeurosis of the transversus abdominis helps form the [[Rectus sheath]], which encloses the rectus abdominis muscle. Its structural contribution changes depending on the level of the abdominal wall:
*   **Above the arcuate line:** The aponeurosis of the transversus abdominis fuses with the posterior lamina of the internal abdominal oblique aponeurosis to form the *posterior wall* of the rectus sheath.
*   **Below the arcuate line:** The posterior wall of the rectus sheath is completely deficient (leaving the rectus abdominis to rest directly on the transversalis fascia). Here, the aponeurosis of the transversus abdominis passes *anteriorly* to fuse with the other flat muscles, forming the *anterior wall* of the rectus sheath.

**2. Relationship with the Inguinal Canal**
*   **Roof:** The arching lower fibers of the transversus abdominis and the internal oblique form the roof of the [[Inguinal canal]].
*   **Posterior Wall:** The distal union of the transversus abdominis and internal oblique forms the conjoint tendon, which strengthens the medial aspect of the posterior wall of the inguinal canal.
*   **Spermatic Cord:** Unlike the internal and external oblique muscles, the transversus abdominis *does not* contribute any fascial layer to the coverings of the spermatic cord.

**3. The Neurovascular Plane**
The nerves and blood vessels of the anterior abdominal wall course through a specific Neurovascular plane. This plane is located strictly between the internal oblique muscle and the transversus abdominis muscle.

---

**Mnemonic to Remember the Neurovascular Plane:**
Remember **"I.T. Department"**: The nerves and vessels of the abdominal wall work in the **I.T.** plane—between the **I**nternal oblique and **T**ransversus abdominis muscles. 

> [!warning] Diagram Alert
> cross-section of the anterolateral abdominal wall showing the external oblique, internal oblique, transversus abdominis, the neurovascular plane between the innermost two layers, and the formation of the rectus sheath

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
