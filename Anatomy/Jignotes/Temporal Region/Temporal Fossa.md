---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1138
---
# Temporal Fossa

### Boundaries of the Temporal Fossa
*   **Superior:** Superior temporal line.
*   **Inferior:** Upper border of the zygomatic arch (laterally) and the infratemporal crest of the greater wing of the sphenoid bone (medially). 
    *   *Note:* Deep to the zygomatic arch, the temporal fossa communicates directly with the infratemporal fossa.
*   **Anterior:** Zygomatic bone and parts of the frontal and sphenoid bones. This bony anterior wall completely separates the temporal fossa from the orbit.
*   **Posterior:** Inferior temporal line and the supramastoid crest.

### Floor of the Temporal Fossa
The floor is formed by the articulating surfaces of four flat bones of the skull. It provides a broad foundational surface for the attachment of the Temporalis muscle. 
*   **Bones forming the floor:**
    1.  Frontal bone
    2.  Parietal bone
    3.  Temporal bone (squamous part)
    4.  Sphenoid bone (greater wing)

**The Pterion**
In the anterior part of the floor, these four bones adjoin each other to form a prominent H-shaped suture known as the Pterion.
*   **Location:** Situated approximately 4 cm above the midpoint of the zygomatic arch and 2.5 cm behind the frontozygomatic suture.
*   **Deep Relations:** The stem of the lateral sulcus of the brain (Sylvian point), the middle meningeal vein, and the anterior division of the middle meningeal artery.

> **Mnemonic for the bones forming the Pterion:**
> **P**rotect **T**he **S**kull **F**ast!
> **P**arietal, **T**emporal, **S**phenoid, **F**rontal

### Contents of the Temporal Fossa
| Structure Type | Specific Anatomical Content |
| :--- | :--- |
| **Muscle** | Temporalis muscle |
| **Arteries** | Deep temporal arteries (branches of the maxillary artery), Middle temporal artery (branch of the superficial temporal artery), Zygomaticotemporal artery |
| **Nerves** | Deep temporal nerves (motor supply to the temporalis), Zygomaticotemporal nerve |

### Temporal Fascia
A thick, strong aponeurotic sheet that roofs over the temporal fossa, covering the temporalis muscle.
*   **Superior Attachment:** Single-layered, attaching to the superior temporal line.
*   **Inferior Attachment:** Above the zygomatic arch, it splits into two distinct layers that attach to the inner and outer lips of the upper border of the zygomatic arch.
*   **Contents between the split layers:** A small gap containing fat, a branch of the superficial temporal artery, and the zygomaticotemporal nerve.
*   **Superficial Relations:** Receives an expansion from the epicranial aponeurosis. It gives origin to the auricularis anterior and superior muscles. Superficial to the fascia lie the superficial temporal vessels, the auriculotemporal nerve, and the temporal branch of the facial nerve.
*   **Deep Relations:** The deep surface of the fascia provides origin to some of the superficial muscle fibres of the temporalis.

> [!warning] Diagram Alert
> lateral view of the skull showing the boundaries of the temporal fossa, the H-shaped pterion, and the attached temporalis muscle covered by temporal fascia

### Clinical Anatomy
*   **Pterion Fracture:** The pterion represents an exceptionally thin part of the skull. It is a critical surgical and clinical landmark because the anterior division of the middle meningeal artery lies immediately deep to it. 
*   **Epidural Hematoma:** In roadside accidents or direct trauma to the side of the head, a fracture at the pterion can easily rupture this artery, leading to a life-threatening extradural haemorrhage.
*   **Clinical Presentation:** The accumulating blood clot compresses the underlying motor area of the cerebral cortex, resulting in hemiplegia (paralysis) on the opposite (contralateral) side of the body. Emergency surgical decompression via trephining is required to evacuate the clot. 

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
