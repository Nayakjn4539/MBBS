---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 560
---

# Quadratus Lumborum

The **Quadratus lumborum** is an irregularly shaped, rectangular or quadrate muscle located in the lumbar region of the posterior abdominal wall. It is broader at its inferior attachment than at its superior attachment. 

> [!warning] Diagram Alert
> Posterior abdominal wall highlighting the Quadratus Lumborum, illustrating its attachments between the iliac crest, the 12th rib, and the lumbar vertebrae, along with anterior relations like the kidneys and nerves

#### Attachments
The origin of the muscle lies below, and its insertion is directed upwards. 

| Attachment | Structural Details |
| :--- | :--- |
| **Inferior Attachment (Origin)** | • Aponeurotic fibers to the inner lip of the iliac crest (adjoining 5 cm, extending 5-7 cm lateral to the L4/L5 transverse processes).<br>• Iliolumbar ligament.<br>• Transverse process of the L5 vertebra. |
| **Superior Attachment (Insertion)** | • Medial half of the lower border (anteroinferior surface) of the 12th rib.<br>• Transverse processes of the upper four lumbar vertebrae.<br>• Lateral surface of the 12th thoracic vertebra. |

#### Fascicular Arrangement
The fascicles of the quadratus lumborum vary in number and size but are typically arranged in **three distinct layers**:
*   **Anterior layer:** Primarily consists of *iliocostal* (iliac crest to 12th rib) and *iliothoracic* fascicles.
*   **Middle layer:** Primarily consists of *lumbocostal* fascicles (lumbar transverse processes to the 12th rib).
*   **Posterior layer:** Primarily consists of *iliocostal* fascicles laterally and *iliolumbar* fascicles medially.

#### Nerve Supply
*   It is innervated by the ventral rami of spinal nerves **T12 to L4**.

#### Actions
The quadratus lumborum plays a crucial role in respiration and trunk movement:
1.  **Respiration:** It fixes the last (12th) rib during inspiration, providing a stable base so that the contraction of the [[diaphragm]] takes place more effectively.
2.  **Lateral Flexion:** When the pelvis is fixed, unilateral contraction causes lateral flexion of the vertebral column to the same side.
3.  **Extension:** When the muscles of both sides act together simultaneously, they extend the lumbar vertebral column.

> **Mnemonic for Actions:** Remember the word **F L E X** 
> **F**ixes the 12th rib (for the diaphragm)
> **L**ateral flexion (when acting unilaterally)
> **EX**tends the lumbar spine (when acting bilaterally)

#### Important Relations
The quadratus lumborum provides a supportive surface against which various neurovascular and visceral structures of the retroperitoneum lie. 
*   **Anterior Relations:** 
    *   The ascending colon (on the right) and the descending colon (on the left).
    *   Forms part of the posterior bed of the [[kidney]].
    *   The psoas major and psoas minor (when present) muscles, along with the diaphragm.
*   **Nerve Relations:** The subcostal (T12), iliohypogastric, and ilioinguinal nerves lie on the fascia immediately anterior to the quadratus lumborum muscle.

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
