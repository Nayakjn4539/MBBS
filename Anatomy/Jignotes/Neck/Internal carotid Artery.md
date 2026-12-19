---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1132
---
# Internal carotid Artery

### Origin and Course
*   The internal carotid artery is one of the two terminal branches of the common carotid artery. 
*   It begins at the level of the upper border of the thyroid cartilage, which corresponds to the C3-C4 vertebral level. 
*   At its origin, the artery features a slight dilatation known as the carotid sinus, which acts as a baroreceptor to regulate blood pressure and receives rich innervation from the glossopharyngeal nerve. 
*   The adjacent carotid body, located near the bifurcation, functions as a chemoreceptor to detect changes in blood oxygen chemistry and is innervated by branches from both the glossopharyngeal and vagus nerves.
*   The artery ascends vertically through the neck enclosed within the [[carotid sheath]], accompanied laterally by the internal jugular vein and the vagus nerve. 
*   It travels anterior to the transverse processes of the upper three cervical vertebrae. 
*   The artery exits the neck and enters the cranial cavity by passing through the carotid canal located in the petrous part of the temporal bone. 

### Parts of the Internal Carotid Artery
The internal carotid artery is anatomically divided into four parts based on its regional course:
1.  **Cervical part:** Located in the neck; *it gives off absolutely no branches in this region*.
2.  **Petrous part:** Traverses the carotid canal within the petrous temporal bone, giving off caroticotympanic branches and the artery of the pterygoid canal.
3.  **Cavernous part:** Passes through the cavernous sinus.
4.  **Cerebral part:** The terminal segment located inside the cranial cavity.

### Relations of the Cervical Part
As the cervical part of the internal carotid artery ascends toward the base of the skull, it has a complex set of anatomical relations.
*   **Within the Carotid Sheath:** The internal jugular vein and the vagus nerve are situated lateral to the artery.
*   **Anterior / Superficial Relations:**
    *   In its lower course (within the carotid triangle), it is relatively superficial and is covered by the anterior border of the sternocleidomastoid muscle.
    *   The external carotid artery is initially located anteromedial to the internal carotid artery, but higher up, it curves backwards to lie superficial to it.
    *   Below the level of the posterior belly of the digastric muscle, it is crossed superficially by the hypoglossal nerve, the superior root of the ansa cervicalis, and the lingual and facial veins.
    *   At the level of the digastric muscle, it is crossed by the stylohyoid muscle, the occipital artery, and the posterior auricular artery.
    *   Above the digastric muscle, the artery is separated from the external carotid artery by the styloid process, the styloglossus and stylopharyngeus muscles, the glossopharyngeal nerve, the pharyngeal branch of the vagus nerve, and the deep part of the parotid gland.
*   **Posterior Relations:**
    *   The artery rests posteriorly on the longus capitis muscle.
    *   The superior cervical sympathetic ganglion is wedged directly between the longus capitis muscle and the posterior aspect of the internal carotid artery.
    *   The superior laryngeal nerve crosses obliquely behind the artery.
*   **Medial Relations:**
    *   The pharyngeal wall lies medial to the artery. 
    *   It is separated from the ascending pharyngeal artery and the superior laryngeal nerve by intervening fat and pharyngeal veins.
*   **At the Base of the Skull:**
    *   Just before entering the skull, cranial nerves IX (glossopharyngeal), X (vagus), XI (accessory), and XII (hypoglossal) lie positioned between the internal carotid artery and the internal jugular vein.

### Summary of Regional Relations

| Aspect | Associated Anatomical Structures |
| :--- | :--- |
| **Anterior / Superficial** | Sternocleidomastoid, external carotid artery, posterior belly of digastric, stylohyoid, styloid process, stylopharyngeus, styloglossus, parotid gland, hypoglossal nerve, superior root of ansa cervicalis, lingual/facial veins, occipital/posterior auricular arteries |
| **Posterior** | Longus capitis, superior cervical sympathetic ganglion, superior laryngeal nerve, prevertebral fascia |
| **Medial** | Pharyngeal wall, ascending pharyngeal artery (separated by fat) |
| **Lateral** | Internal jugular vein, vagus nerve, temporomandibular joint (at the skull base) |

> [!warning] Diagram Alert
> diagram showing the course of the internal carotid artery in the neck, its relations to the external carotid artery, the styloid apparatus, and the structures within the carotid sheath

### Clinical Anatomy
*   **Surgical Identification:** Because the cervical part of the internal carotid artery provides zero branches in the neck, surgeons reliably use this feature to distinguish it from the external carotid artery. This is critical during trauma surgeries where the external carotid artery might require ligation to control haemorrhage from a penetrating neck injury.
*   **Carotid Sinus Hypersensitivity:** External pressure on the dilated proximal portion of the internal carotid artery can stimulate the baroreceptors excessively, leading to reflex bradycardia, hypotension, and fainting (syncope). 

### Mnemonics

**Parts of the Internal Carotid Artery:**
*   **C**razy **P**eople **C**annot **C**oncentrate
    *   **C**ervical
    *   **P**etrous
    *   **C**avernous
    *   **C**erebral

**Branches of the ICA in the Neck:**
*   *The ICA is an "Introvert" in the neck—it doesn't branch out or talk to anyone until it gets home (inside the skull).*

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
