---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 71
---

# All-or-Nothing Principle

The **All-or-Nothing Principle** (also known as the **All-or-None Law**) is a fundamental concept in neurophysiology dictating how an **[[action potential]]** is generated and propagated in excitable tissues like nerves and muscles. 

It states that an action potential either occurs with a constant amplitude and shape, or it does not occur at all, regardless of the magnitude of the stimulus applied (provided the stimulus reaches the necessary threshold). 

#### **Key Characteristics Based on Stimulus Strength**
The principle can be best understood by observing how an excitable membrane reacts to different intensities of stimulation:

*   **Subthreshold Stimulus**: A stimulus that is too weak to reach the firing level. It completely fails to excite the tissue, and no action potential is generated.
*   **Threshold Stimulus**: The minimum strength of a stimulus required to trigger an action potential. Once this threshold is reached, a full-sized action potential is elicited.
*   **Suprathreshold Stimulus**: A stimulus that is stronger than the threshold. Even with this increased magnitude, the resulting action potential has the *exact same* amplitude, duration, and form as one produced by a threshold stimulus. It does not create a "larger" or "stronger" action potential. 

*(Note: This constancy assumes that environmental and experimental conditions—such as [[Chemical acid-base buffer systems|intracellular fluid]] and [[extracellular fluid]] ion concentrations, and temperature—remain unchanged.)*

> [!warning] Diagram Alert
> graph showing stimuli of varying strengths (subthreshold, threshold, suprathreshold) applied to a neuron, illustrating that only stimuli at or above threshold produce an action potential, and all resulting action potentials are of the exact same amplitude and shape

#### **Propagation of the Action Potential**
The All-or-Nothing Principle also applies to the spread of the electrical signal:
*   Once an action potential is elicited at any point on the membrane of a normal fiber, the **depolarization process** travels over the entire membrane if the conditions are right. 
*   Conversely, it does not travel at all if the conditions are inadequate. 
*   If an advancing action potential reaches a region on the membrane where it fails to generate sufficient voltage to stimulate the adjacent area, the spread of depolarization abruptly stops.

#### **The Safety Factor for Propagation**
To ensure that an action potential continues to propagate without dying out, a specific condition must be met:
*   The ratio of the action potential's voltage to the voltage threshold for excitation must at all times be **greater than 1**. 
*   This "greater than 1" requirement is physiologically defined as the **safety factor for propagation**.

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
