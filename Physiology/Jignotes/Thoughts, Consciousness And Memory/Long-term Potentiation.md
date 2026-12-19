---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1401
---

# Long-term Potentiation

### Definition and Clinical Significance

Long-term potentiation (LTP) is a long-lasting enhancement and facilitation of synaptic transmission that follows a brief period of high-frequency (tetanic) stimulation of a presynaptic neuron. It is widely considered one of the primary cellular and molecular mechanisms underlying learning and [[memory consolidation]] in the [[central nervous system]]. 

While LTP occurs in multiple regions of the [[Examination of the Newborn#Nervous System|nervous system]], it has been most extensively studied in the [[hippocampus]], specifically at the synapses connecting CA3 pyramidal cells to CA1 pyramidal cells via the Schaffer collaterals. 

### Receptor Profiles in LTP

The generation of LTP at glutamatergic synapses relies heavily on two specific types of ionotropic receptors bound by the [[Neurotransmitter Exocytosis|neurotransmitter]] glutamate:

| Receptor Type | Key Characteristics in Resting State | Role in LTP Induction | Permeability |
| :--- | :--- | :--- | :--- |
| **AMPA receptors** | Open in response to normal levels of glutamate. | Mediate initial membrane depolarization. | Primarily Na+ ions (influx) and K+ ions (efflux); low permeability to Ca2+. |
| **NMDA receptors** | Blocked by extracellular Mg2+ ions at normal resting membrane potentials. | Act as a coincidence detector; opening requires both glutamate binding and postsynaptic depolarization. | Highly permeable to Ca2+ ions, alongside Na+ and K+. |

### Molecular Mechanism of LTP (Schaffer Collateral Pathway)

The classical NMDA receptor-dependent form of LTP involves a highly orchestrated sequence of pre- and postsynaptic events.

> [!warning] Diagram Alert
> mechanism of long term potentiation in the hippocampus showing glutamate release nmda and ampa receptors and intracellular calcium cascades

#### 1. Baseline Transmission (Pre-LTP)
* At the resting [[membrane potential]], action potentials in the presynaptic neuron trigger the release of glutamate into the [[synaptic cleft]].
* Glutamate binds to both AMPA receptors and NMDA receptors on the postsynaptic neuron.
* Na+ and K+ flow freely through the AMPA receptors, creating a standard excitatory postsynaptic potential (EPSP).
* The NMDA receptor channel remains functionally closed because a Mg2+ ion blocks its pore, preventing any significant ion flow despite the binding of glutamate.

#### 2. Induction Phase (Tetanic Stimulation)
* A brief, high-frequency burst of action potentials arrives at the presynaptic terminal, causing a massive release of glutamate.
* The overwhelming activation of AMPA receptors produces a strong, sustained depolarization of the postsynaptic membrane.
* *The crucial step:* This strong depolarization electrostatically repels and expels the blocking Mg2+ ions from the NMDA receptors. 

#### 3. Intracellular Calcium Cascade
* With the Mg2+ block removed, the open NMDA receptors permit a massive influx of Ca2+ ions into the postsynaptic neuron.
* The sharp rise in cytoplasmic [[calcium]] acts as a powerful second messenger, activating a cascade of intracellular enzymes:
  1.  **Ca2+/calmodulin-dependent kinase II** (CaMKII)
  2.  **Protein kinase C** (PKC)
  3.  **Tyrosine kinase**

#### 4. Expression Phase (Synaptic Strengthening)
The activated kinases induce structural and functional changes that strengthen the synapse:
* **Postsynaptic Enhancements:** CaMKII directly phosphorylates existing AMPA receptors, drastically increasing their ionic conductance. Furthermore, it triggers the mobilization and insertion of additional AMPA receptors from cytoplasmic storage vesicles into the synaptic cell membrane. This permanently increases the postsynaptic cell's sensitivity to future glutamate release.
* **Presynaptic Enhancements:** The postsynaptic neuron releases a retrograde messenger—believed to be a gas such as [[nitric oxide]] (NO) or [[carbon monoxide]] (CO)—that diffuses backward across the cleft to the presynaptic terminal. This signal induces a long-term increase in the quantal release of glutamate.
* **Long-Term Maintenance:** The intracellular cascade eventually leads to the activation of immediate-early genes and alters gene expression in the nucleus, leading to new protein synthesis necessary to permanently maintain these structural synaptic changes.

---

### Mnemonic for the Mechanisms of LTP

To remember the sequence of events that triggers LTP, use the mnemonic **LTP**:
* **L**iberate Mg2+: Strong depolarization via AMPA receptors liberates the Mg2+ ion block from the NMDA receptor.
* **T**rigger Ca2+ Influx: Unblocked NMDA receptors trigger a massive influx of calcium.
* **P**hosphorylate AMPA: Calcium-activated kinases (like CaMKII) phosphorylate existing AMPA receptors and place new ones in the membrane.

To remember the three main kinases activated by calcium in LTP, use the mnemonic **C-P-T** (Calcium Promotes Thinking):
* **C** - Ca2+/calmodulin-dependent kinase II (CaMKII)
* **P** - Protein kinase C (PKC)
* **T** - Tyrosine kinase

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
