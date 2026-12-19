---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1457
---

# Cochlea

### Functional Anatomy of the Cochlea

The cochlea is a snail-shaped, coiled tubular structure embedded within the bony labyrinth of the temporal bone. It functions as the primary sensory organ for hearing by converting mechanical sound waves into electrical action potentials that are transmitted to the [[central nervous system]].

> [!warning] Diagram Alert
> Cross-section of the cochlea showing the three scalae, Reissner's membrane, basilar membrane, the organ of Corti, and the stria vascularis

#### The Three Cochlear Compartments (Scalae)
The internal cavity of the cochlea is divided longitudinally into three distinct fluid-filled compartments. 

| Compartment | Alternate Name | Location | Boundaries | Fluid Type |
| :--- | :--- | :--- | :--- | :--- |
| **Scala vestibuli** | Vestibular duct | Superior chamber | Begins at the oval window; separated from scala media by Reissner's membrane. | Perilymph |
| **Scala media** | Cochlear duct | Middle chamber | Bounded superiorly by Reissner's membrane and inferiorly by the basilar membrane. | Endolymph |
| **Scala tympani** | Tympanic duct | Inferior chamber | Ends at the round window; separated from scala media by the basilar membrane. | Perilymph |

*   **Helicotrema:** The narrow apical opening where the scala vestibuli and scala tympani communicate and merge.

#### Cochlear Fluids
The distinct ionic composition of the inner ear fluids establishes an electrochemical gradient critical for sound transduction.
*   **Perilymph:** Fills the scala vestibuli and scala tympani. It resembles [[cerebrospinal fluid]] (CSF) and [[extracellular fluid]], characterized by **high Na+** and **low K+** concentrations.
*   **Endolymph:** Fills the scala media. It is secreted by the highly vascularized stria vascularis on the lateral wall of the cochlear duct. It is unique among extracellular fluids because it resembles intracellular fluid, characterized by **high K+** and **low Na+** concentrations. 
*   **Endocochlear Potential:** The endolymph maintains a strong positive electrical potential (approx. +80 mV) relative to the perilymph, creating a steep gradient that drives K+ into the hair cells upon mechanical stimulation.

### The [[Organ of Corti]]
The Organ of Corti is the highly specialized auditory sensory epithelium resting on the basilar membrane along the entire length of the scala media.

**1. Structural Components:**
*   **Hair cells:** The mechanoreceptor cells of the ear. They feature apical clusters of rod-shaped stereocilia (composed of actin filaments). 
*   **Tectorial membrane:** A thin, viscous, elastic, acellular gelatinous membrane overlying the Organ of Corti. The tallest stereocilia of the outer hair cells are embedded within this membrane.
*   **Supporting cells:** Include the rods of Corti (pillar cells), which form the central tunnel of Corti, and Deiters cells (phalangeal cells) that physically support the hair cells.
*   **Spiral ganglion:** Located within the modiolus (the central bony core of the cochlea). It houses the cell bodies of the sensory neurons of the auditory nerve (part of the vestibulocochlear nerve, CN VIII).

**2. Inner vs. Outer Hair Cells:**

| Feature | Inner Hair Cells | Outer Hair Cells |
| :--- | :--- | :--- |
| **Arrangement** | 1 single row | 3 parallel rows |
| **Quantity** | ~3,500 per cochlea | ~15,000 - 20,000 per cochlea |
| **Innervation** | Receive 90–95% of afferent auditory nerve fibers | Receive sparse afferent, but heavy efferent innervation (olivocochlear bundle) |
| **Tectorial Membrane** | Not embedded (or very loosely attached) | Tallest stereocilia are firmly embedded |
| **Primary Function** | Main sensory receptors responsible for actual sound perception | Act as a mechanical amplifier; contract and elongate to tune and amplify the movement of the basilar membrane |

### Mechanism of Sound Transduction
The conversion of mechanical sound waves into neural signals follows a highly coordinated sequence:

1. **Mechanical Transmission:** Sound waves vibrate the [[tympanic membrane]] -> energy is transferred and amplified by the [[auditory ossicles]] (malleus, incus, stapes) -> the footplate of the stapes pushes into the oval window.
2. **Fluid Wave Generation:** The plunging of the stapes sets up pressure waves in the perilymph of the scala vestibuli. These waves travel toward the helicotrema and pass into the scala tympani, ultimately dissipating at the round window (which bulges outward to relieve pressure).
3. **Membrane Displacement:** The pressure waves push the basilar membrane up and down.
4. **Shearing Force & Mechanotransduction:**
   * Because the basilar membrane and the tectorial membrane have different axes of rotation, the up-and-down movement creates a lateral shearing force.
   * This force bends the stereocilia on the apical surface of the hair cells.
   * Bending **toward the tallest stereocilium** applies tension to tip links -> mechanically opens **K+ channels**.
5. **Depolarization & Action Potential:**
   * Driven by the endocochlear potential, K+ rapidly enters the hair cell from the endolymph, causing **depolarization**.
   * Depolarization opens voltage-gated Ca2+ channels at the base of the cell.
   * Ca2+ influx triggers the exocytosis of [[Neurotransmitter Exocytosis|neurotransmitter]] vesicles (primarily glutamate) into the synaptic cleft.
   * The neurotransmitter stimulates the afferent endings of the auditory nerve, generating action potentials sent to the brain.
   * *Note:* Bending of stereocilia in the opposite direction (away from the tallest) closes the channels, causing hyperpolarization and stopping neurotransmitter release.

> [!warning] Diagram Alert
> Flowchart of the sound transduction pathway starting from the oval window movement to the generation of action potentials in the auditory nerve

### Tonotopic Mapping (Pitch Discrimination)
The basilar membrane acts as a highly sensitive pitch discriminator. Its mechanical properties change continuously from the base of the cochlea to the apex, determining which frequencies will cause maximal vibration (the "Place Principle").

*   **Base of the Cochlea (Near oval window):** The basilar membrane is **narrow and stiff**. High-frequency (high-pitch) sounds vibrate this region maximally.
*   **Apex of the Cochlea (Near helicotrema):** The basilar membrane is **wide and floppy (compliant)**. Low-frequency (low-pitch) sounds vibrate this region maximally.

> **Mnemonic:** 
> **"High Base, Low Apex"** 
> *Think of a guitar:* A tight, short string (Base) plays **High** notes. A loose, thick string (Apex) plays **Low** notes.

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
