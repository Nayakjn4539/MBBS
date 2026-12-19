---
status: pending
tags: []
subject: Anesthesia
topic: Regional Anesthesia
up: 147
---

# Face Blocks

# Face Blocks in Regional Anesthesia

Face blocks are primarily divided into two main categories based on the neurological target: the **Trigeminal Nerve (Cranial Nerve V)** for sensory blockade and the **Facial Nerve (Cranial Nerve VII)** for motor blockade (akinesia). Understanding the distinct anatomical distributions and indications for these blocks is crucial for facial surgeries, ophthalmic procedures, and chronic pain management.

## 1. Trigeminal Nerve Blocks (Sensory)

The face receives its primary sensory innervation from the trigeminal nerve. Blocking this nerve or its branches is highly effective for localized facial surgeries, trigeminal neuralgia, and intractable facial cancer pain. 

### Gasserian Ganglion Block
The Gasserian (trigeminal) ganglion is a crescent-shaped sensory ganglion located in Meckel's cave. 
*   **Procedure:** Fluoroscopic guidance is strictly mandatory. A 22-gauge needle is inserted about 3 cm lateral to the angle of the mouth, passing between the mandibular ramus and the maxilla, lateral to the pterygoid process, to enter the cranium through the *foramen ovale*. 
*   **Complications:** Intravascular injection, subarachnoid injection, Horner syndrome, and motor block of the muscles of mastication. 

### Branches of the Trigeminal Nerve
The trigeminal nerve splits into three major divisions. Blockade can be targeted at the main divisions or their smaller terminal branches.

**Mnemonic to remember the three main divisions:** ***O***h ***M***y ***M***andible! 
(*O*phthalmic, *M*axillary, *M*andibular)

| Trigeminal Division | Exit Point | Branches and Areas Supplied |
| --- | --- | --- |
| **Ophthalmic (V1)** | Superior Orbital Fissure | <ul><li><b>Frontal nerve:</b> Forehead and eyebrows</li><li><b>Lacrimal nerve:</b> Upper eyelid</li><li><b>Nasociliary nerve:</b> Anterior part of the nose</li></ul><br>*Note: The ophthalmic division itself is rarely blocked to avoid denervation-related keratitis; instead, terminal branches like the supraorbital nerve are targeted.* |
| **Maxillary (V2)** | Infraorbital Foramen | <ul><li><b>Infraorbital nerve:</b> Lower eyelid, upper lip, lateral part of the nose, and nasal septum</li><li><b>Sphenopalatine ganglion:</b> Posterior two-thirds of the septum and lateral wall</li></ul><br>*Note: The sphenopalatine ganglion can be blocked transmucosally via the nose for chronic nasal pain, cluster headaches, or Sluder neuralgia.* |
| **Mandibular (V3)** | Mental Foramen | <ul><li><b>Lingual nerve:</b> Anterior two-thirds of the tongue</li><li><b>Inferior alveolar nerve:</b> Lower teeth and gums</li><li><b>Mental nerve:</b> Lower lip and chin</li></ul><br>*Note: Lingual and inferior alveolar nerves can be blocked intraorally near the pterygomandibular plica.* |

### Specific Terminal Nerve Blocks
*   **Supraorbital Nerve Block:** The nerve is located at the supraorbital notch (on the supraorbital ridge above the pupil). Blocking it provides anesthesia to the forehead.
*   **Infraorbital Nerve Block:** Located approximately 1 cm below the orbit. The needle is inserted 2 cm lateral to the nasal ala and directed superiorly and posteriorly. 
*   **Mental Nerve Block:** The terminal portion of the inferior alveolar nerve is blocked as it emerges from the mental foramen, located at the mid-mandible just beneath the corner of the mouth.

---

## 2. Facial Nerve Blocks (Motor)

While the trigeminal nerve handles sensation, the facial nerve controls the muscles of facial expression. 

### Indications
Facial nerve blocks are primarily performed to provide **akinesia** (motor block). 
*   **Ophthalmic Surgery:** The most common indication is to prevent squinting (blepharospasm) of the eyelids caused by the orbicularis oculi muscle. This allows the safe placement of a lid speculum and provides a quiet surgical field, which is especially critical during delicate procedures like corneal transplantation.
*   **Other Uses:** Relieving spastic contractions of facial muscles or treating herpes zoster involving the facial nerve.

### Common Techniques for Ophthalmic Akinesia
To avoid intraoperative blinking, several injection techniques target the facial nerve branches supplying the eye.

**Mnemonic to remember Facial Nerve Block Techniques for the eye:** ***VAN*** blocks the blink!
*   **V**an Lint technique
*   **A**tkinson technique
*   **N**adbath technique (See warning below)
*   *Also includes the O'Brien technique.*

*Explanation of Technique Selection:* Extraconal (peribulbar) blocks use a larger volume of local anesthetic which naturally diffuses to block the anterior branches of the facial nerve, preventing eyelid squeezing. However, if a targeted intraconal (retrobulbar) block is performed, a dedicated facial nerve block (like Van Lint or Atkinson) must be added to achieve eyelid akinesia.

### The Danger of the Nadbath Technique
*   **Mechanism:** The Nadbath technique blocks the main trunk of the facial nerve as it exits the stylomastoid foramen, located under the external auditory canal. 
*   **Why it is NOT recommended:** The stylomastoid foramen is in very close anatomical proximity to the vagus (CN X) and glossopharyngeal (CN IX) nerves. Unintentional blockade of these nerves can lead to severe, life-threatening complications including **vocal cord paralysis, laryngospasm, dysphagia, and respiratory distress**. 

### Complications of Facial Nerve Blocks
*   **Subcutaneous Hemorrhage:** The most frequent complication across all standard facial nerve blocks (Van Lint, Atkinson, O'Brien) due to the rich vascularity of the face. 
*   **Intravascular Injection:** Must be avoided with careful aspiration, given the proximity to the carotid artery and internal jugular vein (especially during blocks closer to the mastoid/styloid processes).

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
