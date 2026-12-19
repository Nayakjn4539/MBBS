---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1118
---
# Scalenus Posterior

The **scalenus posterior** is the deepest and most posteriorly situated muscle among the three scalene muscles (anterior, medius, and posterior) of the neck. It is located in the paravertebral region and forms part of the muscular floor of the posterior triangle of the neck. It lies immediately deep (posterior) to the scalenus medius muscle.

#### Anatomical Attachments

*   **Origin:** It arises from the posterior tubercles of the transverse processes of the lower [[cervical vertebrae]] (specifically **C4, C5, and C6**).
*   **Insertion:** The muscle fibers pass downwards and laterally to insert into the outer surface of the [[second rib]]. The insertion site is situated just behind the attachment tubercle for the [[serratus anterior]] muscle.

> [!warning] Diagram Alert
> lateral view of the cervical spine and upper ribs showing the origins and insertions of the scalene muscles with focus on scalenus posterior attaching to the second rib

#### Nerve Supply

The scalenus posterior is innervated by the **ventral rami** of the lower cervical spinal nerves, specifically **C6, C7, and C8**.

#### Actions

1.  **Lateral Flexion:** Contracting unilaterally, it brings about lateral flexion of the cervical spine to the same side.
2.  **Elevation of Ribs:** Acting from above, it elevates the second rib, thereby assisting as an accessory muscle of inspiration during deep breathing.
3.  **Stabilization:** Acting bilaterally, it helps stabilize the neck along with the other prevertebral and paravertebral muscles.

#### Summary Table of Scalenus Posterior

| Feature | Anatomical Detail |
| :--- | :--- |
| **Origin** | Posterior tubercles of transverse processes of C4, C5, and C6 |
| **Insertion** | Outer surface of the 2nd rib (posterior to serratus anterior tubercle) |
| **Nerve Supply** | Ventral rami of cervical spinal nerves C6–C8 |
| **Action** | Lateral flexion of cervical spine; elevates the 2nd rib; stabilizes the neck |

#### Easy Mnemonic to Remember the Numbers!
To remember the sequence of cervical transverse processes, nerve roots, and rib insertion for the Scalenus Posterior, remember the countdown: **4, 5, 6 — 6, 7, 8 — 2**
*   **Origin:** C**4, 5, 6**
*   **Nerves:** C**6, 7, 8**
*   **Insertion:** Rib **2**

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
