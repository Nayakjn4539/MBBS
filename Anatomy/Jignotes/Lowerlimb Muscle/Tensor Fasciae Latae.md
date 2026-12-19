---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 879
---

# Tensor Fasciae Latae

> [!warning] Diagram Alert
> anatomical drawing showing the origin belly and insertion of the tensor fasciae latae muscle into the iliotibial tract

### Overview
The **Tensor Fasciae Latae** is a short, thick muscle situated at the upper lateral corner of the anterior thigh. Although it is located on the lateral aspect of the thigh, it is functionally, embryologically, and neurologically grouped with the muscles of the gluteal region.

### Attachments
| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the anterior part of the outer lip of the iliac crest, specifically between the anterior superior iliac spine (ASIS) and the tubercle of the crest. |
| **Insertion** | The muscle fibers run downwards and backwards to insert into the [[iliotibial tract]] (a thickened, strong band of the [[fascia lata]]). This tract subsequently descends to attach to the lateral condyle of the tibia. |

### Nerve Supply
* **Nerve:** superior gluteal nerve.
* **Root Value:** L4, L5, S1.
* *Note:* The superior gluteal nerve also supplies the gluteus medius and gluteus minimus muscles.

### Actions
1. **Stabilization:** By tensing the fascia lata and the iliotibial tract, it helps to steady and **stabilize the knee in extension** against gravity, making it essential during standing, walking, and running.
2. **Hip Movements:** Working synergistically with other muscles, it acts on the hip joint to assist in:
   * **Abduction** of the thigh.
   * **Medial rotation** of the thigh.
   * **Flexion** of the thigh.

### Anatomical Relations
* The muscle belly is completely enclosed between two layers (superficial and deep laminae) of the deep fascia of the thigh (fascia lata).
* It lies superficially in the upper lateral part of the thigh, situated anterior to the gluteus medius and gluteus minimus muscles.

### Clinical Anatomy
* **Iliotibial Band Syndrome / Contracture:** Excessive friction, tightness, or contracture of the iliotibial band (where the tensor fasciae latae inserts) can lead to lateral knee pain or hip dysfunction. It alters the joint dynamics, presenting abnormally restricted ranges of motion at the hip and knee joints.
* **Superior Gluteal Nerve Injury:** Lesions to the superior gluteal nerve paralyze the tensor fasciae latae along with the gluteus medius and minimus. This leads to a reduced ability to abduct the thigh and causes a positive Trendelenburg sign (an excessive pelvic drop on the unsupported swing leg side during walking).

### Mnemonic
To easily remember the three muscles innervated by the Superior Gluteal Nerve (L4, L5, S1):
**"Super Glutes Mediate Miniature Tensions"**
* **Super Glutes** = Superior Gluteal nerve
* **Mediate** = Gluteus *Medius*
* **Miniature** = Gluteus *Minimus*
* **Tensions** = *Tensor* fasciae latae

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
