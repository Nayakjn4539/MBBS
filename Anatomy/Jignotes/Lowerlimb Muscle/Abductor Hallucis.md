---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 915
---

# Abductor Hallucis

### Abductor Hallucis Muscle

The **Abductor Hallucis** is a prominent muscle located along the medial border of the foot. It belongs to the **first layer of the sole** and primarily serves to move the Great toe while providing essential structural support to the foot during weight-bearing activities.

> [!warning] Diagram Alert
> origin and insertion of the abductor hallucis muscle on the plantar aspect of the foot

#### Anatomical Attachments and Innervation

| Feature          | Description                                                                                                                                         |
| :--------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Origin**       | Medial tubercle of the tuberosity of the Calcaneum, flexor retinaculum, plantar aponeurosis (deep fascia), and the medial intermuscular septum. |
| **Insertion**    | Medial side of the base of the proximal phalanx of the great toe (often fusing with the medial tendon of the flexor hallucis brevis).               |
| **Nerve Supply** | Medial plantar nerve (S2, S3).                                                                                                                  |
| **Action**       | Abducts and flexes the great toe at the metatarsophalangeal joint; provides dynamic support to the [[Medial longitudinal arch]] of the foot.        |

#### Detailed Anatomical Relations

- **Superficial Relations:** The muscle lies superficially along the medial border of the foot, directly beneath the skin and the medial part of the plantar aponeurosis.
- **Deep Relations:** It covers the origin and proximal course of the plantar vessels and nerves as they enter the sole of the foot.
- **The Porta Pedis:** The muscular belly of the abductor hallucis, along with its relationship to the calcaneus, creates a critical anatomical space known as the Porta pedis. This opening allows the tibial nerve and posterior tibial vessels to transition into the medial and lateral plantar nerves and vessels of the sole.

#### Functional and Clinical Anatomy

- **Arch Support:** Along with the other intrinsic muscles of the foot, the abductor hallucis acts as a dynamic bowstring, actively maintaining the medial longitudinal arch during walking and standing.
- **Clinical Testing:** The muscle is tested clinically by asking the patient to abduct their great toe while the examiner applies a resisting force (lateral deviation) against the medial side of the proximal phalanx.
- **Surgical Relevance:** During the surgical decompression of tarsal tunnel syndrome, the porta pedis is often manually enlarged to relieve pressure on the neurovascular bundle passing deep to the abductor hallucis.
- **Medial Plantar Nerve Lesion:** A lesion or entrapment of the medial plantar nerve will result in the paralysis of the abductor hallucis, flexor digitorum brevis, and the first lumbrical, presenting with weakness in great toe abduction and sensory loss over the medial sole.

#### Mnemonic for the 1st Layer of the Sole

To remember the three muscles in the first (most superficial) layer of the sole from medial to lateral:

- **A**ll **F**or **A**ction
  - **A**bductor hallucis
  - **F**lexor digitorum brevis
  - **A**bductor digiti minimi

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
