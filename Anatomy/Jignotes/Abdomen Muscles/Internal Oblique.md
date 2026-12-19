---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 552
---

# Internal Oblique

### Internal Oblique Muscle

The **internal oblique** is a broad, thin, and irregularly quadrilateral muscle situated in the anterolateral abdominal wall. It lies deep to the external oblique and superficial to the transversus abdominis. 

> [!warning] Diagram Alert
> layers of the anterolateral abdominal wall showing the internal oblique muscle, its origin, insertion, and fiber direction

#### Origin, Insertion, Innervation, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | • Lateral two-thirds of the inguinal ligament (iliopectineal arch) <br> • Anterior two-thirds of the intermediate area of the iliac crest <br> • Posteriorly from the thoracolumbar fascia |
| **Insertion** | • **Upper fibers:** Pass obliquely upwards and insert into the inferior borders and tips of the lower 3 or 4 ribs and their cartilages. <br> • **Middle fibers:** Diverge to form an aponeurosis that inserts into the [[Linea alba]]. <br> • **Lower fibers:** Arch downwards and medially, fusing with the aponeurosis of the transversus abdominis to form the [[Conjoint tendon]], which inserts into the pubic crest and pecten pubis. |
| **Nerve Supply** | Ventral rami of the lower six thoracic nerves (T7–T11 intercostal nerves, T12 subcostal nerve) and the first lumbar nerve (iliohypogastric and ilioinguinal nerves). |
| **Action** | • Compresses and supports abdominal viscera (maintains intra-abdominal pressure). <br> • Flexes the trunk anteriorly (when both sides contract). <br> • Laterally flexes the trunk to the same side. <br> • **Rotates the trunk to the same (ipsilateral) side.** <br> • Assists in forced expiration, micturition, defecation, and parturition. |

#### Fiber Direction & Mnemonic
Unlike the external oblique fibers which run downwards and medially, the majority of the internal oblique fibers run **upwards and medially**. 

> **Mnemonic:** To remember the fiber directions of the obliques: 
> *   **External Oblique:** "Hands in your pockets" (downward and medial)
> *   **Internal Oblique:** "Hands on your chest/tits" (upward and medial)

#### Key Anatomical Contributions

The internal oblique muscle plays a crucial role in forming several important anatomical structures in the abdominal wall and groin region:

**1. Contribution to the Rectus Sheath**
The aponeurosis of the internal oblique heavily modifies the [[Rectus sheath]] depending on the level of the abdominal wall:
*   **Above the Arcuate Line:** The aponeurosis splits into two laminae (anterior and posterior). The anterior lamina blends with the external oblique aponeurosis to form the anterior wall of the rectus sheath. The posterior lamina blends with the transversus abdominis aponeurosis to form the posterior wall.
*   **Below the Arcuate Line:** The aponeurosis does *not* split. It passes entirely anterior to the rectus abdominis muscle, fusing with the aponeuroses of the external oblique and transversus abdominis to form a thick anterior wall, leaving the posterior wall deficient (resting directly on the transversalis fascia).

**2. Triple Relation to the Inguinal Canal**
The internal oblique has a unique "triple relation" to the [[Inguinal canal]]:
*   **Anterior Wall:** In its lateral one-third, the fleshy fibers of the internal oblique form the anterior wall of the canal (superficial to the deep inguinal ring).
*   **Roof:** The lower muscular fibers arch *over* the spermatic cord (or round ligament in females) to form the roof of the canal.
*   **Posterior Wall:** Medially, its tendinous fibers fuse with those of the transversus abdominis to form the conjoint tendon, forming the strong medial part of the posterior wall (behind the superficial inguinal ring).

**3. Formation of the Cremaster Muscle**
*   The fibers of the internal oblique that originate adjacent to the inguinal ligament get dragged down into the scrotum during the descent of the testes. 
*   These loops of muscle fibers form the [[Cremaster muscle]], which surrounds the spermatic cord and testis. 
*   This muscle is responsible for the **cremasteric reflex** (pulling the testis upward for temperature regulation and protection), innervated by the genital branch of the genitofemoral nerve.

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
