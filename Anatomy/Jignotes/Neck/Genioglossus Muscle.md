---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1110
---
# Genioglossus Muscle

The genioglossus is a fan-shaped, paired, and bulky muscle that constitutes the primary muscle mass of the tongue. It belongs to the group of Extrinsic muscles of the tongue and is widely recognized as the "safety muscle" or "life-saving muscle" of the body. 

#### Embryological Origin
The genioglossus, like most muscles of the tongue, develops from the myotomes of the **occipital somites**. 

#### Anatomical Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the upper genial tubercle (mental spine) on the inner surface of the symphysis menti of the [[Mandible]]. |
| **Insertion** | The muscle fibers fan out widely: <br>• *Upper & Middle fibers*: Insert along the entire length of the Dorsum of the tongue (up to the tip).<br>• *Lower fibers*: Insert into the body of the [[Hyoid bone]]. |
| **Nerve Supply** | Exclusively innervated by the [[Hypoglossal nerve]] (Cranial Nerve XII). |
| **Primary Actions** | • **Protrusion:** Pulls the tongue forward (it is the *only* muscle of the tongue capable of protruding it). <br>• **Depression:** Makes the dorsal surface of the tongue concave/depressed in the center. |

> [!warning] Diagram Alert
> Sagittal section of the oral cavity and lower jaw demonstrating the fan-shaped origin of the genioglossus muscle from the mandible and its wide insertion into the tongue and hyoid bone

#### Anatomical Relations
*   **Superficial (Lateral):** The genioglossus lies deep to the hyoglossus muscle, sublingual salivary gland, submandibular duct, and the lingual nerve.
*   **Deep (Medial):** It is closely related to its contralateral counterpart (the genioglossus muscle of the opposite side), separated only by a thin midline fibrous septum. 
*   **Inferior:** It lies immediately superior to the geniohyoid muscle.

#### Clinical Anatomy and Applied Aspects

*   **The "Safety Muscle" / Life-Saving Muscle:** 
    The tonic contraction of the genioglossus keeps the tongue pulled forward. In an unconscious or deeply anesthetized patient, the muscle relaxes, which can cause the tongue to fall back (posteriorly) and block the oropharyngeal airway. This life-threatening airway obstruction is clinically managed by placing the patient in the recovery/lateral position, or by manually pulling the jaw forward to mechanically keep the tongue out of the airway.
*   **Testing the Hypoglossal Nerve (CN XII):** 
    Clinical testing of the hypoglossal nerve is performed by asking the patient to "stick their tongue out" (protrude the tongue). 
*   **Hypoglossal Nerve Paralysis:** 
    If there is a unilateral lesion of the hypoglossal nerve, the protruded tongue will **deviate towards the paralyzed (affected) side**. This occurs due to the unopposed protruding action of the intact contralateral genioglossus muscle pushing the tongue across the midline. This deviation is typically accompanied by ipsilateral tongue atrophy and fasciculations.

***

**Mnemonic to remember action and pathology:**
*   **G**enioglossus **G**oes **O**ut (it is the only muscle that *protrudes* the tongue).
*   For cranial nerve XII lesions: **"Lick your wounds"** – When the patient sticks their tongue out, the tip points *towards* the side of the injured nerve.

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
