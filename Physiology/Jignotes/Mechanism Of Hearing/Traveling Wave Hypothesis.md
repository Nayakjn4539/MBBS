---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1464
---
# Traveling Wave Hypothesis

The traveling wave hypothesis explains how sound waves are transmitted and discriminated within the [[inner ear]]. It describes the biomechanical propagation of sound energy along the basilar membrane of the [[cochlea]], translating physical vibrations into a topographical map of sound frequency (also known as the place principle or place coding).

#### Initiation of the Traveling Wave
*   **Mechanical Transfer:** The mechanical movements of the [[tympanic membrane]] and the [[auditory ossicles]] push the footplate of the stapes inward against the oval window.
*   **Fluid Displacement:** Because the cochlea is bounded on all sides by rigid bony walls and the perilymph fluid inside is incompressible, the inward movement of the stapes causes a corresponding outward bulging of the round window (covered by the secondary tympanic membrane).
*   **Membrane Deformation:** The initial effect of the sound wave entering the oval window is to cause the basilar membrane at the base of the cochlea to bend downward in the direction of the round window.
*   **Wave Generation:** The elastic tension built up in the basilar fibers during this downward bending initiates a fluid wave that "travels" along the basilar membrane towards the helicotrema, comparable to a pressure wave traveling along an arterial wall.

> [!warning] Diagram Alert
> Illustration showing the uncoiled cochlea with the stapes pushing on the oval window, generating a wave that travels along the basilar membrane towards the helicotrema and dissipates at the round window.

#### Propagation and Frequency Discrimination
As the traveling wave moves up the cochlea, its amplitude (height) initially increases until it reaches a specific maximum point, after which the wave energy drops off rapidly and dies out. 

*   **Resonant Frequency:** The distance the wave travels to reach its maximum height is strictly determined by the frequency of the sound vibrations. Each wave becomes strongest when it reaches the portion of the basilar membrane that possesses a **natural resonant frequency** equal to the incoming sound frequency.
*   **Energy Dissipation:** At this precise resonant point, the basilar membrane vibrates back and forth with such ease that the sound energy is entirely dissipated. The wave dies at this location and fails to travel any further along the membrane.

| Location on Basilar Membrane | Structural Characteristics | Sound Frequency Detected | Peak Amplitude Characteristics |
| :--- | :--- | :--- | :--- |
| **Base of the cochlea** (Near stapes and oval window) | Narrow and stiff | **High-frequency sounds** (High pitch) | Wave reaches maximum height early and drops off rapidly. |
| **Middle of the cochlea** | Intermediate width and stiffness | **Medium-frequency sounds** | Wave travels halfway before reaching maximum amplitude. |
| **Apex of the cochlea** (Near helicotrema) | Wide and floppy | **Low-frequency sounds** (Low pitch) | Wave travels almost the entire length of the cochlea before peaking. |

> **Mnemonic:** 
> **"High Base, Low Apex"** (or **HBLA**)
> Think of a guitar string: the tightest, stiffest part near the **Base** plays the **High** notes, while the loose, floppy end at the **Apex** plays the **Low** notes.

#### Activation of the Hair Cells
1.  **Maximal Stimulation:** When a sound wave of a specific pitch arrives, only the hair cells situated at the exact location of maximum membrane bowing are maximally stimulated.
2.  **Shearing Force:** The up-and-down vibration of the basilar membrane causes a shearing motion between the stereocilia of the hair cells and the overlying rigid tectorial membrane.
3.  **Transduction:** Bending of the stereocilia opens mechanosensitive ion channels, causing an influx of cations (primarily potassium from the endolymph) which depolarizes the cell to create a [[receptor potential]] (producing cochlear microphonics).
4.  **Neural Encoding:** This localized depolarization leads to the release of neurotransmitters, triggering [[Action Potential|action potentials]] in a fixed set of afferent fibers of the cochlear nerve (part of the vestibulocochlear nerve or CN VIII). Because specific frequencies stimulate specific fibers, the [[central nervous system]] maps pitch based on *which* fibers are firing (place coding).

> [!warning] Diagram Alert
> Graph depicting the vibration amplitude pattern of the basilar membrane for different sound frequencies (e.g., 8000 Hz, 1000 Hz, 200 Hz), showing the points of maximum amplitude shifting from the base to the apex as frequency decreases.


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
