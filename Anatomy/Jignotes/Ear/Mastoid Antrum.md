---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1190
---
# Mastoid Antrum

The mastoid antrum is a small, circular, air-filled space/sinus situated within the posterior portion of the Petrous temporal bone. It acts as a crucial communication pathway between the middle ear cavity and the mastoid air cells. 

#### Key Anatomical Features
*   **Size and Capacity:** It is approximately the size of a small pea (about 1 cm in diameter) and has a volumetric capacity of roughly 1 mL.
*   **Development:** Uniquely, the mastoid antrum is of **adult size at birth**. 
*   **Epithelial Lining:** It is lined by a mucous membrane with squamous non-ciliated epithelium, which is continuous anteriorly with the tympanic cavity and inferiorly with the mastoid air cells.

> [!warning] Diagram Alert
> boundaries and relations of the mastoid antrum

### Boundaries of the Mastoid Antrum
The mastoid antrum can be visualized as a cubic space with six distinct walls. 

| Wall | Structural Boundary | Anatomical Relations & Significance |
| :--- | :--- | :--- |
| **Superior (Roof)** | Tegmen tympani | Separates the antrum from the middle cranial fossa and the temporal lobe of the cerebrum. |
| **Inferior (Floor)** | Mastoid process | Contains openings that communicate directly with the mastoid air cells. |
| **Anterior** | Aditus to the mastoid antrum | An irregular aperture connecting the antrum to the Epitympanic recess. Related medially to the lateral semicircular canal and posterosuperiorly to the facial canal. |
| **Posterior** | Thin plate of bone | Separates the antrum from the Sigmoid sinus and the cerebellum located further posteriorly. |
| **Medial** | Petrous temporal bone | Closely related to the posterior semicircular canal. |
| **Lateral** | Squamous part of the temporal bone | Corresponds to the suprameatal triangle (Macewen’s triangle) on the exterior of the skull. |

*Note on Lateral Wall Thickness:* The lateral wall is extremely thin (about 2 mm) at birth. It grows thicker at a rate of approximately 1 mm per year until it reaches a maximum thickness of 12 to 15 mm in adulthood.

### Aditus to the Mastoid Antrum
The aditus is a large, irregular opening located in the upper part of the anterior wall of the mastoid antrum. 
*   **Function:** It creates a direct channel from the epitympanic recess (attic of the middle ear) backwards into the mastoid antrum.
*   **Medial Relation:** A rounded eminence produced by the lateral semicircular canal.
*   **Anteroinferior Relation:** The descending part of the facial nerve canal.

### Macewen’s Triangle (Suprameatal Triangle)
This is a critical surface landmark for surgeons to locate the mastoid antrum, which lies approximately 12–15 mm deep to this triangle in adults.

**Boundaries of Macewen's Triangle:**
1.  **Superiorly:** The supramastoid crest.
2.  **Anteroinferiorly:** The posterosuperior margin of the external acoustic meatus.
3.  **Posteriorly:** A vertical tangent line drawn touching the posterior margin of the external acoustic meatus.

> **Mnemonic for Macewen's Triangle Boundaries:**
> **S.A.P.**
> *   **S**uperior: **S**upramastoid crest
> *   **A**nteroinferior: **A**coustic meatus (posterosuperior margin)
> *   **P**osterior: **P**erpendicular (vertical) tangent

> [!warning] Diagram Alert
> boundaries of the suprameatal triangle on the temporal bone

### Mastoid Air Cells
While the antrum is well-developed at birth, the mastoid air cells are merely minute diverticula at this stage. 
*   They extend downward into the mastoid process primarily during the second year of life and undergo their greatest growth at puberty. 
*   They communicate with each other and open into the floor of the mastoid antrum.

### Clinical Anatomy & Applied Aspects

*   **Mastoiditis:** Infection from the middle ear (otitis media) can easily spread backwards through the aditus into the mastoid antrum and subsequently into the mastoid air cells, leading to a mastoid abscess. 
*   **Spread of Infection:** Due to its intimate boundaries, uncontrolled infection in the mastoid antrum can erode thin bony walls and spread to:
    *   The temporal lobe of the brain (causing temporal lobe abscess) via the tegmen tympani.
    *   The cerebellum or the sigmoid sinus (causing sigmoid sinus thrombosis) via the posterior wall.
*   **Mastoid Exploration (Mastoidectomy):** During surgical drainage of a mastoid abscess, the surgeon approaches the antrum through Macewen's (suprameatal) triangle. 
*   **Surgical Perils:** The [[Facial nerve]] is in extreme danger during mastoid operations due to its proximity to the aditus and its course descending in the anterior wall of the mastoid process.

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
