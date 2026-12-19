---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1122
---

# Presynaptic Inhibition and Facilitation

In the [[central nervous system]], the regulation of synaptic transmission is not limited to the postsynaptic neuron. It can also occur directly at the presynaptic nerve terminal via an axoaxonic synapse. This allows the nervous system to selectively modulate the amount of [[Neurotransmitter Exocytosis|neurotransmitter]] released from a specific terminal without affecting the overall excitability of the entire postsynaptic cell. 

> [!warning] Diagram Alert
> mechanism of presynaptic inhibition and presynaptic facilitation showing axoaxonic synapses altering calcium influx and neurotransmitter release

### Presynaptic Inhibition
Presynaptic inhibition occurs when the activity of an inhibitory terminal on the presynaptic axon reduces the amount of excitatory neurotransmitter released by that axon. 

*   **Mechanism of Action:** 
    *   An inhibitory neurotransmitter (such as [[gamma-aminobutyric acid]] or GABA) is released onto the presynaptic terminal.
    *   This activates presynaptic receptors, such as GABAA receptors, which control chloride ($Cl^-$) channels.
    *   Due to the specific $Cl^-$ concentration gradient in the presynaptic terminal, opening these channels allows $Cl^-$ to flow *out* of the cell, producing a small, localized depolarization.
    *   This small depolarization partially inactivates voltage-gated sodium channels, which decreases the amplitude and size of the arriving [[action potential]].
    *   A smaller action potential leads to diminished opening of voltage-gated calcium channels at the active zone. 
    *   Consequently, less $Ca^{2+}$ enters the presynaptic terminal, leading to a marked reduction in the exocytosis of synaptic vesicles. 
*   **Physiological Significance and Examples:**
    *   **Sensory Pathways:** Presynaptic inhibition is widespread in somatic sensory pathways. Adjacent sensory nerve fibers mutually inhibit one another to minimize sideways spread and mixing of signals, creating focused, high-contrast sensory transmission.
    *   **Pain Modulation:** The [[endogenous analgesia system]] utilizes presynaptic inhibition. Interneurons releasing enkephalin form axoaxonic synapses on incoming type C and Aδ pain fibers in the spinal cord. The binding of enkephalin decreases $Ca^{2+}$ influx and suppresses the release of substance P and glutamate, effectively blocking pain signals before they are relayed to the brain.

### Presynaptic Facilitation
Presynaptic facilitation is the opposite process, where an axoaxonic synapse increases the amount of neurotransmitter released from the presynaptic terminal.

*   **Mechanism of Action:**
    *   Facilitatory input prolongs the duration of the action potential invading the nerve terminal.
    *   This prolonged action potential keeps the voltage-gated calcium channels open for a longer period, resulting in a greater total influx of $Ca^{2+}$.
    *   Alternatively, receptors on the presynaptic terminal may directly allow cation influx. For example, the activation of presynaptic nicotinic acetylcholine receptors controls a cation channel that is highly permeable to $Ca^{2+}$. Their activation directly boosts $Ca^{2+}$ entry into the terminal.
    *   The abnormally high intracellular $Ca^{2+}$ concentration causes the exocytosis of a much larger number of synaptic vesicles, greatly amplifying the resulting excitatory postsynaptic potential (EPSP).
*   **Physiological Significance:**
    *   Allows the nervous system to selectively amplify weak signals in certain neural circuits. 
    *   Contributes to forms of synaptic plasticity, learning, and memory (such as sensitization) by heightening the synaptic strength of targeted pathways.

### Comparison of Presynaptic Modulation

| Feature | Presynaptic Inhibition | Presynaptic Facilitation |
| :--- | :--- | :--- |
| **Synapse Type** | Axoaxonic synapse | Axoaxonic synapse |
| **Action Potential** | Decreased in size/amplitude | Prolonged in duration |
| **Target Ion Channels** | Often opens $Cl^-$ channels (e.g., via GABA), inactivates $Na^+$ channels | Closes $K^+$ channels or opens ligand-gated $Ca^{2+}$ channels (e.g., via ACh) |
| **Intracellular Calcium ($Ca^{2+}$)** | Decreased influx | Increased and prolonged influx |
| **Neurotransmitter Release** | Reduced | Increased |
| **Effect on Postsynaptic Neuron** | Smaller EPSP | Larger EPSP |

### Mnemonic
To easily remember how presynaptic regulation affects calcium and the resulting signal, remember **PIE** and **PFF**:
*   **PIE**: **P**resynaptic **I**nhibition **E**xcludes calcium (decreases transmitter).
*   **PFF**: **P**resynaptic **F**acilitation **F**loods with calcium (increases transmitter).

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
