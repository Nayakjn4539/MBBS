---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1129
---
# Thyrocervical Trunk

The thyrocervical trunk is a short, thick arterial branch in the root of the neck that arises from the front of the first part of the subclavian artery. It originates just medial to the scalenus anterior muscle and almost immediately divides into its terminal branches.

#### Branches of the Thyrocervical Trunk
The trunk typically gives off three main branches that supply the viscera of the neck, the lower neck muscles, and the scapular region. 

**Mnemonic to remember the branches:**
Think of the word **SIT** to remember the branches of the thyrocervical trunk!
*   **S** – **S**uprascapular artery
*   **I** – **I**nferior thyroid artery
*   **T** – **T**ransverse cervical artery

| Branch | Course and Relations | Distribution |
| :--- | :--- | :--- |
| **Inferior thyroid artery** | Ascends vertically, then turns medially to pass *behind* the carotid sheath and the middle cervical sympathetic ganglion, but *in front* of the vertebral vessels. At the base of the gland, it crosses the recurrent laryngeal nerve. | Supplies the lower pole of the thyroid gland, the parathyroid glands, and gives branches to the cervical parts of the trachea and esophagus. |
| **Transverse cervical artery** | Passes laterally and backward across the anterior surface of the scalenus anterior muscle and the phrenic nerve. It lies in the lower part of the posterior triangle of the neck. | Divides into a superficial branch (supplying the trapezius and adjacent lymph nodes) and a deep branch (dorsal scapular artery) supplying the rhomboids and levator scapulae. |
| **Suprascapular artery** | Passes inferolaterally, running just above and parallel to the clavicle. It crosses anterior to the third part of the subclavian artery and the cords of the brachial plexus. | Supplies the supraspinatus and infraspinatus muscles on the posterior aspect of the scapula and participates in the scapular anastomosis. |

#### Anatomical and Clinical Significance

*   **Thyroid Surgery (Thyroidectomy):** The relationship of the inferior thyroid artery to the recurrent laryngeal nerve is of supreme surgical importance. Near the lower pole of the thyroid gland, the nerve and artery are intimately related. To prevent vocal cord paralysis, the main stem of the inferior thyroid artery is *not* ligated; instead, its small glandular branches are ligated individually close to the capsule of the gland. This also preserves the blood supply to the parathyroid glands.
*   **Collateral Circulation:** Both the suprascapular artery and the transverse cervical artery play a crucial role in establishing collateral circulation around the shoulder joint. They anastomose with branches of the third part of the axillary artery (such as the subscapular and circumflex scapular arteries), ensuring blood flow to the upper limb if the subclavian or axillary arteries are proximally occluded.

> [!warning] Diagram Alert
> origin and branches of the thyrocervical trunk from the first part of the subclavian artery, highlighting its relation to the scalenus anterior muscle, the thyroid gland, and the recurrent laryngeal nerve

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
