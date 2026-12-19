---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1166
---
# Thyroid Cartilage

**Location and Surface Anatomy**
The thyroid cartilage is the largest of the nine laryngeal cartilages. It is located in the anterior midline of the neck, typically sitting between the levels of the C4 and C5 vertebrae, though the superior border can range from C3 to C6 depending on the individual's sex and age. 
*   **Landmark:** The superior border of the thyroid cartilage marks the bifurcation level of the Common carotid artery into the internal and external carotid arteries.
*   It forms a distinct, palpable subcutaneous projection known as the Laryngeal prominence (Adam’s apple), which is significantly more pronounced in postpubertal males.

**Gross Features**
The cartilage is composed of hyaline cartilage and presents with the following key structural features:
*   **Laminae:** Two broad, quadrilateral plates (laminae) that fuse anteriorly in their inferior two-thirds at a median angle to form the laryngeal prominence.
*   **Superior Thyroid Notch (Incisure):** A V-shaped central depression located superior to the laryngeal prominence, separating the two laminae above.
*   **Cornua (Horns):** The posterior borders of the laminae diverge and extend superiorly and inferiorly:
    *   *Superior cornu:* Long and slender, extending upward.
    *   *Inferior cornu:* Shorter and thicker, curving slightly medially.
*   **Oblique Line:** A shallow, curved ridge on the external surface of each lamina, running downwards and forwards. It extends from the **superior thyroid tubercle** (near the root of the superior cornu) to the **inferior thyroid tubercle** on the inferior border.

> [!warning] Diagram Alert
> anterior and lateral views of the thyroid cartilage highlighting the laminae superior notch oblique line and muscular attachments

**Attachments**
The thyroid cartilage serves as a major anchoring structure for multiple muscles, membranes, and ligaments within the neck and larynx.

*Muscles attached to the Oblique Line*:
1.  **Sternothyroid** (inserts here)
2.  **Thyrohyoid** (originates here)
3.  **Thyropharyngeus** (part of the inferior pharyngeal constrictor; originates here)

> **Mnemonic:** To remember the muscles attached to the oblique line, use **S**top **T**he **T**hroat:
> **S**ternothyroid
> **T**hyrohyoid
> **T**hyropharyngeus 

*Internal Surface Attachments:*
The posterior (internal) surface of the anterior midline angle provides attachments for the:
*   Vocal ligaments (true vocal cords).
*   Vestibular ligaments (false vocal cords).
*   Thyroepiglottic ligament.
*   Thyroarytenoid and vocalis muscles.

*Ligaments and Membranes:*
*   **Thyrohyoid Membrane:** A broad, fibroelastic sheet attaching the superior border of the thyroid laminae and the superior cornua to the hyoid bone.
*   **Cricothyroid Membrane (Cricovocal Membrane):** Attaches the inferior border of the thyroid cartilage to the anterior arch of the cricoid cartilage.

**Articulations**
*   **[[Cricothyroid joint]]:** The medial surface of the inferior cornu articulates with the lateral aspect of the cricoid cartilage to form this synovial joint. This joint allows for the forward tilting of the thyroid cartilage, which stretches and tenses the vocal folds to alter voice pitch.

**Embryological Development**
The thyroid cartilage is a derivative of the skeletal elements of the **4th and 6th** Pharyngeal arches. 

**Summary of Key Features**

| Anatomical Feature | Description / Clinical Significance |
| :--- | :--- |
| **Superior Border** | Aligns with C3-C4 level; marks the bifurcation of the common carotid artery. |
| **Oblique Line** | Provides attachment for the sternothyroid, thyrohyoid, and thyropharyngeus muscles. |
| **Anterior Angle** | Forms the laryngeal prominence; internally attaches the vocal and vestibular ligaments. |
| **Inferior Cornu** | Forms the synovial cricothyroid joint with the cricoid cartilage. |

**Clinical Anatomy**
*   **Cricothyroidotomy:** In acute airway obstruction emergencies where intubation is not possible, the cricothyroid membrane (palpable as a depression just inferior to the thyroid cartilage and superior to the cricoid cartilage) can be rapidly perforated to establish a life-saving airway below the level of the vocal folds.
*   **Thyroglossal Duct Cysts:** During development, the thyroid gland descends from the base of the tongue (foramen cecum) to its final position anterior to the trachea. The path of descent passes anterior to the hyoid bone and thyroid cartilage. Remnants of this tract can form midline cysts near the thyroid cartilage.
*   **Calcification:** With advancing age, the hyaline cartilage of the thyroid cartilage may undergo calcification or even ossification, making it visible on neck radiographs and sometimes harder to manipulate surgically.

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
