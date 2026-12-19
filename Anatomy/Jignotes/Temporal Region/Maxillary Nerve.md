---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1151
---
# Maxillary Nerve

### Maxillary Nerve (V2)

The maxillary nerve is the purely sensory second division of the [[trigeminal nerve]]. It carries general somatic afferent fibers responsible for innervating the skin of the middle third of the face, the side of the nose, the lower eyelid, the upper lip, the maxillary teeth and gums, the mucous membrane of the palate, and the maxillary air sinus. 

> [!warning] Diagram Alert
> Course relations and branches of the maxillary nerve from the middle cranial fossa to the face

#### Course and Relations
*   **Origin:** The maxillary nerve arises from the convex anterior border of the trigeminal ganglion in the middle cranial fossa.
*   **Exit from Cranial Cavity:** It leaves the skull by passing forward through the foramen rotundum located in the greater wing of the sphenoid bone.
*   **Pterygopalatine Fossa:** Upon exiting the foramen rotundum, the nerve enters the upper part of the pterygopalatine fossa. 
*   **Orbit:** The nerve then passes forward through the inferior orbital fissure to enter the orbit.
*   **Infraorbital Canal:** Within the orbit, it continues as the infraorbital nerve, running along the floor of the orbit in the infraorbital groove and then through the infraorbital canal.
*   **Face:** It finally emerges on the anterior surface of the face through the infraorbital foramen, dividing into its terminal branches.

#### Branches and Distribution
The branches of the maxillary nerve are topographically divided based on the region in which they arise: the middle cranial fossa, the pterygopalatine fossa, the infraorbital canal, and the face. 

| **Region** | **Branch** | **Distribution / Function** |
| :--- | :--- | :--- |
| **Middle Cranial Fossa** | Meningeal branch | Supplies the dura mater of the middle cranial fossa. |
| **Pterygopalatine Fossa** | Ganglionic branches | Two stout branches that suspend and communicate with the [[pterygopalatine ganglion]] (Meckel's ganglion). |
| | Zygomatic nerve | Enters the orbit via the inferior orbital fissure and divides into the zygomaticotemporal and zygomaticofacial nerves. |
| | Zygomaticotemporal nerve | Supplies the skin of the anterior temple and carries postganglionic parasympathetic (secretomotor) fibers to the lacrimal gland. |
| | Zygomaticofacial nerve | Supplies the skin over the prominence of the cheek. |
| | Posterior superior alveolar nerve | Supplies the maxillary molar teeth, adjoining gums, and the mucous membrane of the maxillary sinus. |
| **Infraorbital Canal** | Middle superior alveolar nerve | Supplies the maxillary premolar teeth. |
| | Anterior superior alveolar nerve | Supplies the maxillary canine and incisor teeth, and the anterior wall of the maxillary sinus. |
| **On the Face** | Palpebral branches | Supply the skin of the lower eyelid. |
| | Nasal branches | Supply the skin of the side and ala of the nose. |
| | Labial branches | Supply the skin and mucous membrane of the upper lip. |

#### Clinical Anatomy
*   **Trigeminal Neuralgia (Tic Douloureux):** A condition characterized by excruciating, sudden, stabbing pain in the distribution area of the trigeminal nerve. When it affects the maxillary division, symptoms present predominantly in the upper jaw and cheek. For symptomatic relief, the nerve can be locally anesthetized directly at the foramen rotundum.
*   **Sneeze Reflex:** The maxillary nerve provides the general sensory innervation to the nasal mucous membrane and acts as the crucial afferent limb of the sneeze reflex. A lesion affecting the maxillary nerve will result in the loss of the sneeze reflex on that side.
*   **Maxillary Nerve Block:** Dental procedures involving the upper teeth and gums often require local anesthesia targeting the superior alveolar nerves (anterior, middle, and posterior) which are all derived from the maxillary nerve.

> **Mnemonic for the terminal facial branches of the Infraorbital Nerve (Maxillary Nerve):**
> **P**enguins **N**ever **L**ie 
> *   **P**alpebral (lower eyelid)
> *   **N**asal (side of nose)
> *   **L**abial (upper lip).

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
