---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1187
---
# Middle Ear

### Overview of the Middle Ear
The middle ear, also known as the tympanic cavity, is a small, narrow space situated within the petrous part of the temporal bone. It is lined by ciliated columnar or cuboidal epithelium and acts as an essential relay and amplification station for sound waves travelling from the external to the internal ear. 

The middle ear cavity is often likened to a pistol in its sloping course: the trigger represents the tympanic cavity, the outlet corresponds to the auditory tube, and the handle represents the aditus to the mastoid antrum.

### Subdivisions
The cavity is vertically divided into two main regions relative to the [[tympanic membrane]]:
1. **Tympanic cavity proper:** The space directly opposite the tympanic membrane.
2. **Epitympanic recess:** The space situated above the level of the tympanic membrane, which houses the upper half of the malleus and the greater part of the incus.

> [!warning] Diagram Alert
> boundaries of the middle ear showing the six walls and their relations

### Boundaries (Walls of the Middle Ear)
The middle ear is shaped like a narrow box with six distinct walls:

| Wall | Name | Structural Features and Relations |
| :--- | :--- | :--- |
| **Roof** | Tegmental Wall | Formed by a thin plate of bone called the *tegmen tympani*. It separates the middle ear cavity from the middle cranial fossa and the temporal lobe of the brain. |
| **Floor** | Jugular Wall | Formed by a thin bony plate separating the cavity from the superior bulb of the internal jugular vein. It contains the tympanic canaliculus which transmits the tympanic branch of the glossopharyngeal nerve. |
| **Anterior** | Carotid Wall | Narrow wall separating the cavity from the internal carotid artery. Its uppermost part bears the opening of the canal for the tensor tympani muscle and the opening of the auditory tube. |
| **Posterior** | Mastoid Wall | Presents the aditus to the mastoid antrum (superiorly), the fossa incudis, and a hollow bony projection called the *pyramid* (which encloses the stapedius muscle and transmits its tendon). |
| **Lateral** | Membranous Wall | Formed mainly by the tympanic membrane. The upper part is formed by the squamous part of the temporal bone (lateral wall of the epitympanic recess). |
| **Medial** | Labyrinthine Wall | Separates the middle ear from the internal ear. Key features include the **Promontory** (produced by the basal turn of the cochlea), **Fenestra vestibuli** (oval window, closed by the base of the stapes), **Fenestra cochleae** (round window, closed by the secondary tympanic membrane), and prominences of the facial canal and lateral semicircular canal. |

### Contents of the Middle Ear
The middle ear is an air-filled space that contains bones, muscles, nerves, and vessels.

#### 1. Ear Ossicles
A chain of three miniature bones that transmit sound vibrations.
*   **Malleus (Hammer):** The largest and most laterally placed. Its handle is attached to the tympanic membrane, and its head articulates with the incus.
*   **Incus (Anvil):** Resembles a molar tooth. Its body articulates with the malleus, and its long process articulates with the stapes.
*   **Stapes (Stirrup):** Its base (footplate) is attached to the margins of the fenestra vestibuli (oval window) by the anular ligament.

> **Mnemonic for Middle Ear Bones:** 
> **MISs** 
> **M**alleus, **I**ncus, **S**tape**s**

#### 2. Muscles
*   **Tensor Tympani:** Arises from the cartilaginous auditory tube and greater wing of the sphenoid, inserting into the handle of the malleus. Supplied by the mandibular nerve (V3). It pulls the tympanic membrane medially, increasing its tension to dampen loud sounds.
*   **Stapedius:** Arises from the interior of the pyramid and inserts into the neck of the stapes. Supplied by the facial nerve (VII). It dampens excessive vibrations of the stapes.

#### 3. Nerves
*   **Chorda Tympani:** A branch of the facial nerve (VII) that traverses the middle ear between the incus and malleus. It carries taste fibers from the anterior two-thirds of the tongue and preganglionic parasympathetic fibers to the submandibular and sublingual glands.
*   **Tympanic Plexus:** Located on the promontory. Formed by the tympanic branch of the glossopharyngeal nerve (IX) and caroticotympanic nerves (sympathetic). It supplies the mucous membrane of the middle ear, auditory tube, and mastoid air cells, and gives off the lesser petrosal nerve.

#### 4. Vessels
*   **Arterial Supply:** Branches from the internal carotid, ascending pharyngeal, middle meningeal, and maxillary arteries.
*   **Venous Drainage:** Drains into the superior petrosal sinus and the pterygoid venous plexus.

### Functions of the Middle Ear
*   **Sound Transmission:** Transmits sound waves from the external ear to the internal ear via the ossicular chain.
*   **Amplification:** Increases the intensity of sound waves by approximately ten times, transforming air-borne vibrations into higher-force liquid-borne vibrations.
*   **Protection:** The tensor tympani and stapedius muscles mechanically dampen excessive vibrations to protect the internal ear.
*   **Pressure Equalization:** The auditory tube connects the middle ear to the nasopharynx, maintaining equal pressure on both sides of the tympanic membrane.

### Embryological Development
*   **Middle Ear Cavity & Auditory Tube:** Develop from the endodermal tubotympanic recess (derived from the dorsal part of the 1st and part of the 2nd [[pharyngeal pouches]]).
*   **Ossicles:** Malleus and incus develop from the mesoderm of the 1st pharyngeal arch (Meckel's cartilage). The stapes develops from the mesoderm of the 2nd pharyngeal arch (Reichert's cartilage).
*   **Muscles:** Tensor tympani derives from 1st arch mesoderm; stapedius derives from 2nd arch mesoderm.

### Clinical Anatomy
*   **Otitis Media:** Infection of the middle ear. In children, the auditory tube is shorter, wider, and straighter, allowing throat infections to easily ascend into the middle ear. Chronic inflammation can damage the ossicular chain and produce deafness.
*   **Spread of Infection:** Untreated middle ear infections can spread posteriorly into the mastoid antrum (mastoiditis) or superiorly through the tegmen tympani, leading to intracranial complications (e.g., meningitis or temporal lobe abscess).
*   **Hyperacusis:** Paralysis of the stapedius muscle (often due to facial nerve injury) dampens its protective reflex. Normal sounds appear painfully loud and distorted.
*   **Fracture of the Middle Cranial Fossa:** May break the tegmen tympani (roof of the middle ear) and rupture the tympanic membrane, resulting in bleeding and the discharge of cerebrospinal fluid (CSF) through the external ear.
*   **Referred Pain:** Pain from throat or tonsillar infections is frequently referred to the ear because both regions share sensory innervation from the glossopharyngeal nerve (IX).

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
