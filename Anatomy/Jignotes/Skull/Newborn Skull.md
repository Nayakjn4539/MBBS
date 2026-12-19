---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1038
---
# Newborn Skull

### Dimensions and Proportions
The newborn skull exhibits striking proportional differences compared to an adult skull, primarily due to the precocious growth of the brain and the underdevelopment of the facial region. 
*   **Facial-to-Cranial Ratio:** In the neonate, the facial skeleton is extremely small, constituting only about 1/7th to 1/8th of the [[calvaria]]. In an adult, this ratio becomes approximately 1:2.
*   **Reasons for a small facial skeleton:** The smallness of the neonatal face is attributed to rudimentary maxillae and mandibles, the non-eruption of teeth, and the fact that the paranasal air sinuses (especially the maxillary sinus) and nasal cavities are very small or completely absent. 

### Structural Peculiarities of Neonatal Skull Bones
*   **Unilaminar Structure:** The bones of the cranial vault are smooth, unilaminar (composed of a single table of compact bone), and lack the spongy diploë. The inner and outer tables, along with intervening diploë, only begin to differentiate by the fourth year of age.
*   **Prominent Eminences:** The frontal and parietal tuberosities (eminences) are highly prominent. When viewed from the front, the greatest width of the skull is measured between the parietal tuberosities.
*   **Absent Features:** The glabella, superciliary arches, and mastoid process are not yet developed.

### The Temporal Bone at Birth
The temporal bone presents several critical anatomical and clinical features in the newborn:
*   **Adult-sized Structures:** The internal ear, tympanic cavity, mastoid antrum, and the three ear ossicles (malleus, incus, and stapes) are already of adult size at birth.
*   **Absent Mastoid Process:** The mastoid process is completely absent and only begins to appear during the second year of life. 
*   **Exposed Stylomastoid Foramen:** Because the mastoid process is flat and absent, the stylomastoid foramen opens directly onto the lateral surface of the skull rather than on the inferior aspect.
*   **Tympanic Ring:** The tympanic part is merely an incomplete ring of bone, making the external acoustic meatus short and straight, with its bony part remaining unossified as a fibrocartilaginous plate.
*   **[[Tympanic Membrane]]:** Due to the lack of the mastoid process, the tympanic membrane faces much more downwards than laterally.

### Ossification Status
At birth, ossification is incomplete, and several major bones exist as separate elements united by fibrous tissue or cartilage:
*   **Frontal Bone:** Exists in two separate halves, divided by the metopic suture.
*   **Mandible:** Exists in two halves joined at the symphysis menti.
*   **Occipital Bone:** Consists of four distinct parts (one squamous, two condylar/lateral, and one basilar).
*   **Temporal Bone:** The tympanic, squamous, and petromastoid parts are largely separate.

> [!warning] Diagram Alert
> Lateral and superior views of the neonatal skull highlighting the six fontanelles, prominent parietal eminences, and the exposed stylomastoid foramen

### Fontanelles
Fontanelles are unossified, membrane-filled gaps situated at the angles of the parietal bones where the skull sutures intersect. 

**Functions of Fontanelles:**
1.  Permit the overriding of skull bones (moulding) during vaginal delivery to decrease the size of the fetal head.
2.  Allow for the rapid postnatal growth of the brain.

There are **six fontanelles** in the neonatal skull: two unpaired median fontanelles and two pairs of lateral fontanelles.

| Fontanelle | Location / Intersection | Shape & Size | Time of Closure |
| :--- | :--- | :--- | :--- |
| **Anterior** | Junction of sagittal, coronal, and frontal (metopic) sutures (Bregma) | Rhomboid (Diamond-shaped); Largest (~4 cm AP x 2.5 cm transverse) | 18 to 24 months |
| **Posterior** | Junction of sagittal and lambdoid sutures (Lambda) | Triangular; Small | By birth to 2–3 months |
| **Sphenoidal (Anterolateral)** | Sphenoidal angle of the parietal bone (Pterion) | Irregular; Small | Shortly after birth (~6 months) |
| **Mastoid (Posterolateral)** | Mastoid angle of the parietal bone (Asterion) | Irregular; Small | Late first year (~12-18 months) |

> **Mnemonic for Fontanelle Closure:** 
> **P**osterior closes **P**romptly (2-3 months).
> **A**nterior remains **A**while (18-24 months).

### Clinical Anatomy
*   **Facial Nerve Palsy in Newborns:** Because the mastoid process is absent at birth, the stylomastoid foramen is superficially exposed on the lateral side of the skull. Forceps used during a difficult vaginal delivery can easily compress the [[facial nerve]] here, leading to unilateral paralysis of the muscles of facial expression (e.g., buccinator), which causes severe difficulty in suckling.
*   **Clinical Assessment using the Anterior Fontanelle:** The anterior fontanelle serves as a critical clinical window in infants:
    *   *Depressed fontanelle:* Indicates severe dehydration.
    *   *Bulging fontanelle:* Indicates raised intracranial pressure (e.g., meningitis, hydrocephalus).
*   **Caput Succedaneum:** A localized, soft edematous swelling of the scalp tissues over the presenting part of the fetal head during vertex delivery. It is caused by the rupture of capillaries due to prolonged pressure and usually resolves spontaneously within a few days postnatally.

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
