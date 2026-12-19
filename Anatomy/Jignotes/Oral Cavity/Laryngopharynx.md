---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1159
---
# Laryngopharynx

### Laryngopharynx (Hypopharynx)

The **laryngopharynx** is the most distal and inferior portion of the pharynx, serving as a crucial crossroads for the aerodigestive tract, primarily acting as a passage for food. 

#### Extent and Location
*   **Superior limit:** Upper border of the epiglottis (where it is continuous with the oropharynx).
*   **Inferior limit:** Lower border of the cricoid cartilage at the level of the **C6 vertebra** (where it becomes continuous with the esophagus).

#### Communications
*   **Superiorly:** Communicates with the oropharynx.
*   **Inferiorly:** Communicates with the esophagus.
*   **Anteriorly:** Communicates with the larynx via the laryngeal inlet.

> [!warning] Diagram Alert
> sagittal section of the head and neck showing the extent anterior and posterior relations of the laryngopharynx

#### Anatomical Relations

| Aspect | Anatomical Structures |
| :--- | :--- |
| **Anterior** | Laryngeal inlet, posterior surface of the arytenoid cartilages, and posterior surface of the cricoid cartilage |
| **Posterior** | Bodies of the 4th, 5th, and 6th cervical vertebrae (C4, C5, C6) and the prevertebral fascia |
| **Lateral** | Thyroid cartilage, thyrohyoid membrane, and the Piriform fossa |

#### Key Anatomical Structures

**1. Piriform Fossa (Smuggler's Pouch)**
A small mucosal depression or pouch situated on each side of the laryngeal inlet. 
*   **Medial boundary:** Aryepiglottic fold.
*   **Lateral boundary:** Thyroid cartilage and thyrohyoid membrane.
*   **Deep content:** The Internal laryngeal nerve lies immediately deep to the mucous membrane of this fossa.

**2. Killian's dehiscence**
This is a V-shaped, potentially weak anatomical gap located in the posterior pharyngeal wall.
*   It is situated between the two parts of the Inferior constrictor muscle: the upper oblique **thyropharyngeus** and the lower horizontal **cricopharyngeus** sphincter.
*   It lacks a continuous muscular layer, relying heavily on the pharyngobasilar fascia.

#### Histology
*   **Epithelial lining:** The laryngopharynx is lined by **stratified squamous non-keratinized epithelium**, which is perfectly adapted to withstand the mechanical friction of swallowed food boluses. 

#### Blood and Nerve Supply
*   **Arterial Supply:** Ascending pharyngeal artery, superior thyroid artery, and branches of the inferior thyroid artery.
*   **Venous Drainage:** Pharyngeal venous plexus, which drains into the internal jugular vein.
*   **Nerve Supply:** 
    *   *Sensory and Motor:* Handled by the **pharyngeal plexus** (contributions from the Glossopharyngeal nerve [CN IX], Vagus nerve [CN X], and the cranial root of the Accessory nerve [CN XI]).
    *   *Specifics:* The internal laryngeal branch of the vagus nerve provides sensory innervation to the piriform fossa mucosa.

#### Clinical Anatomy

*   **Foreign Body Lodgement:** The piriform fossa is a common site for sharp, ingested foreign bodies (like fish bones or chicken bones) to become impacted. 
*   **Internal Laryngeal Nerve Injury:** During the endoscopic or surgical removal of a foreign body from the piriform fossa, the underlying internal laryngeal nerve is at high risk of iatrogenic injury. Damage to this nerve abolishes the cough reflex and leads to **anesthesia of the supraglottic part of the larynx**, predisposing the patient to aspiration pneumonia.
*   **Pharyngeal (Zenker's) Diverticulum:** The weak area of Killian's dehiscence can give way under high intrapharyngeal pressure (often due to incoordination between the thyropharyngeus and cricopharyngeus). This causes an outpouching of the pharyngeal mucosa, leading to dysphagia, regurgitation of undigested food, and severe halitosis.

> **Mnemonic:** 
> To remember the vertebral levels of the pharynx parts, remember **1, 3, 6**:
> *   **Nasopharynx:** Base of skull to C**1**
> *   **Oropharynx:** C1 to C**3** (Hyoid level)
> *   **Laryngopharynx:** C3 to C**6** (Cricoid level)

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
