---
status: pending
tags: []
subject: Physiology
topic: Sensory Abnormalities
up: 1215
---


# Somatosensory Evoked Potentials (SEP)

Somatosensory evoked potentials (SEPs) are electrical responses recorded from the nervous system that are elicited by the stimulation of specific sensory pathways. They are a critical diagnostic and electrophysiological tool used to assess the functional integrity of the body's sensory networks.

### Mechanism and Recording Technique
*   **Signal Amplitude:** Evoked potentials are inherently very small in magnitude, especially when compared to the larger, ongoing background EEG waves (electroencephalographic waves).
*   **Signal Averaging:** Because of their minute size, the appearance of SEPs must be enhanced and extracted from background noise using a technical process known as signal averaging.
    *   The specific sensory stimulation is repeated multiple times.
    *   The [[electroencephalogram]] recordings taken during each trial are electronically averaged.
    *   Because the evoked potential occurs at a strictly fixed time interval after the stimulus is applied, these specific responses summate and become visible.
    *   Conversely, background EEG components that have a random temporal association with the stimulus cancel each other out during the averaging process.

> [!warning] Diagram Alert
> schematic showing the signal averaging process filtering out random background EEG waves to reveal a distinct, summated somatosensory evoked potential waveform

### Clinical Significance and Anatomical Utility
SEPs are primarily utilized to detect, map, and localize abnormalities within the sensory tracts. 

*   **Target Nerve Fibers:** SEPs specifically demonstrate defects in the conduction of large diameter fibers (which carry modalities like discriminative touch, vibration, and proprioception).
*   **Anatomical Pathway Assessment:** They evaluate the neural axis at multiple sequential levels, mapping the electrical transmission sequentially through the:
    1.  Peripheral nerves
    2.  Brain stem
    3.  [[Thalamus]]
    4.  Cerebral cortex
*   **Lesion Localization:** The most significant clinical value of SEPs is their ability to help physicians distinctly differentiate whether a sensory defect originates in the peripheral conductive pathway or the central conductive pathway.

### Differentiating Sensory Pathway Defects

| Feature | Peripheral Conductive Pathway | Central Conductive Pathway |
| :--- | :--- | :--- |
| **Anatomical Structures** | Peripheral nerves, dorsal root ganglia | Spinal cord, brain stem, thalamus, somatosensory cortex |
| **Diagnostic Role of SEP** | Detects conduction delays, slowing, or blocks before the signal enters the central neuraxis | Detects conduction delays or blocks after the signal enters the [[central nervous system]] |

> **Mnemonic:** 
> **SEP** helps you **SEP**arate peripheral from central sensory lesions!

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
