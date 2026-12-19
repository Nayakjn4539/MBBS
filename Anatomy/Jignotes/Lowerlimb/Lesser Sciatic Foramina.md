---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 776
---

# Lesser Sciatic Foramina

### Lesser Sciatic Foramen

The lesser sciatic foramen is a significant topographical opening located in the posterior pelvic wall, serving primarily as the anatomical **gateway of the perineal region**. It allows specific neurovascular and muscular structures to transition between the gluteal region, the pelvis, and the perineum.

#### Boundaries
The foramen is formed when the bony lesser sciatic notch is converted into a closed ring by two major pelvic ligaments.

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Anterior** | Tuberosity of the ischium |
| **Superior** | Ischial spine and the smaller, horizontal [[sacrospinous ligament]] |
| **Posterior** | The long, vertical [[sacrotuberous ligament]] |

> [!warning] Diagram Alert
> bony boundaries and ligamentous formations of the greater and lesser sciatic foramina including the sacrospinous and sacrotuberous ligaments

#### Structures Passing Through the Lesser Sciatic Foramen
The structures traversing the lesser sciatic foramen consist of one muscle tendon and a bundle of critical neurovascular structures. 

| Category | Structures | Direction of Travel |
| :--- | :--- | :--- |
| **Muscle Tendon** | Tendon of the [[obturator internus]] muscle | Exits the pelvis through the foramen to reach its insertion on the greater trochanter of the femur. |
| **Nerves** | [[Pudendal nerve]] <br> Nerve to obturator internus | Enters the perineum from the gluteal region. |
| **Vessels** | The internal pudendal vessels (artery and vein) | Enters the perineum from the gluteal region. |

**Mnemonic for Neurovascular Contents:**
To easily remember the neurovascular structures that exit the greater sciatic foramen, hook around the ischial spine, and *enter* the lesser sciatic foramen, use the simple mnemonic **PIN**:
*   **P** - Pudendal nerve
*   **I** - Internal pudendal vessels
*   **N** - Nerve to obturator internus

#### Anatomical Pathway and Functional Significance
*   **The "PIN" Loop:** The pudendal nerve and internal pudendal vessels originally exit the pelvic cavity via the greater sciatic foramen. They then pass posterior to the ischial spine and the sacrospinous ligament, immediately diving back into the perineum by passing through the lesser sciatic foramen.
*   **Pudendal Canal (Alcock's Canal):** After entering the lesser sciatic foramen, the pudendal nerve and internal pudendal vessels run forward along the lateral wall of the ischioanal fossa. They are enclosed within a fascial tunnel of the obturator fascia known as the pudendal canal.
*   **Muscle Exit Route:** The obturator internus originates on the deep (pelvic) surface of the obturator membrane and surrounding bone. Its tendon converges, bends at a right angle around the lesser sciatic notch, and passes out through the lesser sciatic foramen to act as a lateral rotator of the extended femur.

#### Clinical Anatomy
*   **Pudendal Nerve Block:** The ischial spine serves as a palpable bony landmark (via transvaginal or transrectal palpation) to locate the pudendal nerve as it crosses the sacrospinous ligament and enters the lesser sciatic foramen. Injecting a local anesthetic here effectively blocks perineal sensation, which is highly useful during childbirth or minor perineal surgeries.
*   **Pudendal Neuralgia (Entrapment):** The pudendal nerve can become compressed or entrapped as it loops through the narrow space of the lesser sciatic foramen (between the sacrotuberous and sacrospinous ligaments) or within the pudendal canal, leading to severe, chronic perineal pain and incontinence.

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
