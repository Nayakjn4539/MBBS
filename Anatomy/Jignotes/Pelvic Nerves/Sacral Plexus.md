---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Nerves
up: 703
---

# Sacral Plexus

### Formation and Root Value
The Sacral plexus is a major somatic nerve plexus located in the lesser pelvis. It provides motor and sensory innervation to the posterior thigh, most of the lower leg, the entire foot, and the perineum. 
*   **Roots:** Formed by the ventral primary rami of **L4 (descending branch), L5, S1, S2, S3, and part of S4**. 
*   **[[Lumbosacral trunk]]:** The descending branch of L4 joins the entire ventral ramus of L5 to form the heavy lumbosacral trunk. It descends over the ala of the sacrum, crosses the pelvic brim anterior to the sacroiliac joint, and joins the first sacral nerve.
*   **Divisions:** Before forming the terminal branches, the ventral rami of the sacral nerves (except S4) divide into **ventral (anterior)** and **dorsal (posterior)** divisions.

### Location and Relations
The plexus is triangular in shape, with its base situated at the anterior sacral foramina and its apex at the greater sciatic foramen.
*   **Posteriorly:** It rests directly on the anterior surface of the Piriformis muscle.
*   **Anteriorly:** It is covered by the parietal pelvic fascia, which separates it from the internal iliac vessels, the ureter, the sigmoid colon (on the left), and coils of the ileum (on the right).

> [!warning] Diagram Alert
> Formation and branches of the sacral plexus showing the lumbosacral trunk and the ventral and dorsal divisions of the sacral rami

### Branches of the Sacral Plexus

#### 1. Branches from the Dorsal Divisions (Posterior)
These branches primarily supply the extensor musculature and overlying skin.

| Nerve | Root Value | Area of Innervation / Distribution |
| :--- | :--- | :--- |
| **Superior gluteal nerve** | L4, L5, S1 | Gluteus medius, gluteus minimus, tensor fasciae latae. |
| **Inferior gluteal nerve** | L5, S1, S2 | Gluteus maximus muscle (sole motor supply to this large postural muscle). |
| **Nerve to piriformis** | S1, S2 | Piriformis muscle. |
| **Common peroneal part** of the [[Sciatic nerve]] | L4, L5, S1, S2 | Short head of biceps femoris; muscles of the anterior and lateral compartments of the leg and dorsum of the foot. |

#### 2. Branches from the Ventral Divisions (Anterior)
These branches generally supply the flexor musculature and perineal structures.

| Nerve | Root Value | Area of Innervation / Distribution |
| :--- | :--- | :--- |
| **Nerve to quadratus femoris** | L4, L5, S1 | Quadratus femoris, inferior gemellus, and the hip joint. |
| **Nerve to obturator internus** | L5, S1, S2 | Obturator internus and superior gemellus muscles. |
| **[[Pudendal nerve]]** | S2, S3, S4 | Principal nerve of the perineum; supplies the external anal sphincter, muscles of the urogenital triangle, and skin of the perineum/external genitalia. |
| **Tibial part** of the Sciatic nerve | L4, L5, S1, S2, S3 | Hamstring muscles (except short head of biceps), posterior compartment of the leg, and intrinsic muscles of the sole of the foot. |
| **Pelvic splanchnic nerves** | S2, S3, S4 | Parasympathetic supply to the pelvic viscera and hindgut (descending colon to upper anal canal). |
| **Muscular branches** | S4 | Levator ani, coccygeus, and external anal sphincter. |

#### 3. Mixed/Combined Branches
*   **Posterior cutaneous nerve of the thigh:** Formed by the union of dorsal divisions of S1 and S2, and ventral divisions of S2 and S3. It supplies the skin over the lower buttock, back of the thigh, and upper calf.

### Important Major Branches

*   **Sciatic Nerve:** The thickest nerve in the body. It leaves the pelvis via the greater sciatic foramen below the piriformis muscle. It is actually two nerves bundled together in a common connective tissue sheath: the tibial nerve (ventral divisions) and common peroneal nerve (dorsal divisions). 
*   **Pudendal Nerve:** Leaves the pelvis through the greater sciatic foramen (below the piriformis), crosses the apex of the sacrospinous ligament, and immediately re-enters the perineum through the lesser sciatic foramen to travel in the pudendal (Alcock's) canal.

> **Mnemonic for major branches of the Sacral Plexus:**
> **SIPPS**
> **S**uperior gluteal nerve
> **I**nferior gluteal nerve
> **P**osterior cutaneous nerve of the thigh
> **P**udendal nerve
> **S**ciatic nerve

### Clinical Anatomy

*   **Plexus Compression:** Because of its deep location resting against the posterior pelvic wall, the sacral plexus can be compressed by pelvic malignancies (e.g., cervical, prostatic, or rectal cancer) or by the fetal head during the late stages of pregnancy. This typically presents as referred pain radiating down the lower limb (*sciatica*).
*   **Pudendal Nerve Block:** Commonly utilized in obstetrics to provide anesthesia to the perineum during vaginal delivery. The nerve is blocked as it crosses the ischial spine, which can be palpated transvaginally.
*   **Sciatic Nerve Injury (Intramuscular Injections):** The sciatic nerve is vulnerable to injury from poorly placed gluteal intramuscular injections. To avoid the nerve, injections must always be administered in the *upper outer quadrant* of the buttock. 
*   **Piriformis Syndrome:** Spasm or hypertrophy of the piriformis muscle can compress the exiting sciatic nerve, leading to pain in the buttock that radiates down the posterior thigh.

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
