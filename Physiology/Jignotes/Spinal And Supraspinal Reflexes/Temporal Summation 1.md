---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1240
---

# Temporal Summation 1

### Temporal Summation

[[Temporal summation]] is a fundamental mechanism of synaptic integration in the central nervous system, particularly critical in the execution of spinal reflexes and supraspinal reflexes. It refers to the cumulative effect of repeated, high-frequency synaptic inputs from a single presynaptic neuron on the membrane potential of a postsynaptic neuron. 

#### Mechanism of Action
When a single presynaptic neuron fires multiple [[Action Potential|action potentials]] in rapid succession, it generates a series of [[Excitatory Postsynaptic Potentials]] (EPSP) in the postsynaptic cell. 
1. **The Role of the Time Constant:** The postsynaptic integration depends heavily on the time constant of the postsynaptic neuron [i]. 
2. **Successive Firing:** If the presynaptic neuron fires at a high frequency (often >100 Hz), a second EPSP is elicited *before* the first EPSP has fully decayed [i].
3. **Additive Effect:** The residual depolarization from the first impulse sums with the new depolarization. 
4. **Reaching Threshold:** By piling these local potentials on top of one another, the local depolarization eventually reaches the firing threshold, successfully triggering an action potential [i].

> [!warning] Diagram Alert
> line graph showing membrane potential over time where a single presynaptic fiber generates repeated EPSPs that build upon each other until the threshold is crossed and an action potential is generated

#### Role in Signal Intensity Transmission
The nervous system must effectively translate the strength of a stimulus (e.g., the intensity of pain or the extent of muscle stretch) into a language the brain and spinal cord can understand. 
* **Frequency Modulation:** Temporal summation allows the nervous system to convey gradations of signal intensity by varying the frequency of action potentials sent along a single nerve fiber [i]. 
* A stronger stimulus translates to a higher frequency of nerve impulses, which leads to a more rapid and robust temporal summation at the target synapse [i].

#### Context in Spinal and Supraspinal Reflexes
In the context of reflex arcs, temporal summation ensures that reflex outputs are appropriately scaled to the incoming sensory information. 
* **[[Stretch Reflex]] Example:** When a muscle is stretched, group Ia afferent fibers from the [[muscle spindle]] carry the sensory volley to the spinal cord [i].
* **Integration at the [[Alpha Motor Neurons]]:** If these afferent volleys arrive repetitively and close enough together in time, the excitatory effect of the first volley persists in the alpha motor neurons when the second volley arrives [i]. 
* **Outcome:** This sequential buildup of EPSP successfully pushes the alpha motor neurons to threshold, resulting in a reflex muscle contraction [i]. Without temporal summation, many protective and postural spinal reflexes would fail to reach the threshold required for motor execution.

#### Temporal Summation vs. Spatial Summation
While both mechanisms aim to bring a postsynaptic neuron to threshold, they accomplish this in distinctly different ways [i]:

| Feature | Temporal Summation | [[Spatial Summation]] |
| :--- | :--- | :--- |
| **Origin of Input** | A *single* presynaptic neuron | *Multiple* parallel presynaptic neurons |
| **Timing of Impulses** | Rapid, sequential succession (high frequency) | Simultaneous arrival |
| **Mechanism of Intensity** | Frequency-modulated (more impulses along one fiber) | Recruitment (increasing numbers of parallel fibers) |
| **Dependency** | Relies on the time constant of the membrane | Relies on the length constant of the membrane |

> **Mnemonic for Temporal Summation:** 
> **TIME** 
> **T**ime-dependent (depends on membrane time constant)
> **I**ndividual fiber (single presynaptic neuron)
> **M**ultiple impulses (rapid succession)
> **E**PSP accumulation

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
