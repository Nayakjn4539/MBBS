---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1132
---

# Thermoreceptors

Thermoreceptors are a specialized class of sensory receptors belonging to the somatosensory system that detect changes in the temperature of the skin and surrounding environment. They play a critical role in [[thermoregulation]] and protecting the body from potential thermal injury.

#### Classification and Distribution
Thermoreceptors are composed of free nerve endings located primarily in the superficial layers of the skin, but they are also found in deep tissues, the spinal cord, and the Adrenal Gland. The skin possesses discrete, point-like cold-sensitive and heat-sensitive spots. 
*   **Cold receptors:** Specifically detect innocuous (non-painful) decreases in skin temperature. There are 4 to 10 times as many cold-sensitive spots as there are heat-sensitive spots on the skin surface.
*   **Warm receptors:** Specifically detect innocuous increases in skin temperature. 

*Note: Extreme heat (>45°C) or extreme cold (<20°C) activates a different set of receptors called thermal nociceptors, which signal pain rather than simple temperature changes.*

#### Characteristics of Thermal Nerve Fibers
Temperature sensations are transmitted to the [[central nervous system]] (CNS) via slowly conducting, small-diameter peripheral nerve fibers.

| Feature | Cold Receptors | Warm Receptors |
| :--- | :--- | :--- |
| **Fiber Type** | Aδ fibers (thinly myelinated) & [[Sensation Of Pain, Itch And Temperature\|C fibers]] (unmyelinated) | C fibers (unmyelinated) |
| **Conduction Velocity** | Fast (Aδ: 12–35 m/s) and Slow (C: 0.5–2 m/s) | Slow (0.5–2 m/s) |
| **Response Range** | Most active as skin temp drops from 40°C to 24°C | Most active as skin temp rises from 30°C to 45°C |
| **Relative Abundance** | High (more numerous) | Low (less numerous) |

> **Mnemonic:** 
> To remember the fibers carrying cold sensation, think **"Cold is A.C."** 
> **A** = **Aδ fibers**
> **C** = **C fibers** 
> *(Warm receptors rely strictly on C fibers)*

#### Molecular Mechanism of Transduction
The transduction of thermal energy into electrical signals relies on a family of nonselective cation channels known as Transient receptor potential (TRP) channels. 
*   When a specific temperature threshold is reached, these TRP channels open, allowing an influx of [[sodium]] (Na⁺) and [[calcium]] (Ca²⁺) ions into the sensory nerve ending.
*   This ion influx generates a depolarizing **receptor potential**.
*   Unlike many mechanoreceptors that exhibit fractional exponential curves, thermoreceptors possess a **linear stimulus-response curve** (exponent of 1), meaning their firing rate changes linearly in direct proportion to the temperature change.

> [!warning] Diagram Alert
> Graph plotting the firing frequency of cold receptors versus warm receptors across a range of skin temperatures from 10°C to 50°C, showing the overlapping bell-shaped response curves

#### Adaptation
Thermoreceptors exhibit both *phasic* (rapidly adapting) and *tonic* (slowly adapting) behaviors. 
*   When the temperature of the skin abruptly changes, the receptors are powerfully stimulated initially, leading to a high frequency of [[Action Potential|action potentials]] (signaling the *change* in temperature).
*   Over the next few seconds to minutes, the receptors undergo partial adaptation. Their firing rate drops to a steady, lower level, which signals the continuous *state* of the temperature. 

#### Central Thermal Pathway (Ascending Tract)
Signals from thermoreceptors travel to the brain via the [[anterolateral system]], specifically the spinothalamic tract.

1.  **First-Order Neuron:** Pseudounipolar neurons with cell bodies in the [[dorsal root ganglion]] (DRG). Their central axons enter the spinal cord and terminate in the superficial layers of the dorsal horn (specifically lamina I and II).
2.  **Second-Order Neuron:** Cell bodies are located in the dorsal horn. Their axons immediately decussate (cross over) via the anterior white commissure to the contralateral side of the spinal cord and ascend within the [[lateral spinothalamic tract]].
3.  **Third-Order Neuron:** The ascending fibers terminate in the ventral posterolateral (VPL) nucleus of the [[thalamus]] (for the body) and the ventral posteromedial (VPM) nucleus of the thalamus (for the face via the trigeminal pathway).
4.  **Cortical Projection:** From the thalamus, signals are relayed to the [[primary somatosensory cortex]] (S-I) located in the postcentral gyrus of the parietal lobe, where conscious perception and localization of temperature occur.

> [!warning] Diagram Alert
> Pathway of temperature sensation showing the first-order neuron from the skin entering the dorsal horn, the second-order neuron crossing the midline and ascending via the spinothalamic tract to the thalamus, and the third-order neuron projecting to the primary somatosensory cortex

#### Clinical Significance
*   **Syringomyelia:** A cystic cavity within the central canal of the spinal cord can compress the decussating second-order fibers in the anterior white commissure. This leads to a bilateral, segmental loss of pain and temperature sensation (often in a "cape-like" distribution) while preserving touch and proprioception (carried by the dorsal column-medial lemniscus pathway). This phenomenon is known as **dissociated anesthesia**.
*   **Brown-Séquard Syndrome:** Hemisection of the spinal cord results in contralateral loss of temperature and pain sensation below the level of the lesion (because the spinothalamic tract has already crossed over), alongside ipsilateral loss of motor function and proprioception.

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
