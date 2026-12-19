---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 76
---

# Excitation of Nerve Fiber

### Mechanisms of Nerve Fiber Excitation

The excitability of a nerve fiber refers to its ability to respond to changes in the external or internal environment by generating an [[action potential]]. In an experimental laboratory setting, a nerve is typically excited by applying an electrical stimulus to its surface via a negatively charged electrode (cathode) and a positively charged electrode (anode). 

*   **At the Negative Electrode:** The excitable membrane is stimulated at the negatively charged electrode because the negative current decreases the voltage on the outside of the nerve membrane, bringing it closer to the negative potential inside the nerve fiber. This reduction in the voltage difference across the membrane allows voltage-gated sodium channels to open, leading to an action potential.
*   **At the Positive Electrode:** The injection of positive charges on the outside of the membrane heightens the voltage difference, inducing a state of hyperpolarization that actually decreases the excitability of the nerve fiber.

### Threshold and Acute Local Potentials

A stimulus must be of sufficient strength to evoke a full electrical response from a [[neuron]].
*   **Subthreshold Stimulus:** A weak negative electrical stimulus may shift the [[membrane potential]] slightly (e.g., from -70 mV to -65 mV), but fails to trigger the automatic regenerative processes required for a full action potential. These small, localized changes are known as acute local potentials or acute subthreshold potentials.
*   **Threshold Stimulus:** This is the lowest strength of stimulus that brings the membrane potential to the firing level (e.g., -55 mV), successfully eliciting an action potential.
*   **Suprathreshold Stimulus:** According to the all-or-none law, any stimulus greater than threshold will produce an action potential with a constant amplitude and shape, provided experimental conditions remain constant. 

### The Strength-Duration Curve 

The strength-duration curve is plotted to study the response of a nerve when the strength and duration of the applied stimulus are varied.

> [!warning] Diagram Alert
> A graph showing the strength-duration curve plotting stimulus strength on the Y-axis versus stimulus duration on the X-axis, illustrating the concepts of rheobase, chronaxie, and utilization time.

| Parameter | Definition | Significance |
| :--- | :--- | :--- |
| **Rheobase** | The minimum threshold strength of a stimulus required to produce an action potential. | Represents the absolute minimum voltage needed for excitation. |
| **Utilization time** | The exact time for which the rheobase strength must be applied to the nerve to produce an action potential. | Shows the temporal requirement of baseline stimulation. |
| **Chronaxie** | The duration for which a stimulus of exactly twice the rheobase strength must be applied to produce an action potential. | Acts as a direct indicator of tissue excitability; a lesser chronaxie indicates greater excitability. |

> *Mnemonic to remember:* **C**hronaxie is linked to a **C**lock (it measures *Time*). **R**heobase is linked to a **R**equired base (it measures *Strength*).

### Factors Affecting Excitability

The excitability of a nerve fiber can be strongly influenced by the ionic composition of the [[extracellular fluid]] (ECF) and other physical or chemical factors.

1. **Calcium Ions ($Ca^{2+}$):**
   *   **Decrease in ECF $Ca^{2+}$:** Increases the excitability of the neuron by decreasing the amount of depolarization necessary to initiate changes in sodium permeability and potassium permeability to produce an action potential.
   *   **Increase in ECF $Ca^{2+}$:** Stabilizes the [[cell membrane]] and decreases excitability.
2. **Potassium Ions ($K^{+}$):**
   *   **[[Hyperkalemia]]:** An increased extracellular $K^{+}$ level moves the [[resting membrane potential]] closer to the threshold for eliciting an action potential, making the neuron more excitable.
   *   **[[Hypokalemia]]:** A decreased extracellular $K^{+}$ level reduces the membrane potential and causes the neuron to become hyperpolarized, rendering it less excitable.
3. **Other Physiologic Factors:** Temperature changes, specific toxins, and an alkaline pH can also modify the threshold for excitability.
4. **Local Anesthetics:** 
   *   Agents such as [[cocaine]], procaine, tetracaine, [[lidocaine]], and bupivacaine block the conduction of action potentials in sensory nerve fibers and motor nerve fibers.
   *   These drugs bind to voltage-gated sodium channels on the nerve cell membrane, causing a gradual increase in the threshold for electrical excitability, a reduction in the rate of rise of the action potential, and a slowing of axonal conduction velocity.

### Excitability Changes During the Action Potential

During an action potential, the threshold of the neuron to stimulation dynamically fluctuates depending on the phase of the cycle.

> [!warning] Diagram Alert
> An action potential waveform showing the absolute and relative refractory periods shaded relative to the depolarization and repolarization phases of the nerve action potential.

*   **Refractory Period (ARP):** The period during which no stimulus, no matter how strong, can excite the nerve. This phase corresponds to the period starting from the firing level until repolarization is about one-third complete.
*   **Refractory Period (RRP):** Lasting from the end of the absolute refractory period to the start of after-depolarization, this is a phase where only a stronger-than-normal stimulus (suprathreshold) can successfully cause excitation. During this period, some voltage-gated sodium channels have reset, but the membrane is often still slightly hyperpolarized due to ongoing potassium efflux.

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
