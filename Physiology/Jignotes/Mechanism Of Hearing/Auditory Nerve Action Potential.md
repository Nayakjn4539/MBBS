---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1468
---

# Auditory Nerve Action Potential

### Mechanism of Generation of Auditory Nerve Action Potential

*   Transmission of sound waves causes vibrations of the Basilar membrane.
*   This physical vibration leads to the shearing and bending of Stereocilia on the apical surface of the inner Hair cells against the Tectorial membrane.
*   Bending *towards* the tallest stereocilium (kinocilium) mechanically opens Potassium channels at the tips of the stereocilia. 
*   Because the surrounding Endolymph is highly rich in [[Potassium]], K+ rushes into the cell, causing a rapid Depolarization known as the [[Receptor potential]].
*   This Depolarization triggers the opening of voltage-gated [[Ion channels and pores|Calcium channels]] at the base of the hair cell, allowing an influx of [[Calcium]].
*   The rise in intracellular calcium triggers the exocytosis of synaptic vesicles containing [[Glutamic acid|Glutamate]] (an excitatory neurotransmitter) into the synaptic cleft.
*   Glutamate binds to specific receptors on the afferent nerve terminals of the Spiral ganglion neurons, generating an excitatory postsynaptic potential.
*   When this potential reaches the threshold, it triggers an [[Action Potential]] that is propagated along the Auditory Nerve (eighth cranial nerve) to the Brainstem.

> [!warning] Diagram Alert
> flowchart showing sound wave transmission to inner hair cell depolarization and generation of an action potential in the auditory nerve

### Characteristics of the Auditory Nerve Action Potential

The Action Potential generated in the auditory nerve fibers possesses specific physiological properties that distinguish it from local receptor potentials:
*   **Latency:** There is a distinct delay (latency) between the application of the acoustic stimulus and the onset of the action potential.
*   **Refractory Periods:** Similar to other excitable tissues, the auditory nerve fibers have an Refractory Period and a Refractory Period, limiting the maximum rate of firing.
*   **Fatigability:** The auditory nerve fibers are subject to neural fatigue with repetitive or high-frequency stimulation.
*   **Polarity:** It is *always* recorded as a positive electrical deflection.
*   **Masking:** The Action Potential can be completely masked by introducing a broad-spectrum noise.

*Mnemonic to remember Action Potential features:* **FLARE**
*   **F**atigues easily 
*   **L**atency is present
*   **A**lways a positive deflection
*   **R**efractory periods are present
*   **E**xactly masked by broad-spectrum noise

### Comparison: Cochlear Microphonics vs. Action Potentials

The [[Cochlear Hair Cells#Cochlear Microphonics|Cochlear microphonics]] (CM) represent the summated, graded intracellular receptor potentials of many hair cells. They differ significantly from the all-or-none Action Potential (AP) of the auditory nerve. 

| Feature | Cochlear microphonics | Action Potential |
| :--- | :--- | :--- |
| **Latency** | No latency (generated instantaneously) | Has distinct latency |
| **Refractory Period** | No refractory period | Has refractory periods |
| **Timing of onset** | Occurs *before* the commencement of the action potential | Occurs *after* the CM |
| **High Frequency Response** | At high stimulus rates, the rate of CM formation is greater than the AP rate | Rate of AP generated is less compared to CM at high frequencies |
| **Fatigue** | Does not fatigue | Neurons exhibit fatigue |
| **Polarity** | Can be a positive or a negative deflection (mimics the stimulus wave polarity) | Always a positive deflection |
| **Masking** | Cannot be masked | Completely masked by a broad-spectrum noise |

### Encoding of Sound Features in the Auditory Nerve

The pattern of Action Potential firing in the Auditory Nerve encodes the physical attributes of the sound stimulus:

1.  **Frequency Encoding (Pitch):**
    *   **Place Principle:** The primary method for pitch discrimination. Different sound frequencies activate different sets of Auditory Nerve fibers based on their anatomical location along the Basilar membrane (the base responds to high frequencies; the apex responds to low frequencies).
    *   **Phase Locking (Volley Principle):** For lower frequency sounds (usually < 1 kHz), auditory nerve fibers fire action potentials perfectly in phase with the peaks of the sound wave.
2.  **Intensity Encoding (Loudness):**
    *   **Firing Rate:** Increased sound intensity leads to an increased amplitude of vibration on the Basilar membrane, causing a higher rate (frequency) of Action Potential firing in individual nerve fibers.
    *   **Spatial Summation (Recruitment):** Louder sounds activate a broader segment of the Basilar membrane, thereby recruiting a greater number of adjacent Auditory Nerve fibers to fire simultaneously.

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
