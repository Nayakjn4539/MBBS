---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1221
---

# Spinal Interneurons

### Structure and Properties of Spinal Interneurons

Spinal interneurons are small, highly excitable neurons located predominantly in the spinal cord gray matter that serve as the major integrative network for motor control. 

*   **Location:** They are distributed throughout the cord gray matter, specifically in the dorsal horn, the ventral horn, and the intermediate areas positioned between them.
*   **Quantity:** They are immensely abundant, being approximately 30 times more numerous than anterior motor neurons.
*   **Excitability:** They are highly excitable, frequently exhibiting spontaneous activity, and are capable of firing [[Action Potential|action potentials]] as rapidly as 1500 times per second.
*   **Connectivity:** They possess extensive interconnections with one another and synapse directly onto anterior motor neurons, forming the basis of complex spinal reflexes and movement coordination.

### Topographical Organization of Spinal Interneurons

The interneurons in the spinal cord are topographically organized to correspond with the motor neuron pools they regulate. They are divided into two main functional groups:

| Feature | Ventromedial Interneurons (Medial Group) | Dorsolateral Interneurons (Lateral Group) |
| :--- | :--- | :--- |
| **Location** | Medial portion of the spinal gray matter | Dorsolateral portion of the spinal gray matter |
| **Projection Pattern** | Project **bilaterally** (to both sides of the spinal cord) | Project **ipsilaterally** (to the same side of the spinal cord) |
| **Target Motor Neurons** | Medial motor neurons | Lateral motor neurons |
| **Target Musculature** | Axial muscles (trunk and neck) and proximal limb muscles | Distal limb muscles |
| **Primary Function** | Regulation of posture, balance, and trunk support | Execution of independent, skilled voluntary movements |

*Mnemonic to remember the functional organization:*
**L**ateral interneurons control the **L**imbs (independent, skilled movements).
**M**edial interneurons control the **M**iddle (axial muscles, posture).

> [!warning] Diagram Alert
> Cross-section of the spinal cord showing the topographical arrangement of medial and lateral interneurons projecting to their respective motor neuron pools

### Role in Motor Control and Signal Integration

Spinal interneurons are the primary processing stations for both incoming sensory signals and descending motor commands. 

*   **Signal Funneling:** Very few sensory signals from peripheral nerves or descending motor signals from the brain (such as the corticospinal tract) terminate directly on anterior motor neurons. Instead, nearly all of these signals synapse first on spinal interneurons.
*   **Complex Circuitry:** The interneuron pool contains various types of neural circuits, including diverging circuits, converging circuits, and reverberating circuits (repetitive-discharge circuits).
*   **Reflex Integration:** This vast interneuronal network is responsible for processing signals to elicit protective and coordinated movements, such as the [[withdrawal reflex]] and reciprocal limb movements required for walking. 

### Specialized Interneurons: Renshaw Cells

Renshaw cells are a specialized type of inhibitory interneuron located in the ventral horn of the spinal cord. 

*   **Mechanism:** When an alpha motor neuron fires, it sends an impulse down its axon to a skeletal muscle. However, it also sends a collateral branch back into the ventral horn that synapses on a nearby Renshaw cell.
*   **Neurotransmitter:** The stimulated Renshaw cell releases [[glycine]], which acts as a powerful inhibitory neurotransmitter.
*   **Function:** The glycine inhibits the very same alpha motor neuron that stimulated it, as well as neighboring motor neurons. This process is known as recurrent inhibition or negative feedback inhibition. 
*   **Significance:** This mechanism acts as a dampening system to prevent excessive, uncontrolled motor neuron discharge and helps sharply focus motor signals, allowing for precise [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].

> [!warning] Diagram Alert
> Flowchart demonstrating the negative feedback loop of a spinal motor neuron sending an axon collateral to a Renshaw cell, which then provides inhibitory feedback back to the motor neuron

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
