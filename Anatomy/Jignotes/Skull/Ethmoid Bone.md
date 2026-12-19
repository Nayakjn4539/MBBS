---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1048
---
# Ethmoid Bone

The ethmoid bone is a very light, cuboidal, and sponge-like bone situated at the anterior part of the base of the cranial cavity, directly between the two orbits. It makes major structural contributions to the [[anterior cranial fossa]], the nasal cavity, and the orbits. 

Specifically, it forms:
*   Part of the medial wall of the orbits.
*   Part of the [[nasal septum]].
*   The lateral walls and the roof of the nasal cavity.

> [!warning] Diagram Alert
> anterior and superior view of the ethmoid bone showing the cribriform plate, perpendicular plate, and labyrinths

### Parts of the Ethmoid Bone
The ethmoid bone consists of three major components:
1.  **Cribriform Plate**
2.  **Perpendicular Plate**
3.  **Two Ethmoidal Labyrinths**

*Mnemonic to remember the parts:* **CPL** (Cats Play Lightly = **C**ribriform plate, **P**erpendicular plate, **L**abyrinths).

#### 1. Cribriform Plate
*   It is quadrilateral in shape and lies horizontally, separating the anterior cranial fossa from the nasal cavity.
*   Its anterior margin articulates with the frontal bone.
*   **Crista Galli:** A thick, smooth, triangular median process that projects upwards from the cribriform plate into the cranial cavity. It provides attachment for the [[falx cerebri]].
*   **Foramina:** The plate is pierced by numerous small foramina that transmit the rootlets of the olfactory nerves (Cranial Nerve I).

#### 2. Perpendicular Plate
*   A thin, flat, vertical lamina of bone that descends from the midline undersurface of the cribriform plate.
*   It forms the superior portion of the bony nasal septum.
*   It articulates inferiorly with the vomer bone and anteriorly with the septal cartilage.

#### 3. Ethmoidal Labyrinths
*   These are two extremely light, cubical masses situated on each side of the perpendicular plate, suspended from the lateral undersurfaces of the cribriform plate.
*   **Ethmoidal Air Sinuses:** Each labyrinth encloses a large number of thin-walled air cells (ethmoidal sinuses), which are clinically and anatomically arranged into three groups: anterior, middle, and posterior.
*   **Orbital Plate (Lamina Papyracea):** The smooth lateral surface of the labyrinth forms a significant and delicate portion of the medial wall of the orbit.
*   **Nasal Conchae:** The medial surface of the labyrinth forms the upper lateral wall of the nasal cavity and features two distinct scroll-like bony projections: the **superior nasal concha** and the **middle nasal concha**.

### Foramina and Transmitting Structures
The ethmoid bone provides passage for several important neurological and vascular structures bridging the cranial and nasal cavities.

| Foramina / Apertures | Structures Transmitted |
| :--- | :--- |
| **Foramina of Cribriform Plate** | Olfactory nerve rootlets |
| **Anterior Ethmoidal Foramen** | Anterior ethmoidal nerve and vessels, |
| **Posterior Ethmoidal Foramen** | Posterior ethmoidal vessels and nerve, |

### Articulations
The ethmoid bone acts as a keystone in the skull, articulating with several bones of the neurocranium and viscerocranium:
*   **Cranium:** Frontal bone (at the ethmoidal notch) and Sphenoid bone (at the sphenoidal crest).
*   **Face:** Nasal bones, maxillae, lacrimal bones, palatine bones, inferior nasal conchae, and the vomer.

### Ossification and Development
*   Unlike the bones of the cranial vault which ossify via an intramembranous pathway, the ethmoid bone develops **entirely in cartilage**.
*   Three centers of ossification appear in the cartilaginous nasal capsule.
*   **Labyrinths (Two centers):** One center for each labyrinth appears between the 4th and 5th months of intrauterine life.
*   **Perpendicular Plate (One center):** Appears much later, during the 1st year of postnatal life.

### Clinical Anatomy
*   **Fractures and CSF Rhinorrhea:** Severe head trauma can easily fracture the delicate cribriform plate of the ethmoid bone. Because the meninges are tightly adherent to the bone in the anterior cranial fossa, such a fracture can tear the meninges and create a direct communication between the subarachnoid space and the nasal cavity. This allows cerebrospinal fluid to leak out of the nose (**CSF rhinorrhea**). 
*   **Anosmia:** Fractures to the cribriform plate or shearing forces during head trauma can sever the delicate olfactory nerve rootlets passing through the foramina, leading to partial or complete loss of smell (anosmia).
*   **Spread of Infection:** The ethmoidal air cells are separated from the orbit only by the paper-thin orbital plate (lamina papyracea). Infections from the ethmoidal sinuses (ethmoiditis) can easily breach this thin bony barrier and spread into the orbit, causing orbital cellulitis or edema of the eyelids. 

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
