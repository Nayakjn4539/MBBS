---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 69
---

# Local Potentials

### Definition and Concept
Local potentials (also known as Electrotonic potentials or Graded potentials) are localized, non-propagated fluctuations in the [[Resting membrane potential]] that occur in response to a weak or Subthreshold stimulus. Unlike action potentials, these voltage changes are confined to a small region of the [[Cell membrane]] and spread only over short distances before dying out.

### Generation of Local Potentials
The genesis of a Local potential heavily relies on the application of a stimulus that alters the distribution of ions but is too weak to elicit a full action potential.

*   **Stimulus Application:** When a chemical, mechanical, or electrical stimulus is applied to a receptor or synapse, it induces a localized disturbance in the ionic equilibrium across the Cell membrane.
*   **Ion Channel Activation:** The stimulus predominantly opens Ligand-gated ion channels, Mechanically-gated ion channels, or leaky channels rather than Voltage-gated ion channels.
*   **Ionic Flux:** The opening of these channels allows a limited influx or efflux of ions (e.g., sodium influx or potassium efflux), creating a small voltage change. 
*   **Types of Potential Changes:**
    *   **Depolarizing (Excitatory):** If the intracellular environment becomes less negative (e.g., via $Na^+$ influx), the response is called an excitatory or depolarizing local potential.
    *   **Hyperpolarizing (Inhibitory):** If an anodal current or inhibitory stimulus is applied, making the intracellular environment more negative, it produces an inhibitory or hyperpolarizing local potential.

> [!warning] Diagram Alert
> illustration showing the generation of depolarizing and hyperpolarizing local potentials in a neuron upon application of varying stimulus strengths

### Propagation (Electrotonic Conduction)
Unlike action potentials that are actively regenerated, Local potentials spread passively. 

*   **Passive Spread:** The movement of electrical charge along the membrane is driven by simple diffusion of ions and passive Local current flow. 
*   **Decremental Conduction:** As the signal moves away from the site of stimulation, the amplitude of the potential drops off rapidly. This occurs because the Neuronal membrane is "leaky," causing charges to dissipate into the [[Extracellular fluid]] through open ion channels.
*   **Exponential Decay:** The magnitude of the voltage change decays exponentially with both time and distance from the point of origin. 

### Properties of Local Potentials
To easily remember the defining characteristics of local potentials, use the mnemonic **GRADE**:

*   **G** – **Graded:** The amplitude of the potential is directly proportional to the magnitude (strength) of the applied stimulus.
*   **R** – **Reversible:** Once the stimulus is removed, the [[Membrane potential]] quickly returns to its baseline resting state.
*   **A** – **Additive (Summation):** Local potentials can be summated (added together). 
    *   *[[Temporal summation]]:* Repeated stimuli applied rapidly at the same site.
    *   *[[Spatial summation]]:* Multiple stimuli applied simultaneously at different adjacent sites.
*   **D** – **Decremental:** The signal dies out over short distances due to passive leakage of ions.
*   **E** – **Excitatory or Inhibitory:** They can be either depolarizing or hyperpolarizing depending on the channels activated. Furthermore, they strictly lack an Refractory Period or Refractory Period.

### Comparison: Graded Potential vs. Action Potential
Understanding the distinct differences between Local potentials and action potentials is highly relevant for neurophysiology examinations.

| Feature | Graded potential (Local Potential) | [[Action potential]] |
| :--- | :--- | :--- |
| **Amplitude** | Small (1–15 mV); varies with stimulus strength | Large (~100 mV); constant "All-or-None" response |
| **Duration** | Long (5–100 ms) | Short (1–2 ms in nerves) |
| **Summation** | Can be summated (Spatial and Temporal) | Cannot be summated |
| **Refractory Period** | Absent | Present (Absolute and Relative) |
| **Conduction** | Decremental (dies out with distance) | Non-decremental (propagates without losing strength) |
| **Nature of Change** | Can be depolarizing or hyperpolarizing | Always a large, depolarizing potential |
| **Channel Activation** | Mainly Ligand-gated ion channels or leaky channels | Exclusively Voltage-gated ion channels |

### Clinical and Physiological Significance
*   **Reaching Firing Level:** Local potentials represent the preliminary step before action potential generation. In the [[Central nervous system]], neurons continuously integrate multiple excitatory and inhibitory Synaptic potentials. 
*   **Integration at the Axon Hillock:** When local depolarizing potentials summate to roughly 7–15 mV above the resting state (typically bringing the potential to about -55 mV), the Threshold potential or firing level is reached. This triggers the opening of massive numbers of Voltage-gated sodium channels at the Initial segment of the axon, firing an action potential.
*   **Receptor Potentials:** Sensory receptors generate local potentials (e.g., Generator potentials) in response to touch, pressure, or temperature, translating physical stimuli into electrical language.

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
