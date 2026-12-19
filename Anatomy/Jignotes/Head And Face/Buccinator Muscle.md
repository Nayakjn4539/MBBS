---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1083
---
# Buccinator Muscle

The buccinator is a thin, quadrilateral muscle that forms the muscular basis of the cheek. Although it is fundamentally a muscle of facial expression, its functional role makes it a crucial accessory muscle of mastication. 

#### Origin, Insertion, and Nerve Supply

| Feature | Description |
| :--- | :--- |
| **Origin** | **Upper fibers:** Alveolar process of the maxilla opposite the molar teeth.<br>**Lower fibers:** Alveolar process of the mandible opposite the molar teeth.<br>**Middle fibers:** Pterygomandibular raphe. |
| **Insertion** | Blends with the orbicularis oris muscle at the angle of the mouth (forming the modiolus).<br>• Upper fibers run straight to the upper lip.<br>• Lower fibers run straight to the lower lip.<br>• Middle fibers *decussate* (cross over) before entering the lips. |
| **Motor Nerve Supply** | Buccal branch of the [[facial nerve]] (Cranial Nerve VII). |

#### Actions
*   **Mastication Assistance:** It flattens the cheek against the gums and teeth, which prevents the accumulation of food in the vestibule of the mouth during chewing.
*   **Facial Expression:** It forcefully expels air from the cheeks, earning it the title of the "whistling muscle" or "blowing muscle" (essential for playing wind instruments).

#### Structures Piercing the Buccinator
The muscle is traversed by important anatomical structures before they enter the oral cavity:
1.  **[[Parotid duct]] (Stensen's duct):** Pierces the muscle to open into the vestibule of the mouth opposite the crown of the upper second molar tooth.
2.  **Buccal branch of the mandibular nerve:** A sensory nerve that pierces the muscle (without supplying it) to provide general sensory innervation to the mucous membrane of the cheek.

*Mnemonic:* To remember what pierces the Buccinator, just think **P.B.** (Peanut Butter or **P**ierced **B**y): 
*   **P**arotid duct 
*   **B**uccal nerve (sensory branch of V3)

#### Anatomical Relations
*   **Superficial (Outer) Surface:** Covered by the buccopharyngeal fascia. It is separated from the ramus of the mandible and the masseter muscle by the prominent **buccal fat pad** (of Bichat).
*   **Deep (Inner) Surface:** Lined by the mucous membrane of the cheek.
*   **Posteriorly:** The pterygomandibular raphe serves as a continuous junction, connecting the buccinator anteriorly with the superior constrictor muscle of the pharynx posteriorly.

> [!warning] Diagram Alert
> lateral view of the face showing the buccinator muscle its origin from the pterygomandibular raphe and the parotid duct piercing it

#### Clinical Anatomy
*   **Bell's Palsy / Facial Nerve Paralysis:** Paralysis of the buccinator muscle leads to a flaccid cheek. Because the muscle can no longer keep the cheek taut against the teeth, food tends to painfully and uncomfortably accumulate in the vestibule of the mouth on the affected side during meals.
*   **Clinical Testing:** The integrity of the buccinator and its facial nerve supply is tested by asking the patient to forcefully puff out their cheeks and blow air out of their mouth. The examiner may tap the puffed cheeks to assess muscle tone.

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
