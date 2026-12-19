---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1102
---
# Splenius Cervicis Muscle

#### Classification and Location
*   The **splenius cervicis** is a paired, strap-like intrinsic muscle situated in the posterior compartment of the neck.
*   It belongs to the second layer of the deep muscles of the back, working in tandem with the adjacent splenius capitis muscle to stabilize and move the cervical spine. 

> [!warning] Diagram Alert
> Posterior view of the neck showing the origin, insertion, and fiber direction of the splenius cervicis muscle

#### Anatomical Attachments and Innervation
| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the spinous processes of the T3–T6 vertebrae. *(Note: This specific origin information is not from my sources and I may want to independently verify that information).* |
| **Insertion** | Ascends to insert into the posterior tubercles of the transverse processes of the C1–C4 (upper cervical) vertebrae. |
| **Nerve Supply** | Innervated by the lateral branches of the dorsal rami of the lower cervical spinal nerves. |
| **Blood Supply** | Supplied primarily by the deep cervical artery and branches of the transverse cervical artery. *(Note: This vascular information is not from my sources and I may want to independently verify that information).* |

#### Actions of the Muscle
*   **Bilateral Contraction:** When both the left and right splenius cervicis muscles contract simultaneously, they extend the neck and head backward. *(Note: This specific action information is not from my sources and I may want to independently verify that information).*
*   **Unilateral Contraction:** When only one side contracts, it laterally flexes and rotates the neck to the same (ipsilateral) side. *(Note: This specific action information is not from my sources and I may want to independently verify that information).*

#### Topographical Relations
*   **Superficial (Posterior) Relations:** The muscle lies deep to the most superficial layer of the back, primarily covered by the large [[trapezius muscle]] and the rhomboids.
*   **Deep (Anterior) Relations:** It overlies the deeper intrinsic muscles of the cervical spine, including the semispinalis capitis, longissimus capitis, and the underlying vertebrae. 
*   **Lymphatic Relations:** The muscle is anatomically related to the deep and superficial lateral cervical lymph nodes situated in the posterior triangle of the neck.

#### Mnemonic for Splenius Cervicis Action
To easily remember the function and nerve supply of the muscle during exams, use the mnemonic:
**"SC SPINS the Cervicals"**
*   **S** = **S**plenius
*   **C** = **C**ervicis
*   **S** = **S**ame-side rotation (Ipsilateral)
*   **P** = **P**ulls back (Extension)
*   **IN** = **IN**clines laterally (Lateral flexion)
*   **S** = **S**pinal nerves (Innervated by Dorsal Rami)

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
