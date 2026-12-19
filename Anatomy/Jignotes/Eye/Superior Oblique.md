---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1199
---
# Superior Oblique

# Superior Oblique Muscle

The **superior oblique** is a specialized voluntary extraocular muscle located within the bony orbit. It plays a critical role in the complex movements of the eyeball, positioning the visual axis for binocular vision and conjugate eye movements. 

### Origin, Course, and Insertion
*   **Origin:** It originates from the body of the [[Sphenoid bone]], specifically superomedial to the optic canal.
*   **Course:** The muscle travels anteriorly along the medial wall of the orbit. Its tendon passes through a specialized fibrocartilaginous pulley known as the **trochlea**, which is attached to the trochlear fossa of the frontal bone. 
*   **Insertion:** After passing through the trochlea, the tendon abruptly turns backward, downward, and laterally (posterolaterally) beneath the superior rectus muscle. It ultimately inserts into the [[Sclera]] *behind the equator* of the eyeball, situated between the superior rectus and lateral rectus muscles.

> [!warning] Diagram Alert
> anatomical view of the orbit showing the origin course through the trochlea and insertion of the superior oblique muscle on the eyeball

### Nerve Supply
The superior oblique is uniquely innervated by the **[[Trochlear nerve]] (Cranial Nerve IV)**. 
*   *Anatomical Note:* The trochlear nerve is the only cranial nerve with a dorsal exit from the brainstem and uniquely has an internal decussation, meaning the left nucleus supplies the right superior oblique and vice versa.

### Actions
The actions of the extraocular muscles are defined by the movement of the center of the pupil. The superior oblique muscle acts on three axes:
1.  **Depression:** It rotates the eyeball downwards (primary action when the eye is adducted).
2.  **Abduction:** It pulls the eye laterally away from the midline.
3.  **Intorsion:** It rotates the upper margin of the pupil medially (towards the nose).

### Clinical Testing
To isolate and test the function of the superior oblique muscle during a clinical examination:
*   The physician asks the patient to track a finger **medially** (adduction) and then **downward** (depression).

### Clinical Anatomy & Pathologies
Lesions affecting the trochlear nerve (CN IV) result in paralysis of the superior oblique muscle, leading to specific functional deficits:
*   **Defective Depression:** The patient exhibits an inability to depress the adducted eye.
*   **[[Diplopia]] (Double Vision):** Patients prominently experience double vision when looking downwards. This is classically noticed when the patient tries to *read a book* or *walk down stairs*. 
*   **Extorsion:** Due to the unopposed action of the inferior oblique muscle, the affected eye may rest in a slightly extorted position.

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Muscle Type** | Voluntary extraocular muscle |
| **Origin** | Sphenoid bone (superomedial to optic canal) |
| **Insertion** | Sclera (behind the equator, between superior & lateral rectus) |
| **Innervation** | Trochlear nerve (Cranial Nerve IV) |
| **Actions** | Depression, Abduction, Intorsion |
| **Clinical Deficit** | Diplopia on looking down (e.g., descending stairs) |

### Mnemonics to Remember

> **LR6 SO4 rest 3**
> *   **L**ateral **R**ectus is supplied by Cranial Nerve **VI** (Abducent)
> *   **S**uperior **O**blique is supplied by Cranial Nerve **IV** (Trochlear)
> *   The **rest** of the extraocular muscles are supplied by Cranial Nerve **III** (Oculomotor).

> **SINs** 
> *   **S**uperior muscles cause **IN**torsion.
> *   Both the *Superior Oblique* and *Superior Rectus* internally rotate (intort) the eyeball.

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
