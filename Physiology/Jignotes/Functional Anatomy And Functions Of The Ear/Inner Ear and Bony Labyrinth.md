---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1456
---

# Inner Ear and Bony Labyrinth

### Functional Anatomy of the Inner Ear

The [[inner ear]] is housed deep within the temporal bone and is responsible for the dual functions of hearing and equilibrium. It consists of a complex system of interconnecting cavities and tubes known as the labyrinth. The labyrinth is broadly divided into two main components: the bony labyrinth and the membranous labyrinth. 

> [!warning] Diagram Alert
> Structure of the inner ear showing the bony labyrinth, semicircular canals, vestibule, and cochlea

#### 1. The Bony Labyrinth
The bony labyrinth is a series of cavities within the petrous part of the temporal bone. It provides a rigid protective casing for the delicate membranous structures inside.
*   **Components:** It consists of three parts: the [[cochlea]] (anterior), the vestibule (central), and the [[semicircular canals]] (posterior).
*   **Fluid:** It is filled with perilymph.
*   **Windows:** It communicates with the [[middle ear]] via two membrane-covered openings: the oval window (connected to the stapes) and the round window (closed by the secondary tympanic membrane).

#### 2. The Membranous Labyrinth
The membranous labyrinth is a continuous system of ducts and sacs suspended within the bony labyrinth. 
*   **Components:** It consists of the cochlear duct (within the cochlea), the [[utricle]] and [[saccule]] (within the vestibule), and the semicircular ducts (within the semicircular canals).
*   **Fluid:** It is filled with endolymph.

### Fluids of the Inner Ear

The inner ear contains two distinct fluids with entirely different ionic compositions, which are critical for generating the electrical potentials needed for sensory transduction.

| Fluid Feature | Perilymph | Endolymph |
| :--- | :--- | :--- |
| **Location** | Fills the space between the bony and membranous labyrinth (e.g., scala vestibuli, scala tympani) | Fills the inside of the membranous labyrinth (e.g., scala media) |
| **Composition** | High Na⁺, Low K⁺ (Similar to extracellular fluid / plasma) | High K⁺, Low Na⁺ (Similar to intracellular fluid) |
| **Production source** | Transudate of blood plasma and cerebrospinal fluid | Secreted by the stria vascularis in the cochlea |
| **Role** | Conducts mechanical sound waves | High K⁺ creates a strong electrochemical gradient essential for depolarizing hair cells |

> **Mnemonic:** **P**erilymph = **P**lasma (High Sodium). **E**ndolymph = **E**xtra Potassium (High Potassium).

### Structure of the Cochlea

The cochlea is a coiled, snail shell-like bony tube wrapped around a central bony core called the modiolus. It is dedicated to the sense of hearing. Internally, the cochlea is divided into three fluid-filled parallel compartments (scalae):

1.  **Scala Vestibuli**: The superior chamber, beginning at the oval window and filled with perilymph.
2.  **Scala Tympani**: The inferior chamber, ending at the round window and also filled with perilymph. 
    *   *Note:* The scala vestibuli and scala tympani communicate at the apex of the cochlea through a small opening called the helicotrema.
3.  **Scala Media (Cochlear Duct)**: The middle chamber, a part of the membranous labyrinth filled with endolymph. 

The boundaries separating these compartments are crucial membranes:
*   **Reissner's membrane (Vestibular membrane):** Separates the scala vestibuli from the scala media.
*   **Basilar membrane:** Separates the scala media from the scala tympani. This membrane supports the sensory organ of hearing.

> [!warning] Diagram Alert
> Cross-section of the cochlea showing the scala vestibuli, scala media, scala tympani, Reissner's membrane, basilar membrane, and Organ of Corti

### The Organ of Corti

The [[Organ of Corti]] is the highly specialized sensory receptor structure for hearing, situated on the basilar membrane within the scala media. 

*   **Hair Cells**: The sensory mechanoreceptors. Their apical surfaces possess stereocilia.
    *   **Inner hair cells**: Form a single row (approx. 3,500 cells). They are the primary sensory receptors that transmit acoustic information to the brain via the auditory nerve.
    *   **Outer hair cells**: Form three rows (approx. 20,000 cells). They act as cochlear amplifiers, containing motor proteins (like prestin) that contract and elongate to enhance and tune the movement of the basilar membrane.
*   **Tectorial membrane**: An acellular, gelatinous membrane overlying the hair cells. The tips of the tallest stereocilia of the outer hair cells are embedded within it. When the basilar membrane vibrates, a shearing force is created between the hair cells and the tectorial membrane, leading to stereocilia bending and subsequent depolarization.
*   **Supporting cells**: These include Deiters cells (phalangeal cells) and pillar cells (rods of Corti) that provide structural support to the hair cells.
*   **Spiral ganglion**: Located within the modiolus, it houses the cell bodies of the primary afferent neurons (first-order neurons) that synapse with the bases of the hair cells.

### The Vestibular Apparatus

The [[vestibular apparatus]] is the sensory organ system responsible for detecting head position, linear acceleration, and rotational movement, which is essential for maintaining equilibrium and posture. 

#### 1. Semicircular Canals (Dynamic Equilibrium)
*   There are three mutually perpendicular semicircular canals (anterior, posterior, and horizontal) in each ear, allowing the detection of rotational (angular) acceleration in any 3D plane.
*   Each canal contains a membranous duct that dilates at one end to form the **ampulla**.
*   Within the ampulla is the **[[crista ampullaris]]**, the sensory receptor containing hair cells embedded in a gelatinous mass called the **cupula**.
*   When the head rotates, the inertia of the endolymph pushes against the cupula, bending the hair cells and triggering action potentials.

#### 2. Otolith Organs (Static Equilibrium & Linear Acceleration)
*   The vestibule contains two membranous sacs: the **utricle** and the **saccule**.
*   They contain sensory epithelia known as the **maculae**.
*   The maculae consist of hair cells projecting stereocilia and one large kinocilium into an overlying gelatinous layer, the **otolithic membrane**.
*   The otolithic membrane is embedded with dense calcium carbonate crystals called **otoliths** (or statoconia). 
*   **Function:** The heavy otoliths shift with gravity and linear acceleration (e.g., riding in a car or elevator), bending the underlying hair cells and relaying static head position and linear motion to the brain.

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
