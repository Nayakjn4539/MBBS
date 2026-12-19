---
status: pending
tags: []
subject: Physiology
topic: Mechanism Of Hearing
up: 1467
---

# Cochlear Microphonic Potential

### Cochlear Microphonic Potential (CM)

The **cochlear microphonic potential** (CM) is a localized, non-propagated electrical response generated within the [[inner ear]]. It plays a critical step in the mechanism of hearing by acting as an intermediate receptor potential before the generation of a true [[action potential]] in the auditory nerve.

#### Definition and Origin
*   **Definition:** The cochlear microphonic potential represents the summated intracellular potentials of numerous hair cells responding simultaneously to an auditory stimulus. 
*   **Cellular Origin:** It is proposed to originate primarily from the **outer hair cells**. This is evidenced by the fact that the cochlear microphonic potential almost completely disappears following lesions that specifically destroy outer hair cells while sparing the inner hair cells.

#### Mechanism of Generation
*   **Instantaneous Generation:** It is generated almost instantaneously when an auditory stimulus reaches the ear.
*   **Current Flow:** The potential arises due to a massive, localized current flow across the apical surface of the hair cells, driven by a highly favorable electrical gradient between the endolymph and the intracellular fluid.
*   **Oscillatory Nature:** Every auditory stimulus produces a cochlear microphonic potential. It precisely mimics the pattern of vibration of the basilar membrane. Because it perfectly tracks these mechanical vibrations, the CM is an **oscillatory event** that shares the exact same frequency as the incoming sound wave.

> [!warning] Diagram Alert
> waveform recording showing a sound wave stimulus matching the exact oscillatory pattern of the cochlear microphonic potential alongside an auditory nerve action potential

#### Cochlear Microphonics vs. Action Potentials
The cochlear microphonic potential exhibits distinct physiological properties that differentiate it from a standard action potential generated in the auditory nerve fibers.

| Feature | Cochlear Microphonic Potential (CM) | Action Potential (AP) |
| :--- | :--- | :--- |
| **Latency** | Occurs instantaneously (has no latency). | Exhibits a distinct latency period. |
| **Refractory Period** | Possesses no refractory period. | Possesses absolute and relative [[refractory periods]]. |
| **Sequence of Events** | Occurs *before* the commencement of the action potential. | Occurs *after* the cochlear microphonic potential. |
| **Response to High Frequency** | At high stimulus rates, the rate of CM formation easily exceeds that of the AP. | The rate of AP generation is lower compared to CM due to limits imposed by the refractory period. |
| **Fatigability** | Does not experience neural fatigue. | Experiences neural fatigue over time. |
| **Polarity** | Can present as either a positive or a negative deflection (depends on the reversal of the stimulus polarity, e.g., from condensation-rarefaction to rarefaction-condensation). | Always presents as a positive deflection (standard depolarization). |
| **Masking** | Cannot be masked by background noise. | Completely masked by a broad-spectrum noise. |

#### Mnemonic for Properties of Cochlear Microphonics
To remember the unique characteristics of the cochlear microphonic potential, use the mnemonic **MACRON**:
*   **M** - No **M**asking (cannot be masked by noise)
*   **A** - **A**lternating polarity (can be a positive or negative deflection depending on the stimulus)
*   **C** - **C**ontinuous at high rates (does not fatigue, matches high frequency stimuli)
*   **R** - No **R**efractory period
*   **O** - **O**uter hair cells are the primary source
*   **N** - **N**o latency (instantaneous generation)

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
