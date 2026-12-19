---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1054
---
# Anterior Cranial Fossa

### Boundaries of the Anterior Cranial Fossa
The anterior cranial fossa is the most superiorly situated of the three cranial fossae, and it primarily lodges the [[Frontal lobe]] of the brain.

*   **Anterior and Lateral Boundaries:** Formed by the inner surface of the frontal bone.
*   **Posterior Boundary:** Separated from the middle cranial fossa by the free posterior border of the lesser wing of the sphenoid, the anterior clinoid process, and the anterior margin of the sulcus chiasmaticus.
*   **Median Plane:** Marked anteriorly by a bony ridge called the frontal crest.

### Bones and Features of the Floor
The floor of the anterior cranial fossa is uneven and is composed of three specific bones:
1.  **Frontal Bone:** Specifically, the orbital plate of the frontal bone.
2.  **Ethmoid Bone:** Specifically, the cribriform plate and the Crista galli. 
3.  **Sphenoid Bone:** Specifically, the lesser wings, the jugum sphenoidale (planum sphenoidale), and the prechiasmatic sulcus.

> **Mnemonic for the bones of the anterior cranial fossa floor:**
> **F**ast **E**lephants **S**print ( **F**rontal, **E**thmoid, **S**phenoid)

### Key Attachments and Relations
*   **Frontal Crest:** A median ridge projecting backwards from the frontal bone that provides attachment to the falx cerebri.
*   **Crista Galli:** A sharp upward projection of the ethmoid bone that also provides attachment for the falx cerebri.
*   **Orbital Surface of the Frontal Bone:** Forms the roof of the orbits and directly supports the frontal lobe of the brain.
*   **Anterior Clinoid Processes:** Located at the posterior limit of the fossa, these structures give attachment to the free margin of the [[Tentorium cerebelli]] (via the anterior petroclinoidal ligament). Each anterior clinoid process also covers the roof of the cavernous sinus and the paraclinoidal segment of the internal carotid artery.

### Foramina and Transmitting Structures
Several openings pierce the floor of the anterior cranial fossa, allowing the passage of crucial neurovascular structures.

| Foramen/Aperture | Transmitting Structures |
| :--- | :--- |
| **Foramen Cecum** | Emissary vein to the superior sagittal sinus |
| **Foramina of Cribriform Plate** | Rootlets of the Olfactory nerves |
| **Nasal Slit and Anterior Ethmoidal Foramen** | Anterior ethmoidal artery, anterior ethmoidal vein, and anterior ethmoidal nerve |
| **Posterior Ethmoidal Foramen** | Posterior ethmoidal artery, posterior ethmoidal vein, and posterior ethmoidal nerve |

> [!warning] Diagram Alert
> boundaries and foramina of the anterior cranial fossa from a superior view

### Nerve Supply of the Dura Mater
The dura mater lining the floor of the anterior cranial fossa is highly pain-sensitive. 
*   It is supplied **mostly** by the anterior ethmoidal nerve.
*   It is supplied **partly** by the maxillary nerve.

### Clinical Anatomy
*   **Basilar Skull Fractures:** A fracture involving the anterior cranial fossa may lead to severe bleeding and the discharge of [[Cerebrospinal fluid]] (CSF rhinorrhea) through the nose. 
*   **Black Eye (Periorbital Ecchymosis):** A fracture in this region often leads to the seepage of blood into the eyelid, producing a characteristic "black eye" because the overlying frontalis muscle has no bony origin to block the spread of the hematoma.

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
