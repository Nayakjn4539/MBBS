---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1451
---

# Middle Ear Cavity

### Functional Anatomy of the Middle Ear Cavity

The middle ear cavity (also known as the tympanic cavity) is a rectangular, air-filled compartment located within the temporal bone. It acts as an acoustic transformer, transferring sound energy from the air-filled external environment to the fluid-filled inner ear.

> [!warning] Diagram Alert
> anatomy of the middle ear cavity showing the four walls, tympanic membrane, auditory ossicles, and the opening of the Eustachian tube

#### Boundaries of the Middle Ear
The middle ear cavity is lined by [[Simple diffusion|epithelial cells]] and consists of four walls, a roof, and a floor:

| Wall | Anatomical Structures & Features | Clinical Significance |
| :--- | :--- | :--- |
| **Lateral Wall** | Formed by the [[tympanic membrane]] (eardrum) which separates the [[external ear]] from the [[middle ear]]. | Primary receptor for external sound waves. |
| **Medial Wall** | Contains two small membrane-covered openings: the oval window and the round window (enclosed by the flexible secondary tympanic membrane). Separates the middle ear from the internal ear. | Point of sound transmission into the perilymph of the [[cochlea]]. |
| **Anterior Wall** | Opens to the exterior (specifically into the [[nasopharynx]]) via the [[Eustachian tube]] (auditory tube). | Equalizes pressure between the middle ear and the atmosphere. |
| **Posterior Wall** | Communicates with the mastoid air cells (air cavities in the mastoid process) through a space called the tympanic antrum. | Spread of middle ear infections can lead to **mastoiditis**. |

#### Contents of the Middle Ear

**1. [[Auditory Ossicles]]**
The middle ear cavity contains a chain of three tiny bones that mechanically link the tympanic membrane to the oval window.
*   **Malleus (Hammer):** The manubrium (handle) of the malleus is firmly attached to the back of the tympanic membrane. Its head attaches to the wall of the middle ear, and its short process articulates with the incus.
*   **Incus (Anvil):** The middle ossicle that articulates with both the malleus and the stapes.
*   **Stapes (Stirrup):** The footplate of the stapes is attached to the walls of the oval window by an annular ligament.

> **Mnemonic:** To remember the order of the ossicles from lateral to medial, use **MIS**:
> **M**alleus → **I**ncus → **S**tapes

**2. Skeletal Muscles**
Two small muscles regulate the movement of the auditory ossicles to prevent damage from loud noises (the [[tympanic reflex]]):
*   **Tensor tympani muscle:** Contraction pulls the manubrium of the malleus medially, decreasing the vibrations of the tympanic membrane.
*   **Stapedius muscle:** Contraction pulls the footplate of the stapes out of the oval window.

#### Functions of the Middle Ear

1. **Sound Reception and Transmission:** Receives sound waves via the tympanic membrane and transmits them through the ossicular chain to the [[inner ear]]. 
2. **[[Impedance Matching]] (Sound Amplification):** Fluid in the cochlea has greater inertia than air, requiring more force for vibration. The middle ear amplifies sound force primarily because the surface area of the tympanic membrane ($50 \text{ mm}^2$) is much larger than that of the oval window ($3 \text{ mm}^2$)—a ratio of 17:1. This concentrates the total force, increasing the pressure 17 times as it reaches the oval window. 
3. **Pressure Equalization:** The Eustachian tube connects the middle ear to the nasopharynx. It is usually closed but opens during swallowing, chewing, or yawning to equilibrate middle ear pressure with atmospheric pressure, allowing the tympanic membrane to vibrate properly.
4. **Protective Function (Tympanic Reflex):** Contraction of the middle ear muscles protects the cochlea from damage by loud, continuous sounds, improves sound transmission in the frequency range of voice communication, and suppresses self-generated sounds.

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
