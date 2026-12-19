---
status: pending
tags: []
subject: Physiology
topic: Spinal And Supraspinal Reflexes
up: 1232
---

# Reflex Arc

**Definition:**
The reflex arc is the fundamental basic unit of integrated reflex activity in the nervous system. A reflex is defined as a predictable, involuntary, and stereotyped motor response to a specific sensory stimulus. 

**Components of a Reflex Arc:**
A typical reflex arc consists of five essential structural components:
1. **Receptor (Sense Organ):** Detects the specific stimulus and transduces it into a graded [[receptor potential]].
2. **Afferent Neuron (Sensory Neuron):** Converts the receptor potential into all-or-none [[Action Potential|action potentials]] and transmits the sensory information to the [[central nervous system]] (CNS). The cell bodies of these neurons are typically located in the [[dorsal root ganglion]] or homologous cranial nerve ganglia.
3. **Central Integrating Station (Synapse):** Located within the gray matter of the spinal cord or brainstem. Here, the afferent neuron synapses either directly with an efferent neuron or indirectly via one or more interneurons. Signal processing occurs through the summation of [[excitatory postsynaptic potentials]] (EPSPs) and [[inhibitory postsynaptic potentials]] (IPSPs).
4. **Efferent Neuron (Motor Neuron):** Carries the integrated motor command (as action potentials) from the CNS away to the target organ. These fibers exit the CNS via the ventral roots or motor cranial nerves.
5. **Effector:** The target tissue, which is typically a skeletal muscle, smooth muscle, cardiac muscle, or gland, that produces the final reflex response (e.g., muscle contraction or glandular secretion).

> [!warning] Diagram Alert
> Schematic representation of the basic reflex arc showing the sequence from the sensory receptor, afferent nerve fiber entering the dorsal root, central synapse in the spinal cord gray matter, efferent nerve fiber exiting the ventral root, and finally the effector muscle

**Mechanism of Action:**
* **Transduction:** A stimulus alters the membrane permeability of the receptor, generating a graded receptor potential proportional to stimulus intensity.
* **Transmission (Afferent):** If the receptor potential reaches threshold, it triggers action potentials in the afferent nerve fiber.
* **Integration:** In the CNS, the signal induces graded EPSPs and IPSPs. The central delay depends on the number of synapses involved.
* **Transmission (Efferent):** A sufficient net excitatory state triggers action potentials in the efferent nerve fiber.
* **Response:** The signal crosses the neuromuscular junction (or neuroeffector junction) to elicit a graded potential (e.g., endplate potential), which normally leads to a propagated action potential and subsequent contraction in the skeletal muscle effector.

**Classification of Reflex Arcs:**

| Feature | Monosynaptic Reflex | Polysynaptic Reflex |
| :--- | :--- | :--- |
| **Synaptic Connections** | Only one central synapse (direct connection between afferent and efferent neuron) | Two or more central synapses (involves one or more interneurons) |
| **Synaptic Delay** | Very brief | Longer, directly proportional to the number of synapses |
| **Complexity** | Highly specific and localized | Complex, often involves multiple muscle groups and features like [[afterdischarge]] |
| **Classic Example** | [[Stretch reflex]] (e.g., Knee jerk reflex) | [[Withdrawal reflex]] (Flexion reflex) |

**Classic Clinical Example: The Knee Jerk Reflex**
The knee jerk (patellar) reflex is a classic example of a monosynaptic reflex arc used routinely in neurological examinations.
* **Stimulus:** Tapping the patellar tendon causes a rapid, transient stretch of the quadriceps muscle.
* **Receptor:** Activation of the [[muscle spindle]] (specifically the primary endings).
* **Afferent Limb:** Signals travel via fast, myelinated **Group Ia afferent fibers**.
* **Integration:** Group Ia fibers enter the spinal cord and synapse directly (monosynaptically) with the **[[alpha motor neurons]]** that supply the homonymous (quadriceps) muscle.
* **Efferent Limb & Effector:** Action potentials travel down the motor neuron to the quadriceps, causing it to contract and kick the leg forward.
* **Clinical Significance:** 
  * **Absence (Areflexia):** Indicates an interruption anywhere in the reflex arc (e.g., [[Inherited Peripheral Neuropathy|peripheral neuropathy]], lower motor neuron lesion).
  * **Hyperactivity (Hyperreflexia):** Suggests loss of descending inhibitory control from the brain, indicating an upper motor neuron lesion.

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
