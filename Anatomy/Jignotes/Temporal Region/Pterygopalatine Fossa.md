---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1150
---
# Pterygopalatine Fossa

### Location and Description
The pterygopalatine fossa is a small, deeply situated pyramidal space located below the apex of the orbit on the lateral side of the skull. Positioned between the infratemporal fossa laterally and the nasopharynx medially, it functions as a critical neurovascular crossroad connecting multiple compartments of the head. 

### Boundaries
The structural framework of the fossa is formed by the sphenoid, maxilla, and palatine bones. 

| Direction | Anatomical Boundary |
| :--- | :--- |
| **Anterior** | Superomedial part of the posterior surface (infratemporal surface) of the maxilla |
| **Posterior** | Root of the pterygoid process and the adjoining anterior surface of the greater wing of the sphenoid |
| **Medial** | Perpendicular plate of the palatine bone (including its orbital and sphenoidal processes) |
| **Lateral** | Pterygomaxillary fissure |
| **Superior (Roof)** | Body of the sphenoid bone |
| **Inferior** | Closed by the pyramidal process of the palatine bone in the angle between the maxilla and the pterygoid process |

### Communications (Gateways)
The fossa serves as a central hub, utilizing various fissures, foramina, and canals to communicate with six major regions of the skull:

| Wall | Opening / Gateway | Connecting Region |
| :--- | :--- | :--- |
| **Anterior** | Inferior orbital fissure | Orbit |
| **Posterior** | foramen rotundum | Middle cranial fossa |
| **Posterior** | Pterygoid (Vidian) canal | Middle cranial fossa |
| **Posterior** | Palatovaginal canal | Nasopharynx |
| **Medial** | Sphenopalatine foramen | Nasal cavity |
| **Lateral** | Pterygomaxillary fissure | Infratemporal fossa |
| **Inferior** | Greater and lesser palatine canals | Oral cavity (Palate) |

> [!warning] Diagram Alert
> A 3D schematic or sagittal cross-section illustrating the boundaries of the pterygopalatine fossa and its six major directional communications

### Compartments and Contents
Surgically and anatomically, the fossa is often divided into two compartments based on the arrangement of its contents:

*   **Anterior Compartment (Vascular):** Contains the third part of the [[maxillary artery]] and its terminal branches (e.g., sphenopalatine, descending palatine, infraorbital, and posterior superior alveolar arteries).
*   **Posterior Compartment (Neural):** Contains the [[maxillary nerve]] (V2) exiting the foramen rotundum, the nerve of the pterygoid canal (Vidian nerve), and the [[pterygopalatine ganglion]] along with its branches.

### Pterygopalatine Ganglion
Also known as the sphenopalatine or Meckel's ganglion, this is the largest parasympathetic ganglion in the head and neck. It is topographically suspended from the maxillary nerve but is functionally associated with the facial nerve (CN VII).

**Roots of the Ganglion:**
1.  **Parasympathetic Root (Motor):** Arises from the nerve of the pterygoid canal (formed by the greater petrosal nerve). These preganglionic fibers synapse within the ganglion.
2.  **Sympathetic Root:** Formed by the deep petrosal nerve (arising from the internal carotid plexus). These postganglionic fibers pass through the ganglion *without* synapsing.
3.  **Sensory Root:** Formed by two ganglionic branches directly from the maxillary nerve. These fibers also pass through *without* synapsing to distribute to the target organs.

**Major Branches:**
*   **Orbital branches** to the periosteum of the orbit.
*   **Nasopalatine and posterior superior nasal nerves** to the nasal cavity.
*   **Greater (anterior) and lesser (posterior) palatine nerves** to the hard and soft palate.
*   **Pharyngeal nerve** to the nasopharynx.
*   **Secretomotor fibers** that travel via the zygomatic nerve to supply the lacrimal gland.

### Clinical Anatomy
*   **Ganglion of Hay Fever:** Irritation, allergic reactions, or infection involving the pterygopalatine ganglion leads to severe engorgement and hypersecretion of the nasal, palatal, and pharyngeal glands, accompanied by profound lacrimation (watery eyes and runny nose). 
*   **Trigeminal Neuralgia:** When this severely painful condition specifically affects the maxillary division of the trigeminal nerve, therapeutic nerve blocks or anesthetic injections can be administered directly into the fossa via the greater palatine canal or extraorally to target the nerve as it exits the foramen rotundum.
*   **Epistaxis Management:** Severe posterior nosebleeds are often managed by ligating the sphenopalatine artery (the "artery of epistaxis") within the pterygopalatine fossa using an endoscopic transnasal approach.

> **Mnemonic:** 
> **The "Rule of 3s" for the Pterygopalatine Fossa**
> *   **3 Main Contents:** Maxillary nerve, 3rd part of maxillary artery, Pterygopalatine ganglion.
> *   **3 Names for the Ganglion:** Pterygopalatine, Sphenopalatine, Meckel's (Hay fever) ganglion.
> *   **3 Posterior Openings:** Foramen rotundum, Pterygoid canal, Palatovaginal canal.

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
