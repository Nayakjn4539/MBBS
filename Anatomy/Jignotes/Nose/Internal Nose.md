---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1175
---
# Internal Nose

### Boundaries of the Internal Nose (Nasal Cavity)
The internal nose is divided into right and left halves by the central [[Nasal septum]]. It communicates anteriorly with the exterior via the anterior nares (nostrils) and posteriorly with the nasopharynx via the posterior nasal apertures (choanae). 

| Boundary | Composition |
| :--- | :--- |
| **Roof** | **Anteriorly:** Sloping, formed by nasal and frontal bones. <br> **Middle:** Horizontal, formed by the cribriform plate of the ethmoid bone. <br> **Posteriorly:** Sloping, formed by the anterior surface of the body of the sphenoid. |
| **Floor** | **Anterior 2/3:** Palatine process of the maxilla. <br> **Posterior 1/3:** Horizontal plate of the palatine bone. |
| **Medial Wall** | Formed by the osseocartilaginous nasal septum (vomer, perpendicular plate of ethmoid, septal cartilage). |
| **Lateral Wall** | Bony framework formed by the nasal bone, frontal process of the maxilla, lacrimal bone, labyrinth of the ethmoid, inferior nasal concha, perpendicular plate of the palatine bone, and medial pterygoid plate of the sphenoid. |

### Subdivisions of the Nasal Cavity
The nasal cavity is histologically and functionally divided into distinct regions:
*   **Vestibule:** The anterior slightly depressed, dilated area lined by modified skin containing short, stiff, curved hairs called *vibrissae*, which trap large particulate matter.
*   **Respiratory Region:** Lined by ciliated pseudostratified columnar epithelium with goblet cells. It warms, humidifies, and filters the inspired air.
*   **Olfactory Region:** The upper part of the lateral wall and corresponding adjacent nasal septum, lined by specialized [[Olfactory epithelium]] containing bipolar neurons for the sense of smell.

### The Lateral Wall: Conchae and Meatuses
The lateral wall of the nasal cavity features three bony, scroll-like projections called **conchae** (turbinates). The spaces beneath and lateral to each concha are termed **meatuses**, which receive drainage from the paranasal sinuses and the eye.

> [!warning] Diagram Alert
> sagittal section of the nasal cavity showing the lateral wall, conchae, meatuses, and their respective openings

| Region / Meatus | Location | Openings Received |
| :--- | :--- | :--- |
| **Spheno-ethmoidal recess** | Triangular fossa above the superior concha | Sphenoidal air sinus. |
| **Superior meatus** | Below the superior concha | Posterior ethmoidal air sinuses. |
| **Middle meatus** | Below the middle concha | **1. Frontal sinus:** via the infundibulum/frontonasal duct. <br> **2. Anterior ethmoidal sinus:** in the anterior hiatus semilunaris. <br> **3. Maxillary sinus:** in the posterior hiatus semilunaris. <br> **4. Middle ethmoidal sinus:** on the ethmoidal bulla. |
| **Inferior meatus** | Below the inferior concha | Nasolacrimal duct (guarded by the mucosal valve of Hasner). |

### The Medial Wall (Nasal Septum)
The medial wall forms a continuous partition between the two nasal cavities.

#### Blood Supply and Kiesselbach's Plexus
The arterial supply to the nasal septum is exceptionally rich. The antero-inferior part of the nasal septum is known as Little's area, which is the most common site of clinical epistaxis (nosebleeds). It houses **Kiesselbach's plexus**, a prominent vascular anastomosis formed by four arteries:
1.  Septal branch of the anterior ethmoidal artery
2.  Septal branch of the Sphenopalatine artery
3.  Septal branch of the superior labial artery
4.  Greater palatine artery

> **Mnemonic for Little's Area Blood Supply:**
> **G**reat **S**urgeons **A**lways **S**ave
> **G**reater palatine artery
> **S**phenopalatine artery (septal branch)
> **A**nterior ethmoidal artery (septal branch)
> **S**uperior labial artery (septal branch)

The posterosuperior portion of the septum is chiefly supplied by the sphenopalatine artery (the primary artery of the nasal cavity).

#### Nerve Supply
*   **Special Sensory:** Olfactory nerves supplying the uppermost part of the septum and lateral wall directly beneath the cribriform plate.
*   **General Sensory (Septum):** 
    *   *Anterosuperior part:* Internal nasal branches of the anterior ethmoidal nerve (Branch of V1 - Ophthalmic).
    *   *Posteroinferior part:* Nasopalatine nerve (Branch of V2 - Maxillary).
*   **General Sensory (Lateral Wall):**
    *   *Anterosuperior quadrant:* Anterior ethmoidal nerve (V1).
    *   *Anteroinferior quadrant:* Anterior superior alveolar nerve (V2).
    *   *Posterosuperior quadrant:* Lateral posterior superior nasal branches (from pterygopalatine ganglion, V2).
    *   *Posteroinferior quadrant:* Anterior palatine branch (V2).

### Clinical Anatomy
*   **Epistaxis:** Nosebleed typically occurring from the highly vascular Little's area on the antero-inferior nasal septum. Trauma or chronic dry air often disrupts Kiesselbach's plexus.
*   **CSF Rhinorrhoea:** A fracture of the anterior cranial fossa involving the cribriform plate of the ethmoid bone can tear the overlying meninges and olfactory nerve rootlets, leading to the leakage of cerebrospinal fluid (CSF) into the nasal cavity.
*   **Deviated Nasal Septum (DNS):** The nasal septum is rarely exactly in the midline. Severe deflection may block one side of the nasal cavity, impairing sinus drainage or obstructing normal respiration.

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
