---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1466
---

# Transduction of Sound Waves

### Overview of Sound Transduction

The transduction of sound waves into electrical impulses is a highly specialized mechanotransduction process that occurs within the [[inner ear]]. The core of this mechanism lies in the [[Organ of Corti]], which rests on the basilar membrane and contains specialized [[mechanoreceptors]] known as hair cells.

> [!warning] Diagram Alert
> Cross-section of the Organ of Corti showing the basilar membrane, inner and outer hair cells, stereocilia, tectorial membrane, and the process of tip-link stretching to open potassium channels

### The Fluid Compartments and Electrical Gradients

The [[cochlea]] consists of three fluid-filled compartments. The electrochemical gradients between these fluids provide the driving force for transduction:

*   **Scala Vestibuli & Scala Tympani**: Filled with perilymph.
*   **Scala Media (Cochlear Duct)**: Filled with endolymph.

| Fluid | Location | Primary Cation | Electrical Potential | Secreted By |
| :--- | :--- | :--- | :--- | :--- |
| **Endolymph** | Scala media | High [[potassium]] (K+) (~145 mM), Low Na+ | +80 mV (relative to perilymph) | Stria vascularis |
| **Perilymph** | Scala vestibuli, Scala tympani | High [[sodium]] (Na+), Low K+ | 0 mV | Ultrafiltrate of [[Blood\|blood plasma]] |

> **Mnemonic:** 
> *In the **END**, it's **O.K.*** (Endolymph = High **K**+) 
> *At the **PERI**meter? **NA**h.* (Perilymph = High **Na**+)

The resting membrane potential of the hair cells is approximately -60 mV. Because the endolymph bathing the apical stereocilia is +80 mV, there is a massive **140 mV electrochemical driving force** pulling potassium ions into the cell upon channel opening. 

### Step-by-Step Mechanism of Transduction

#### 1. Mechanical Transmission (The Traveling Wave)
*   Sound waves strike the [[tympanic membrane]] and are amplified by the [[auditory ossicles]] (malleus, incus, stapes).
*   The footplate of the stapes plunges into the oval window, displacing the perilymph in the scala vestibuli.
*   This pressure displacement creates a **traveling wave** that pushes down on the Reissner membrane and subsequently the basilar membrane.
*   The vibration of the basilar membrane causes a shearing motion between the hair cells resting on it and the overlying rigid tectorial membrane.

#### 2. Stereocilia Deflection and Tip Links
*   The apical surface of each hair cell contains a bundle of stereocilia arranged in stair-step order of increasing height.
*   The tips of adjacent stereocilia are connected by fine, thread-like protein tethers called **tip links**.
*   When the basilar membrane deflects upward, the stereocilia are bent **towards the tallest stereocilium** (the kinocilium-like edge).
*   This physical bending acts as a microscopic lever, pulling the tip links taut.

#### 3. Depolarization (Excitation)
*   The mechanical tension on the tip links physically pulls open mechanosensitive ion channels at the tips of the stereocilia.
*   Because of the enormous electrical gradient (140 mV), **potassium ions (K+)** rush *inward* from the endolymph into the hair cell.
*   The influx of positive charge causes **depolarization** of the hair cell membrane, creating a graded [[receptor potential]].
*   *Note on Adaptation:* [[Calcium|Calcium ions]] (Ca2+) also enter through these channels and bind to them, causing a rapid structural adaptation that changes the opening probability of the channel, preventing continuous over-stimulation.

#### 4. Neurotransmitter Release
*   The depolarization spreads to the basolateral membrane of the hair cell, triggering the opening of **voltage-gated [[Methods of Transport Across cell Membrane|calcium channels]]**.
*   Calcium influx mediates the exocytosis of synaptic vesicles containing the excitatory neurotransmitter **glutamate**.
*   Glutamate crosses the synaptic cleft and binds to receptors on the afferent nerve terminals of the **cochlear nerve** (a branch of the vestibulocochlear nerve, CN VIII), initiating an [[action potential]] that travels to the brainstem.

#### 5. Repolarization / Hyperpolarization
*   When the basilar membrane moves downward, the stereocilia bend **away from the tallest stereocilium**.
*   The tip links slacken, and the mechanosensitive ion channels snap completely closed.
*   This halts the influx of K+, and the continued efflux of K+ through basolateral channels into the perilymph causes the hair cell to **hyperpolarize**, stopping glutamate release.

### Role of Hair Cell Types

*   **Inner Hair Cells**: Numbering about 3,500, these are the true sensory receptors. They form synapses with 90-95% of the afferent auditory nerve fibers. Their primary role is the **sensory transduction** of sound into neural signals.
*   **Outer Hair Cells**: Numbering about 20,000, these contain the motor protein prestin. They contract and elongate in response to changes in membrane potential (electromotility), acting as a **cochlear amplifier** to increase the amplitude and frequency-tuning of the basilar membrane vibrations.

### Cochlear Microphonic vs. Action Potential

The electrical response of the hair cells summates to produce a macroscopic potential known as the cochlear microphonic (CM), which can be recorded extracellularly. It differs significantly from the action potential (AP) generated in the auditory nerve.

| Feature | Cochlear Microphonic (CM) | Action Potential (AP) |
| :--- | :--- | :--- |
| **Origin** | Summated receptor potentials of hair cells (mostly outer hair cells) | Afferent fibers of the cochlear nerve |
| **Nature of Potential** | Graded, oscillatory potential | All-or-none spike |
| **Threshold** | No threshold | Has a definitive firing threshold |
| **Refractory Period** | Absent | Present (absolute and relative) |
| **Response to Stimulus** | Mimics the exact waveform and frequency of the acoustic stimulus | Follows firing rates; phase-locks only at lower frequencies |
| **Masking** | Cannot be masked by background noise | Can be completely masked by broad-spectrum noise |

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
