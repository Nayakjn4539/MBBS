---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 868
---

# Pudendal Nerve

### Origin and Root Value
*   The pudendal nerve is the principal nerve of the perineum.
*   It arises from the ventral rami of the [[Sacral plexus]], specifically deriving its nerve fibers from the **S2, S3, and S4** spinal segments.

### Course and Relations
The nerve follows a complex, winding course from the pelvis to the perineum:
*   **In the Pelvis:** It branches directly from the sacral plexus within the pelvic cavity.
*   **Gluteal Region:** It enters the gluteal region by passing through the greater sciatic foramen, emerging just below the piriformis muscle.
*   **At the Ischial Spine:** The nerve then briefly crosses the apex or lateral end of the sacrospinous ligament, lying directly over the Ischial spine. At this precise location, it is situated medial to the internal pudendal vessels.
*   **Entering the Perineum:** It immediately leaves the gluteal region by diving through the lesser sciatic foramen to enter the perineum.
*   **In the Ischioanal Fossa:** It travels anteriorly along the lateral wall of the Ischioanal fossa, where it is enclosed within a fascial tunnel known as the [[Pudendal canal]] (Alcock's canal). The pudendal canal is formed between the obturator fascia and the lunate fascia.

> [!warning] Diagram Alert
> course of the pudendal nerve through the greater and lesser sciatic foramina into the pudendal canal

### Branches and Distribution
Within the pudendal canal, the pudendal nerve divides into three major branches:

| Branch | Type | Distribution / Supply |
| :--- | :--- | :--- |
| **Inferior Rectal Nerve** | Mixed | Arises in the posterior part of the canal. It supplies the mucous membrane of the lower part of the anal canal, the external anal sphincter, and the perianal skin. |
| **Perineal Nerve** | Mixed | The larger terminal branch. It supplies the muscles of the superficial and deep perineal pouches, and gives sensory cutaneous branches to the posterior scrotum or labia. |
| **Dorsal Nerve of Penis/Clitoris** | Sensory | The smaller terminal branch. It runs on the dorsum of the penis/clitoris and supplies the skin of the body of the penis/clitoris and the glans. |

### Functions
*   **Motor:** Supplies all the skeletal muscles of the perineum, including the external anal sphincter, external urethral sphincter, and the muscles of the superficial and deep perineal pouches. It also provides some motor innervation to the levator ani muscle.
*   **Sensory:** Provides sensory innervation to the skin of the perineum and external genitalia.
*   **Physiological Roles:** By controlling the voluntary sphincters and perineal muscles, it is heavily involved in controlling *micturition*, *defaecation*, *erection*, *ejaculation*, and plays a role in *parturition*.

### Clinical Anatomy

#### Pudendal Nerve Block
*   **Indication:** Frequently utilized in obstetrics to provide painless childbirth (vaginal delivery) and for minor vaginal or perineal operations.
*   **Procedure:** A local anaesthetic agent is injected near the ischial spine. The needle is passed through the vaginal wall and guided by the physician's palpating finger directly to the bony landmark of the ischial spine.
*   *Anatomical Pitfall:* Since perineal sensations are also mediated by the ilioinguinal (L1), genitofemoral (L1, L2), and posterior cutaneous nerves of the thigh, these may also need to be infiltrated anteriorly and laterally along the labia majora to achieve complete perineal anaesthesia.

#### Pudendal Nerve Injury
*   **Mechanism:** Can occur due to prolonged compression (e.g., from bicycle saddles) or severe obstetric trauma during childbirth. 
*   **Consequences:** Loss of function of the pudendal nerve leads to a complete loss of general sensation in the perineum. It also causes motor loss in the deep and superficial perineal pouches, weakness of the external sphincters leading to urinary and fecal incontinence, and some loss of function of the levator ani muscle.

> **Mnemonic for Root Value and Function:**
> **"S2, S3, S4 keeps the poo and pee off the floor!"** 
> *(Reminds you of the root values and its motor control over the external anal and urethral sphincters).*

> **Mnemonic for Branches of the Pudendal Nerve:**
> **I** **P**ass **D**own:
> *   **I**nferior rectal nerve
> *   **P**erineal nerve
> *   **D**orsal nerve of penis/clitoris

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
