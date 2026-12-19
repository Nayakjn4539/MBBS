---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1119
---
# Scalenus Medius

### Scalenus Medius Muscle

The **scalenus medius** is the largest and longest of the three scalene muscles located in the paravertebral region of the neck. It is a critical anatomical landmark due to its intimate relationship with the neurovascular structures supplying the upper limb.

#### Origin and Insertion
*   **Origin:** It arises from the posterior tubercles of the transverse processes of the lower six [[cervical vertebrae]] (C2–C7). Occasionally, it may also take an attachment from the atlas (C1).
*   **Insertion:** The muscle fibers pass anteroinferiorly to insert onto the superior surface of the **first rib**. The insertion site lies specifically *behind* the groove for the subclavian artery.

#### Nerve Supply and Actions
| Feature | Description |
| :--- | :--- |
| **Nerve Supply** | Ventral rami of cervical spinal nerves (C3–C8). |
| **Primary Actions** | **1.** Lateral flexion of the cervical spine (neck) to the same side.<br>**2.** Elevation of the first rib during forced inspiration (acting as an accessory muscle of respiration).<br>**3.** Works synergistically with other muscles to stabilize the neck. |

#### Important Anatomical Relations
The scalenus medius serves as a key topographical landmark in the neck and forms the muscular floor of the posterior triangle of neck.
*   **Anterior Relations:** The muscle lies posterior to the scalenus anterior. The critical gap between the scalenus anterior and scalenus medius transmits the roots of the brachial plexus and the third part of the subclavian artery. 
*   **Posterior Relations:** It is positioned anterior to the scalenus posterior and the levator scapulae muscles.
*   **Apex of the Pleura:** The medial border of the muscle relates to the cervical pleura. A degenerated part of the scalenus medius forms the suprapleural membrane (also known as Sibson's fascia), which provides apical support to the pleural cavity.

> [!warning] Diagram Alert
> lateral view of the neck showing the scalenus anterior, scalenus medius, and the brachial plexus and subclavian artery passing between them

#### Clinical Anatomy
*   **Thoracic Outlet Syndrome / Scalene Syndrome:** Hypertrophy or spasm of the scalene muscles (anterior and medius) can compress the structures passing between them. This compression typically affects the lower trunk of the brachial plexus and the subclavian artery, leading to neurological symptoms (tingling, numbness, and weakness in the hand) and vascular insufficiency in the upper limb.
*   **Cervical Rib Compression:** If a cervical rib is present, it often attaches to the C7 vertebra and the first rib, passing through or closely relating to the scalenus medius, further narrowing the space and worsening the compression of neurovascular bundles.

***

**Mnemonic to remember the structures passing between Scalenus Anterior and Scalenus Medius:**
**B**etween **S**calenes, pass the **B.S.**
*   **B** = **B**rachial plexus
*   **S** = **S**ubclavian artery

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
