---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1137
---

# Sensory Transduction

### Sensory Transduction Overview
Sensory transduction is the fundamental process by which sensory receptors convert specific forms of environmental energy (mechanical, thermal, chemical, or photic) into electrical signals understood by the nervous system. The ultimate end result of this process is the generation of a [[receptor potential]] (or generator potential), which triggers the firing of [[Action Potential|action potentials]] in the primary afferent neuron.

### Mechanisms of Sensory Transduction
The mechanism of transduction depends on the specific type of receptor, but typically follows a sequential physiological pattern. The Pacinian corpuscle (a cutaneous mechanoreceptor) serves as the classic model for this process:

1. **Stimulus Application:** A physical stimulus (e.g., pressure or vibration) deforms the encapsulated nerve ending of the receptor. 
2. **Ion Channel Activation:** The mechanical distortion stretches the receptor membrane, opening mechanically-gated ion channels.
3. **Generation of Receptor Potential:** Positively charged ions (primarily Na+) influx into the cell, creating a non-propagated, depolarizing local potential known as the receptor potential. 
4. **Triggering the Action Potential:** The receptor potential spreads electrotonically to the first node of Ranvier. If the magnitude of this depolarization reaches the threshold voltage (approximately 10 mV in the Pacinian corpuscle), voltage-gated Na+ channels open, and an action potential is produced.
5. **Propagation:** The action potential propagates along the sensory nerve fiber toward the [[central nervous system]] (CNS). 

> [!warning] Diagram Alert
> Flowchart showing the steps of sensory transduction from stimulus application on a Pacinian corpuscle to the generation of an action potential at the first node of Ranvier

### Structural Models of Sensory Transducers
Sensory transduction can occur via two primary structural configurations:
* **Single-Cell System:** The transduction of the stimulus into a receptor potential and the subsequent translation into an action potential train both take place within the same cell. Examples include cutaneous mechanoreceptors and olfactory receptors.
* **Multi-Cell System:** The receptor is composed of specialized cells that lack axons. Transduction occurs in the receptor cell, causing the release of a [[Neurotransmitter Exocytosis|neurotransmitter]] across a synapse, which then generates a receptor potential and subsequent spikes in a separate primary afferent neuron. Examples include photoreceptors (rods and cones), auditory hair cells, and [[taste receptor cells]].

### Receptor Potential vs. Action Potential
Understanding the differences between the local graded response and the propagated neural signal is high-yield for medical examinations.

| Feature | Receptor Potential | Action Potential |
| :--- | :--- | :--- |
| **Nature of Response** | Graded (Amplitude is proportional to stimulus intensity) | All-or-none (Uniform amplitude) |
| **Propagation** | Non-propagated (Local electrotonic spread) | Propagated along the axon without decrement |
| **Summation** | Can undergo spatial and temporal summation | Cannot summate (has a refractory period) |
| **Function** | Triggers the action potential | Transmits the signal to the CNS |

### Sensory Coding
Converting a receptor stimulus into a recognizable sensation by the CNS is termed [[Mechanoreceptors#Sensory Coding|sensory coding]]. All sensory systems encode four elementary attributes of a stimulus.

**Mnemonic to remember Sensory Coding attributes:** **MILD**
* **M**odality
* **I**ntensity
* **L**ocation
* **D**uration

#### 1. Modality
* Modality refers to the specific type of energy transmitted by the stimulus (e.g., light, sound, touch, pain). 
* It is encoded via the **Labeled Line Principle**: The quality of a sensation depends strictly on the specific neural pathway and the specific CNS target area activated, regardless of how the receptor was stimulated. 

#### 2. Intensity
* Intensity relies on the amplitude of the stimulus applied to the receptor. 
* **Frequency Coding (Rate Coding):** As stimulus strength increases, the amplitude of the receptor potential increases, which proportionally increases the *frequency* of action potentials fired by the single sensory axon. 
* **Population Coding (Spatial Summation):** A stronger stimulus recruits a larger number of neighboring receptors and sensory units, activating more parallel [[afferent pathways]].

#### 3. Location
* Location is the specific site on the body or in space where the stimulus originated.
* It is determined by the specific receptive field of the activated sensory neuron. Smaller receptive fields (e.g., in fingertips) allow for precise localization and high spatial acuity (assessed clinically via two-point discrimination).

#### 4. Duration and Receptor Adaptation
* Duration refers to the time from the start to the end of a response in the receptor. 
* **Receptor Adaptation:** The frequency of action potentials decreases over time even if a stimulus is maintained at a constant strength.
    * **Rapidly Adapting Receptors (Phasic):** Fire intensely at the onset and offset of a stimulus but fall silent during continuous stimulation. They are ideal for detecting changes in stimulus intensity, motion, or vibration (e.g., Pacinian corpuscle, Meissner corpuscle).
    * **Slowly Adapting Receptors (Tonic):** Continue to transmit impulses as long as the stimulus is present. They encode the steady-state duration and intensity of the stimulus, critical for maintaining posture or registering prolonged pain (e.g., [[Merkel cells]], [[Ruffini endings]], muscle spindles, [[nociceptors]]).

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
