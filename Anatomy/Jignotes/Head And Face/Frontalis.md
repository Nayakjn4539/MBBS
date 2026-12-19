---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1080
---
# Frontalis

### Frontalis Muscle (Frontal Belly of Occipitofrontalis)

The frontalis muscle is a flat, subcutaneous muscle located on the anterior aspect of the head. It represents the anterior portion of the occipitofrontalis muscle, which covers the superior dome of the skull. This muscle belongs to the group of facial muscles (muscles of facial expression) and is intimately blended with the scalp and facial skin. 

#### Origin and Insertion
A highly tested and unique anatomical feature of the frontalis muscle is that it has **no bony attachment**. 

| Anatomical Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the anterior margin of the epicranial aponeurosis (galea aponeurotica) superiorly. |
| **Insertion** | Blends inferiorly into the skin of the forehead and eyebrows, interlacing with adjacent muscles such as the corrugator supercilii and the orbicularis oculi. |

#### Innervation and Blood Supply
*   **Nerve Supply:** The frontalis is innervated by the temporal branch of the [[facial nerve]] (Cranial Nerve VII). 
*   **Arterial Supply:** The blood supply to this region is derived primarily from the supratrochlear and supraorbital branches of the ophthalmic artery, as well as the frontal branch of the superficial temporal artery.

#### Actions and Facial Expressions
As a muscle of facial expression, the frontalis is responsible for movements in the upper face that convey distinct emotions:
*   **Raising the Eyebrows:** Acting from its superior attachment, the frontalis elevates the eyebrows and the skin over the root of the nose.
*   **Wrinkling the Forehead:** It draws the scalp forwards, throwing the forehead skin into prominent transverse horizontal wrinkles.
*   **Emotional Expression:** The bilateral contraction of this muscle produces the classic facial expression of **surprise**, **terror**, or **horror**.

#### Clinical Anatomy and Testing
*   **Clinical Testing of CN VII:** The integrity of the temporal branch of the facial nerve is tested clinically by asking the patient to look upwards without moving their head. The physician observes for the presence of normal, symmetrical horizontal wrinkles on the forehead. 
*   **Facial Nerve Palsy (Bell's Palsy):** In an infranuclear lesion of the facial nerve (like Bell's palsy), there is an inability to raise the eyebrow or wrinkle the forehead on the ipsilateral (affected) side due to frontalis paralysis. 
*   **Scalp Fluid Accumulation:** Because the frontalis muscle lacks a bony attachment inferiorly, fluid, blood, or pus accumulating in the subaponeurotic space of the scalp can track downward and forward under the frontalis into the upper eyelids, leading to a "black eye" after head trauma.

> [!warning] Diagram Alert
> Anterior view of the face depicting the frontalis muscle blending with the orbicularis oculi and the distribution of the temporal branch of the facial nerve

**Mnemonic for Facial Nerve Branches:**
To remember the terminal branches of the facial nerve (which supply the frontalis), use the mnemonic:
* **T**en **Z**ebras **B**it **M**y **C**at 
(* **T**emporal -> supplies Frontalis, **Z**ygomatic, **B**uccal, **M**arginal mandibular, **C**ervical *).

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
