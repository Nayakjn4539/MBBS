---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1085
---
# Zygomaticus Minor

### Zygomaticus Minor Muscle

> [!warning] Diagram Alert
> Anterior view of the face showing the facial muscles around the mouth highlighting the zygomaticus minor

**Classification and Topography**
* The zygomaticus minor is a subcutaneous muscle of the face.
* It belongs to the oral group of the **muscles of facial expression** (muscles around the mouth).
* It is situated medial and superior to the larger zygomaticus major muscle. 

**Origin and Insertion**

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the lateral surface of the [[Zygomatic bone]], specifically located just below the zygomaticofacial foramen. It lies medial to the origin of the zygomaticus major. |
| **Insertion** | The muscle fibers course downward and medially to insert into the muscular substance of the Upper lip, blending with adjacent muscles such as the levator labii superioris and the orbicularis oris. |

**Nerve Supply and Blood Supply**

| Feature | Description |
| :--- | :--- |
| **Nerve Supply** | Innervated by the zygomatic and buccal branches of the [[Facial nerve]] (Cranial Nerve VII). |
| **Blood Supply** | Primarily receives arterial blood from the superior labial branch of the Facial artery. |

**Actions**
* **Elevation:** Its primary function is to draw the upper lip backward, upward, and outward. 
* **Facial Expression:** It aids in elevating the upper lip to expose the maxillary teeth. Depending on its synergy with other facial muscles, it assists in producing expressions of smiling, smugness, or sadness. 
* **Nasolabial Furrow:** Contraction deepens and elevates the nasolabial furrow.

**Clinical Anatomy**
* **Facial Nerve Lesions:** Because the zygomaticus minor is supplied by the facial nerve, conditions like **Bell's palsy** (infranuclear lesion of CN VII) will lead to unilateral paralysis of the muscle. 
* **Clinical Presentation:** Paralysis results in the drooping of the upper lip on the affected side and a flattening of the nasolabial fold. The patient will demonstrate an asymmetric smile.
* **Testing the Muscle:** The function of the zygomaticus minor (along with the major) is clinically tested by asking the patient to smile broadly or show their upper teeth.

**Mnemonic**
To easily remember the five terminal branches of the facial nerve (which emerge from the parotid gland to supply muscles like the zygomaticus minor), remember: 
***T*en *Z*ebras *B*it *M*y *C*at**
* **T**emporal
* **Z**ygomatic *(supplies the zygomaticus minor)*
* **B**uccal *(supplies muscles of the upper lip)*
* **M**arginal mandibular
* **C**ervical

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
