---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 551
---

# External Oblique

### External Oblique Muscle

The external oblique is the largest, thickest, and most superficial of the three flat muscles of the anterolateral abdominal wall. Its muscle fibers run obliquely downwards, forwards, and medially. 

> [!warning] Diagram Alert
> anatomical view of the anterolateral abdominal wall demonstrating the external oblique muscle, its aponeurosis, and the formation of the inguinal ligament

#### Origin, Insertion, Innervation, and Action

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises by eight fleshy slips (digitations) from the outer surfaces and inferior borders of the lower eight ribs (Ribs 5–12). <br><br> *Note: The upper four slips interdigitate with the Serratus anterior; the lower four slips interdigitate with the Latissimus dorsi.* |
| **Insertion** | Most fibers end in a broad aponeurosis which inserts into the xiphoid process, the [[linea alba]], pubic symphysis, and pubic crest. <br><br> The lower fleshy muscular fibers insert directly into the anterior half of the outer lip of the iliac crest. |
| **Nerve Supply** | Lower six thoracic nerves (T7–T12), which include the lower five intercostal nerves and the subcostal nerve. |
| **Action** | **1.** Bilateral contraction compresses abdominal viscera, assisting in forced expiration, micturition, defecation, and parturition. <br> **2.** Bilateral contraction flexes the trunk. <br> **3.** Unilateral contraction causes lateral flexion of the trunk to the same side and rotation of the trunk to the *opposite* side. |

#### Aponeurosis and the Rectus Sheath
The fleshy fibers of the external oblique end in a broad, tendinous aponeurosis that covers the anterior aspect of the abdomen. 
*   It forms the anterior wall of the [[rectus sheath]] along its entire length. 
*   At the midline, the aponeurotic fibers from both sides decussate (cross over) to form a tough, median fibrous band known as the **linea alba**, which extends from the xiphoid process to the pubic symphysis.

#### Modifications of the External Oblique Aponeurosis
The lower border of the external oblique aponeurosis presents several highly significant anatomical and surgical modifications in the groin region:

1. **[[inguinal ligament]] (Poupart's Ligament):** Formed by the thickened, in-rolled, and folded lower free margin of the external oblique aponeurosis. It extends from the Anterior Superior Iliac Spine (ASIS) to the pubic tubercle.
2. **Lacunar Ligament (Gimbernat's Ligament):** A triangular, fibrous extension that passes backwards and laterally from the medial end of the inguinal ligament to attach to the pecten pubis (pectineal line).
3. **Pectineal Ligament (Cooper's Ligament):** A strong fibrous band extending laterally from the base of the lacunar ligament along the pecten pubis.
4. **Reflected Part of the Inguinal Ligament:** Aponeurotic fibers that pass upwards and medially from the superficial inguinal ring to insert into the linea alba.

#### Superficial Inguinal Ring
The superficial inguinal ring is a triangular defect or opening in the aponeurosis of the external oblique muscle.
*   **Location:** Situated just above and medial to the pubic tubercle.
*   **Contents Transmitted:** It provides an exit for the spermatic cord in males (or the round ligament of the uterus in females) and the ilioinguinal nerve.
*   **Fascial Contribution:** The margins of the ring (the medial and lateral crura) extend onto the spermatic cord as the **external spermatic fascia**.

#### Clinical Anatomy
*   **Inguinal Hernias:** The superficial inguinal ring is a natural point of weakness in the anterior abdominal wall. In an *indirect inguinal hernia*, the hernial sac passes through the deep inguinal ring, travels the length of the inguinal canal, and emerges through the superficial ring, covered by the external spermatic fascia derived from the external oblique aponeurosis.
*   **Surgical Incisions:** The direction of the external oblique fibers is clinically vital during muscle-splitting (gridiron) incisions, such as McBurney’s incision for an appendectomy. The muscle fibers are bluntly separated along their downward and medial orientation rather than cut, which preserves muscle function and drastically reduces the risk of postoperative incisional hernias.

> **Mnemonic for External Oblique Fiber Direction:**
> Think of putting your **"Hands in your front pockets"**. 
> *Your fingers point downwards, forwards, and medially—exactly the direction of the external oblique muscle fibers.*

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
