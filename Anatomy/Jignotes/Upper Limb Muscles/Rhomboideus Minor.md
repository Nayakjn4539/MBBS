---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 371
---

# Rhomboideus Minor

The rhomboideus minor (or rhomboid minor) is a small, skeletal muscle of the back that belongs to the group of muscles connecting the upper limb to the vertebral column. It lies deep to the trapezius and is situated superior to the rhomboid major. 

> [!warning] Diagram Alert
> Posterior view of the upper back showing the origin and insertion of the Rhomboid Minor and Major muscles connecting the vertebral column to the scapula

#### Attachments
The rhomboideus minor is a cylindrical muscle that acts as an important stabilizer of the shoulder girdle. 

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the lower part of the [[ligamentum nuchae]] and the spines of the C7 vertebra and T1 vertebra. |
| **Insertion** | Inserts into the base of the triangular area at the root of the spine of the scapula. |

#### Nerve and Blood Supply
*   **Nerve Supply:** It is innervated by the dorsal scapular nerve, which has a root value of C5. 
*   **Blood Supply:** The muscle is supplied by the accompanying blood vessels of the nerve, primarily the deep branch of the transverse cervical artery (often referred to as the dorsal scapular artery) which courses along the medial border of the [[scapula]].

#### Actions
*   **Retraction:** Along with the rhomboid major and the middle fibers of the trapezius, it acts to retract the scapula (pulls it medially towards the vertebral column).
*   **Elevation:** It helps to pull the scapula medially and upwards.
*   **Stabilization:** It braces the shoulder back and anchors the scapula against the [[thoracic wall]] during movements of the upper limb.

#### Anatomical Variations
There is recognized variability in the vertebral and scapular attachments of the rhomboid muscles. 
*   **Rhomboid occipitalis:** In some individuals, a muscular slip may extend from the upper border of the rhomboid minor all the way up to attach to the [[occipital bone]] of the skull. 

#### Clinical Anatomy
*   **Muscle Testing:** The rhomboid muscles (minor and major together) are tested clinically by asking the patient to place their hands on their hips and push their elbows backwards against resistance. The physician can then palpate the contracting muscles along the medial border of the scapula.
*   **Weakness/Paralysis:** Injury to the dorsal scapular nerve can lead to weakness in scapular retraction, resulting in a mild lateral displacement of the scapula due to the unopposed action of the [[serratus anterior]].

> **Mnemonic:** 
> To remember the position of the rhomboids relative to one another, remember: **"The Minor is riding on the Major's shoulders."** The rhomboid minor is situated superiorly (above) the larger rhomboid major.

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
