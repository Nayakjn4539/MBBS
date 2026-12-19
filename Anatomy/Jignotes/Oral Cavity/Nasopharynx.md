---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1158
---
# Nasopharynx

**Location and Extent**
The nasopharynx is the uppermost, non-collapsible part of the pharynx, situated directly behind the nasal cavity. 
*   **Superior Extent:** Base of the skull (body of the sphenoid bone and basiocciput).
*   **Inferior Extent:** Soft palate. 

**Boundaries and Communications**

| Aspect | Boundary/Communication |
| :--- | :--- |
| **Superior** | Base of the skull (body of sphenoid and basiocciput). |
| **Inferior** | Soft palate; communicates with the oropharynx via the pharyngeal isthmus. |
| **Anterior** | Communicates with the nasal cavity via the posterior nasal apertures (choanae). |
| **Posterior** | Supported by the anterior arch of the atlas (C1 vertebra), body of the axis (C2 vertebra), and prevertebral fascia. |

**Key Anatomical Features**

**1. Roof and Posterior Wall**
*   Contains the pharyngeal tonsil, a collection of mucosa-associated lymphoid tissue. 
*   Features the nasopharyngeal bursa, a small mucosal diverticulum located within the substance of the pharyngeal tonsil.

**2. Lateral Wall**
The lateral wall of the nasopharynx contains several highly testable anatomical landmarks:
*   **Pharyngeal opening of the auditory tube:** The orifice of the pharyngotympanic tube (Eustachian tube) connects the middle ear cavity to the nasopharynx, allowing for pressure equalization.
*   **Torus tubarius (Tubal elevation):** A prominent mucosal bulge located just superior and posterior to the auditory tube opening. It is formed by the underlying medial cartilaginous end of the auditory tube. It houses the tubal tonsil.
*   **Salpingopharyngeal fold:** A vertical fold of mucous membrane extending downwards from the torus tubarius. It covers the underlying salpingopharyngeus muscle.
*   **fossa of Rosenmüller (Pharyngeal recess):** A deep, slit-like depression located immediately posterior to the torus tubarius.

**Microanatomy (Histology)**
*   **Epithelium:** The anterior and superior portions are lined by ciliated pseudostratified columnar epithelium with goblet cells (respiratory epithelium). Posteriorly and inferiorly (near the oropharyngeal junction), it transitions into stratified squamous non-keratinized epithelium.
*   **Function:** Acts exclusively as a passage for air (respiratory function).

**Nerve Supply**
*   **Sensory:** Pharyngeal branches of the glossopharyngeal nerve (IX), the vagus nerve (X), and branches from the pterygopalatine ganglion via the maxillary nerve (V2).

**Clinical Anatomy**
*   **Adenoid Hypertrophy:** When the pharyngeal tonsil enlarges (especially in children), it is clinically referred to as [[adenoids]]. Hypertrophied adenoids can physically obstruct the posterior nasal apertures, interfering with nasal respiration and speech. This forces the child to become a mouth breather, eventually leading to "adenoid facies".
*   **Middle Ear Infections (Otitis Media):** Hypertrophy of the tubal tonsils or mucosal edema can occlude the pharyngeal opening of the auditory tube. This blocks the normal drainage and aeration of the middle ear cavity, predisposing the patient to middle ear infections and hearing issues.
*   **Nasopharyngeal Carcinoma:** The fossa of Rosenmüller is the most frequent anatomical site of origin for nasopharyngeal carcinoma. 

**Mnemonic**
To remember the sequence of key structures on the lateral wall of the nasopharynx from anterior to posterior:
**O**pen **T**he **S**ecret **F**ossa
*   **O**pening of the auditory tube
*   **T**orus tubarius
*   **S**alpingopharyngeal fold
*   **F**ossa of Rosenmüller

> [!warning] Diagram Alert
> sagittal section of the head and neck showing the boundaries and key structures of the lateral wall of the nasopharynx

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
