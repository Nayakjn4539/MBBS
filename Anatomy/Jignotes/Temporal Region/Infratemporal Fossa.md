---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1139
---
# Infratemporal Fossa

The infratemporal fossa is an irregular, postmaxillary space situated deeply on the lateral side of the skull, below the zygomatic arch and deep to the ramus of the mandible.

#### Boundaries
The structural limits of the infratemporal fossa are defined by several bony landmarks of the skull:

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Anterior** | Posterior surface of the body of the maxilla. |
| **Roof (Superior)** | Infratemporal surface of the greater wing of the sphenoid bone. |
| **Medial** | Lateral pterygoid plate and pyramidal process of the palatine bone. |
| **Lateral** | Ramus of the mandible. |

> [!warning] Diagram Alert
> coronal section showing the boundaries and major contents of the infratemporal fossa

#### Contents
The infratemporal fossa is a densely packed neurovascular and muscular space. Its primary contents include:

*   **Muscles of Mastication:**
    *   Lateral pterygoid muscle.
    *   Medial pterygoid muscle.
    *   Lower tendon/fibers of the temporalis muscle.
*   **Arteries:**
    *   The [[Maxillary artery]] (first and second parts) and its branches.
*   **Veins:**
    *   The Pterygoid venous plexus, which surrounds the lateral pterygoid muscle.
*   **Nerves and Ganglia:**
    *   The Mandibular nerve (V3) and its motor and sensory branches.
    *   The Chorda tympani nerve (a branch of the facial nerve).
    *   The [[Otic ganglion]].

> **Mnemonic for Sensory Branches of the Mandibular Nerve (V3) in the Infratemporal Fossa:**
> *Buccaneers Are Inferior Linguists*
> *   **B**uccal
> *   **A**uriculotemporal
> *   **I**nferior alveolar
> *   **L**ingual

> **Mnemonic for Nerves Related to the Mandible:**
> *M3LIA*
> *   **M3** - Masseteric nerve, Mental nerve, Nerve to Mylohyoid
> *   **L** - Lingual nerve
> *   **I** - Inferior alveolar nerve
> *   **A** - Auriculotemporal nerve

#### Communications
The infratemporal fossa serves as a critical anatomical crossroad, communicating with multiple adjacent spaces through various fissures and foramina:
*   **Temporal Fossa:** Communicates superiorly through the gap deep to the zygomatic arch.
*   **Orbit:** Communicates anteriorly through the inferior orbital fissure.
*   **Pterygopalatine Fossa:** Communicates medially through the pterygomaxillary fissure.
*   **Middle Cranial Fossa:** Communicates superiorly/intracranially via the foramen ovale and foramen spinosum.

#### Clinical Anatomy
*   **Infection Spread via Pterygoid Venous Plexus:** The pterygoid venous plexus communicates with the cavernous sinus via emissary veins. Infections originating in the dangerous area of the face or the infratemporal fossa can spread retrogradely through these valveless veins, potentially causing life-threatening cavernous sinus thrombosis. 
*   **Extradural (Epidural) Hemorrhage:** The middle meningeal artery (a branch of the maxillary artery located within the infratemporal fossa) enters the cranial cavity through the foramen spinosum. Damage to this artery within the cranial cavity (often at the pterion) can lead to a rapid and fatal extradural hematoma.
*   **Mandibular Nerve Block:** The buccal branch of the mandibular nerve is frequently anesthetized during dental procedures as it supplies the gingiva on the buccal side of the lower molar teeth.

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
