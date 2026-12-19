---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1239
---

# Spatial Summation 1

### Spatial Summation

[[Spatial summation]] is a fundamental neurophysiological mechanism by which the central nervous system integrates multiple concurrent synaptic inputs. It refers to the phenomenon where simultaneous stimuli applied to different spatial locations (different presynaptic fibers) combine their effects on a single postsynaptic neuron or nerve tract to produce a unified response, such as a large postsynaptic potential or an increase in overall signal intensity. 

#### Mechanism at the Synaptic Level
In a neural circuit, a single presynaptic neuron typically produces an Excitatory Postsynaptic Potential (EPSP) that is only a fraction of a millivolt—far too small to reach the firing threshold of the target cell. 
*   **Simultaneous Activation:** When multiple presynaptic terminals located at different sites on the dendritic tree or soma are stimulated at the exact same time, their individual EPSPs spread along the membrane.
*   **Electrotonic Spread & Length Constant:** The ability of these localized potentials to summate depends heavily on the length constant of the postsynaptic cell. If the length constant is long, the depolarization can spread to the axon hillock (the initial segment or trigger zone) with minimal decrement.
*   **Action Potential Generation:** When these spatially separated EPSPs converge at the axon hillock, their amplitudes summate. If the combined depolarization reaches or exceeds the threshold (usually about -55 mV), an [[action potential]] is triggered.

> [!warning] Diagram Alert
> Mechanism of spatial summation showing multiple presynaptic neurons synapsing on a single postsynaptic neuron and their combined EPSPs reaching threshold at the axon hillock

#### Signal Intensity Transmission in Nerve Tracts
In the context of transmitting sensory signals (such as pain or touch) from the periphery to the [[central nervous system]], spatial summation is used to convey increasing signal intensity.
*   **Parallel Fiber Recruitment:** As the strength of a stimulus increases, it activates progressively greater numbers of parallel nerve fibers.
*   **Receptive Fields:** A single sensory nerve fiber (e.g., a pain fiber) branches into hundreds of free nerve endings covering a specific receptive field. The endings are densely packed in the center and sparse at the periphery.
*   **Strong vs. Weak Stimuli:** A pinprick in the center of a receptive field intensely stimulates that specific pain fiber. A stronger stimulus will not only maximize the firing of the central fiber but will also spill over to recruit the overlapping peripheral endings of adjacent nerve fibers, transmitting a massive, summated signal to the spinal cord.

#### Related Phenomena: Spatial Facilitation and Occlusion
When studying spinal and supraspinal reflexes, stimulating multiple afferent nerves can reveal complex neuronal pool dynamics based on spatial summation:
*   **Spatial Facilitation:** If two separate afferent nerve branches (A and B) are stimulated simultaneously, their combined EPSPs may bring neurons in the subliminal fringe (neurons that were only partially depolarized) to threshold. The resulting reflex response is *greater* than the sum of the responses to A and B stimulated individually.
*   **Occlusion:** Conversely, if the stimulated nerve branches share a highly overlapping discharge zone, simultaneous maximal stimulation of both branches will result in a reflex response that is *less* than the sum of their individual responses. This occurs because the common motor neurons are already maximally excited by either stimulus alone.

#### Comparison: Spatial vs. Temporal Summation

| Feature | Spatial Summation | [[Temporal Summation]] |
| :--- | :--- | :--- |
| **Definition** | Summation of potentials from **multiple presynaptic neurons** firing simultaneously. | Summation of potentials from a **single presynaptic neuron** firing repeatedly and rapidly. |
| **Key Determinant** | Highly dependent on the length constant of the postsynaptic membrane. | Highly dependent on the time constant of the postsynaptic membrane. |
| **Mechanism of Intensity** | Recruits an increasing number of **parallel nerve fibers**. | Increases the **frequency of action potentials** along a single fiber. |

#### Mnemonic
To easily remember the difference between Spatial and Temporal summation:
**SPACE** = **S**imultaneous **P**otentials **A**rriving at **C**onverging **E**ndings (Multiple spaces/synapses firing at once).
**TIME** (Temporal) = **T**witching **I**n **M**illisecond **E**ntervals (One synapse firing repeatedly over time).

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
