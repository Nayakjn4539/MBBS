---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1178
---
# Medial Wall of Nose

### Medial Wall of Nose ([[Nasal septum]])

The medial wall of the nasal cavity is formed by a median osseocartilaginous partition known as the nasal septum. It separates the left and right halves of the nasal cavity, is covered by mucous membrane, and typically presents a slight deviation to one side in adults.

#### Components of the Nasal Septum
The nasal septum is constructed from cartilaginous and bony elements:

*   **Cartilaginous Contribution:** 
    *   **Septal cartilage:** Forms the major anterior part of the septum.
    *   **Minor cartilages:** Septal processes of the major alar cartilages.
*   **Bony Contribution (Major):**
    *   **Perpendicular plate of the ethmoid bone:** Forms the posterosuperior part.
    *   **Vomer:** A thin, flat bone forming the posteroinferior part.
*   **Bony Contribution (Minor):**
    *   Nasal spine of the frontal bone.
    *   Rostrum of the sphenoid bone.
    *   Nasal crests of the nasal, maxillary, and palatine bones.

> [!warning] Diagram Alert
> Sagittal view of the medial wall of the nose showing the bony and cartilaginous components of the nasal septum

#### Arterial Supply
The blood supply to the nasal septum is remarkably rich and can be divided topographically into four quadrants:

| Quadrant | Arterial Supply |
| :--- | :--- |
| **Anterosuperior** | Anterior and posterior ethmoidal arteries. |
| **Anteroinferior** | Septal branch of the superior labial artery (a branch of the facial artery). |
| **Posterosuperior** | Sphenopalatine artery (the principal artery of the nasal septum). |
| **Posteroinferior** | Branches of the greater palatine artery. |

##### Little's area and Kiesselbach's Plexus
*   **Location:** A highly vascular zone situated in the anteroinferior part of the nasal septum.
*   **Kiesselbach's plexus:** An arterial anastomosis located within Little's area. 
*   **Formative Arteries:** 
    1.  Anterior ethmoidal artery
    2.  Sphenopalatine artery
    3.  Greater palatine artery
    4.  Septal branch of the superior labial artery
*   ***Note:*** The posterior ethmoidal artery does *not* participate in the formation of Kiesselbach's plexus.

> **Mnemonic for Kiesselbach's Plexus Arteries:**
> **S**ome **A**mericans **G**et **S**ick
> **S**phenopalatine | **A**nterior ethmoidal | **G**reater palatine | **S**eptal branch of superior labial

#### Nerve Supply
The nerve supply is divided into general sensory (for pain, touch, and temperature) and special sensory (for smell).

*   **General Sensory:**
    *   **Anterosuperior part:** Supplied by the internal nasal branches of the anterior ethmoidal nerve (a branch of the ophthalmic nerve, V1).
    *   **Posteroinferior part:** Supplied primarily by the nasopalatine nerve, a branch of the pterygopalatine ganglion (maxillary nerve, V2).
*   **Special Sensory:**
    *   **Olfactory area:** The upper part of the nasal septum (just below the cribriform plate) is lined by olfactory epithelium containing [[Olfactory nerve]] (CN I) rootlets responsible for the sense of smell.

#### Lymphatic Drainage
The lymphatic vessels from the medial wall of the nose drain in two primary directions:
*   **Anterior half:** Drains into the submandibular lymph nodes.
*   **Posterior half:** Drains into the retropharyngeal and upper deep cervical lymph nodes.

#### Embryological Development
*   The nasal septum and the dorsum of the nose are derived embryologically from the **frontonasal process**.

#### Clinical Anatomy
*   **Epistaxis (Nosebleed):** The anteroinferior angle of the nasal septum (Little's area) is the most common site of epistaxis due to the superficial and rich capillary network of Kiesselbach's plexus.
*   **Deviated Nasal Septum (DNS):** The nasal septum is rarely perfectly midline. A severe deviation can cause narrowing or obstruction of one of the nasal cavities, potentially leading to restricted airflow.
*   **CSF Rhinorrhoea:** A fracture of the cribriform plate of the ethmoid bone can tear the overlying meninges and the delicate olfactory nerve rootlets. This causes cerebrospinal fluid (CSF) to leak into the nasal cavity and drip from the nose.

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
