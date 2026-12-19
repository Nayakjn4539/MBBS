---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1222
---

# Renshaw Cell Inhibition

### Overview of Renshaw Cell Inhibition

Renshaw cell inhibition is a specialized form of negative feedback inhibition (specifically, recurrent inhibition) within the spinal cord. It serves as an essential regulatory mechanism in the motor system to prevent excessive firing of motor neurons and to stabilize [[Mechanism of Skeletal Muscle Contraction|muscle contraction]]. 

> [!warning] Diagram Alert
> neural circuit showing an alpha motor neuron giving off a recurrent collateral to a Renshaw cell, which sends an inhibitory projection back to the cell body of the same alpha motor neuron

### Anatomical Circuitry
The circuit responsible for this inhibition is a classic, short-loop feedback mechanism located in the anterior horn of the spinal cord:

1. **Alpha motor neuron activation:** An active alpha motor neuron sends an [[action potential]] down its axon toward a skeletal muscle.
2. **Recurrent collateral branching:** Before the axon leaves the [[central nervous system]], it gives off a small branch known as a recurrent collateral.
3. **Synapse with the Renshaw cell:** This collateral loops back and forms an excitatory synapse on a Renshaw cell, a small inhibitory interneuron located nearby in the ventral horn.
4. **Feedback loop completion:** The Renshaw cell sends its own axon to synapse directly onto the cell body of the *same* alpha motor neuron (and often on neighboring synergist motor neurons), delivering an inhibitory signal.

### Mechanism of Action
The communication within this circuit depends on two highly specific neurotransmitters:

*   **Excitation:** The recurrent collateral from the alpha motor neuron releases [[Acetylcholine]] (ACh), which binds to [[nicotinic receptors]] on the Renshaw cell, strongly exciting it.
*   **Inhibition:** Once activated, the Renshaw cell releases [[Glycine]] onto the alpha motor neuron. 
*   **Cellular Response:** Glycine binds to glycine receptors on the motor neuron, opening chloride channels. The influx of negatively charged chloride ions generates an inhibitory postsynaptic potential (IPSP), hyperpolarizing the alpha motor neuron and suppressing its further discharge.

### Neurotransmitter Profile in the Renshaw Circuit

| Origin Cell | Target Cell | Neurotransmitter Released | Receptor Type | Postsynaptic Effect |
| :--- | :--- | :--- | :--- | :--- |
| Alpha motor neuron (Collateral) | Renshaw cell | Acetylcholine | Nicotinic cholinergic receptors | Excitatory (EPSP) |
| Renshaw cell | Alpha motor neuron | Glycine | Glycine receptors | Inhibitory (IPSP) |

### Physiological Significance
*   **Dampening of Motor Output:** By sensing the activity level of the alpha motor neuron, the Renshaw cell acts as a "governor" or "brake." The faster the motor neuron fires, the more it stimulates the Renshaw cell to inhibit it, thereby preventing muscle tetany and limiting over-excitation.
*   **Focusing Motor Activity:** Renshaw cells also send inhibitory projections to neighboring motor neurons that supply synergistic muscles. By inhibiting weakly activated adjacent neurons, it sharpens the specific motor signal, a phenomenon akin to lateral inhibition seen in sensory systems.

### Clinical Correlates

#### Strychnine Poisoning
*   **Mechanism:** [[Strychnine]] is a potent, competitive antagonist of glycine receptors in the spinal cord.
*   **Pathophysiology:** By blocking the receptors where Renshaw cells normally act, strychnine completely abolishes Renshaw cell inhibition. 
*   **Clinical Presentation:** Without this "brake", normal baseline sensory inputs cause massive, unchecked firing of alpha motor neurons. This results in severe, spontaneous muscle spasms, convulsions, and ultimately death via respiratory paralysis (due to continuous contraction of the diaphragm and intercostal muscles). 

#### [[Tetanus]] (Clostridium tetani infection)
*   **Mechanism:** Tetanus toxin retrogradely travels up the motor axon into the spinal cord. It cleaves SNARE proteins (specifically synaptobrevin), effectively blocking the exocytosis of inhibitory neurotransmitters.
*   **Pathophysiology:** It prevents the release of Glycine (and [[Gamma-Aminobutyric Acid|GABA]]) from Renshaw cells and other inhibitory interneurons.
*   **Clinical Presentation:** Similar to strychnine, the loss of inhibition leads to overwhelming motor neuron excitation, causing spastic paralysis, characteristic lockjaw (trismus), and full-body muscle spasms.

***
*Funny Mnemonic to remember the components:*
**R**enshaw **R**ides a **Motorcycle** (Motor Neuron), uses **A**cid (ACh) for gas, and puts on the **Brakes** with **Glycine**!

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
