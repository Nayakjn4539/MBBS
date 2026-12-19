---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1458
---

# Organ of Corti

### Location and General Features
The Organ of Corti is the highly specialized sense organ responsible for hearing. It acts as the mechanotransducer, converting the mechanical energy of sound waves into electrical signals for the [[central nervous system]].
* **Anatomical Position:** It sits on the basilar membrane within the scala media (also known as the cochlear duct) of the [[cochlea]] in the [[inner ear]]. It extends from the apex to the base of the cochlea.
* **Fluid Environment:** The apical surfaces of its cells are bathed in endolymph, a unique fluid secreted by the stria vascularis that possesses a highly positive electrical potential (+80 mV) and a high concentration of potassium (K+).

### Cellular Structure of the Organ of Corti

> [!warning] Diagram Alert
> Cross-section of the cochlea showing the Organ of Corti resting on the basilar membrane, the tectorial membrane above it, the arrangement of inner and outer hair cells, the tunnel of Corti, and the associated supporting cells.

#### 1. The Hair Cells (Auditory Receptors)
The primary sensory receptors of the Organ of Corti are called hair cells. They feature rod-shaped processes called stereocilia projecting from their apical surfaces. These cells are anatomically and functionally divided into two distinct groups:

| Feature | Inner Hair Cells | Outer Hair Cells |
| :--- | :--- | :--- |
| **Arrangement** | Single row (medial to the tunnel of Corti) | Three rows (lateral to the tunnel of Corti) |
| **Quantity** | Approximately 3,500 per cochlea | Approximately 20,000 per cochlea |
| **Relationship to Tectorial Membrane** | Stereocilia do not physically embed in the membrane | Tips of the tallest stereocilia are firmly embedded in the membrane |
| **Primary Function** | Main sensory receptors transmitting acoustic information to the brain | Act as an "adaptation motor" to amplify and tune the vibrations of the basilar membrane |
| **Neural Innervation** | Innervated by 90-95% of the afferent fibers of the auditory nerve | Receive predominantly efferent motor fibers (olivocochlear bundle) |

**Mnemonic:** To easily remember the rows of hair cells, think **"1 IN, 3 OUT"** (1 row of Inner hair cells, 3 rows of Outer hair cells).

#### 2. Supporting Structures and Cells
The hair cells rely on an intricate architecture of supporting cells and membranes to maintain their structural integrity and function:
* **Tectorial Membrane:** A thin, viscous, and elastic membrane overlaying the hair cells. It is crucial for generating the mechanical shearing force that bends the stereocilia during sound stimulation.
* **Reticular Lamina:** A tough, membrane-like structure pierced by the apical processes of the hair cells, anchoring them firmly in place.
* **Pillar Cells (or Rods of Corti):** Strong, supportive cells that angle toward each other to form a triangular space known as the tunnel of Corti. This tunnel physically separates the inner hair cells from the outer hair cells.
* **Deiters Cells (Outer Phalangeal Cells):** Supporting cells that cup the bases of the outer hair cells.
* **Inner Phalangeal Cells:** Specialized supporting cells that cradle the inner hair cells.

#### 3. Neural Connections
* **Spiral Ganglion:** Located within the modiolus (the central bony core around which the cochlea winds). It contains the cell bodies of the primary sensory neurons that arborize around the bases of the hair cells.
* **Auditory Nerve (Cochlear Nerve):** Formed by the axons of the spiral ganglion neurons. It carries the generated action potentials out of the inner ear to the [[cochlear nuclei]] in the brainstem.

### Mechanism of Sound Transduction

The process of converting mechanical sound waves into electrical impulses within the Organ of Corti proceeds through a highly coordinated physiological sequence:
1. **Mechanical Vibration:** Sound waves are transmitted through the [[auditory ossicles]] of the [[middle ear]] to the oval window, creating fluid pressure waves in the perilymph of the inner ear.
2. **Basilar Membrane Displacement:** The fluid waves cause the basilar membrane to vibrate up and down. Because the basilar membrane acts as a pitch discriminator, different sound frequencies vibrate maximally at different regions along its length.
3. **Shearing Force Generation:** As the basilar membrane moves, it creates a mechanical sliding (shearing) force between the hair cells and the overlying tectorial membrane.
4. **Bending of Stereocilia:** This shearing force deflects the stereocilia on the apical surface of the hair cells.
5. **Depolarization and Repolarization:**
    *   **Depolarization:** Bending of the stereocilia toward the tallest cilium stretches structural "tip links," which mechanically open cation channels. Driven by the high K+ gradient of the surrounding endolymph, K+ rushes *into* the cell, causing it to depolarize.
    *   **Hyperpolarization:** Bending of the stereocilia in the opposite direction relaxes the tip links, closing the channels and hyperpolarizing the cell.
6. **Neurotransmitter Release:** Depolarization triggers voltage-gated calcium channels at the base of the hair cells to open. The resulting influx of calcium mediates the exocytosis of neurotransmitters (predominantly glutamate) into the synaptic cleft.
7. **Action Potential Generation:** The neurotransmitter binds to receptors on the afferent nerve endings of the spiral ganglion neurons, generating action potentials that travel along the auditory nerve to the auditory cortex for interpretation.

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
