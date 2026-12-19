---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 370
---

# Levator Scapulae

The **levator scapulae** is a slender, superficial muscle of the back and neck that connects the upper limb (via the shoulder girdle) to the vertebral column. It is an essential muscle for the movement and dynamic stabilization of the [[scapula]]. 

> [!warning] Diagram Alert
> Posterior view of the neck and upper back showing the origin, insertion, and muscle belly of the levator scapulae in relation to the trapezius and rhomboid muscles

#### Attachments

The muscle descends diagonally from the upper cervical spine to attach to the medial border of the scapula. 

| Muscle | Origin | Insertion |
| :--- | :--- | :--- |
| **Levator Scapulae** | • Transverse processes of the atlas (C1) and axis (C2) vertebrae<br>• Posterior tubercles of the transverse processes of the C3 and C4 vertebrae | • Superior angle of scapula<br>• Upper part of the medial border of scapula (extending down to the triangular smooth surface at the medial end of the spine of scapula) |

*Mnemonic for Origin:* **"1, 2, 3, 4, Levator's Out The Door"** (Originates from the C1–C4 transverse processes).

#### Nerve Supply
The levator scapulae receives motor innervation from two primary sources:
*   Direct branches from the ventral rami of the **third and fourth cervical nerves** (C3, C4).
*   A branch from the **dorsal scapular nerve** (C5 root of the brachial plexus).

#### Blood Supply
*   **Dorsal scapular artery** (the deep branch of the transverse cervical artery), which descends along the medial border of the scapula.

#### Actions
*   **Elevation:** It acts to elevate the scapula (e.g., during a shrugging motion of the shoulders).
*   **Stabilization:** It steadies and stabilizes the scapula against the chest wall during various movements of the arm.

#### Anatomical Relations
*   **Superficial/Posterior:** The upper portion of the muscle is covered by the [[sternocleidomastoid]] muscle, while the lower portion is situated deep to the trapezius.
*   **Regional Anatomy:** The levator scapulae forms a significant portion of the floor of the **posterior triangle of neck**. 
*   **Deep/Anterior:** The dorsal scapular nerve (which continues down to supply the rhomboid major and rhomboid minor) and its accompanying blood vessels course deep to the levator scapulae.

#### Anatomical Variations
*   The levator scapulae varies considerably in its vertebral attachments and the extent to which its muscle fibers separate into distinct tendinous slips.
*   **Accessory attachments** may occasionally occur on the following structures:
    *   Mastoid process
    *   [[Occipital bone]]
    *   First or second rib
    *   Scalene muscles
    *   Trapezius
    *   [[Serratus anterior]]

#### Clinical Anatomy
*   **Neurological Testing:** The motor function of the levator scapulae (along with the rhomboid major and rhomboid minor) can be used clinically to assess the integrity and functional status of the anterior rami of spinal nerves **C3 to C5**. 
*   **Surgical Landmarks:** Its discrete tendinous slips in the upper cervical region make it a notable landmark during surgical neck dissections, separating the deep prevertebral structures from the more superficial posterior neck musculature.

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
