---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1120
---

# Synaptic Facilitation

Synaptic Facilitation is a neurophysiological process in which the efficacy of synaptic transmission is increased. When a [[neuron]] receives a subthreshold stimulus, it does not generate an [[action potential]]. However, the resting membrane potential moves closer to the firing threshold, leaving the neuron in an excited state. In this state, the neuron becomes more easily excitable by subsequent stimuli. This increased responsiveness is termed **facilitation**.

> [!warning] Diagram Alert
> Flowchart demonstrating a subthreshold stimulus shifting the resting membrane potential closer to threshold, followed by a subsequent stimulus triggering an action potential

#### Core Mechanisms of Facilitation
The basis of synaptic facilitation relies primarily on presynaptic and postsynaptic alterations that increase the likelihood of achieving an action potential. 

1. **Accumulation of Intracellular Calcium:** 
   * With repeated high-frequency stimulation, calcium ions ($Ca^{2+}$) enter the presynaptic terminal faster than the $Ca^{2+}$ pumps can extrude them. 
   * The buildup of **residual calcium** inside the terminal causes a massive increase in the exocytosis of neurotransmitter vesicles during subsequent action potentials.
2. **Prolongation of the Action Potential:**
   * In specific pathways (e.g., presynaptic facilitation), an activating neuromodulator (like [[serotonin]]) can decrease potassium ($K^+$) efflux.
   * This prolongs the action potential at the presynaptic terminal, keeping voltage-gated calcium channels open for a longer duration.
   * Increased $Ca^{2+}$ influx leads to amplified neurotransmitter release.
3. **Subliminal Fringe (Spatial Facilitation):**
   * Within a neuronal pool, an incoming nerve fiber stimulates a central group of neurons strongly enough to cause an action potential (the **discharge zone** or **liminal zone**).
   * Neurons on the periphery of this field receive insufficient input to fire an action potential but are partially depolarized. This surrounding area is the **facilitated zone** (or **subliminal fringe**). 
   * If two overlapping subliminal fringes are stimulated simultaneously, their combined input can reach the threshold, triggering an action potential through [[spatial summation]].

#### Forms of Increased Synaptic Efficacy
Synaptic Facilitation is part of a broader spectrum of synaptic plasticity mechanisms that enhance the strength of neural connections across different time scales.

| **Type of Plasticity** | **Duration** | **Mechanism** | **Physiological Role** |
| :--- | :--- | :--- | :--- |
| **Short-Term Facilitation** | Milliseconds to seconds | Buildup of residual $Ca^{2+}$ in the presynaptic terminal causing increased [[Neurotransmitter Exocytosis\|neurotransmitter]] release. | Transient enhancement of signal transmission during high-frequency bursts. |
| **Post-tetanic Potentiation (PTP)** | Minutes | Sustained elevation of presynaptic $Ca^{2+}$ following a brief, intense period of high-frequency stimulation (tetanus). | Short-term memory and sustained reflex enhancement. |
| **[[Long-Term Potentiation]] (LTP)** | Days, weeks, or longer | Activation of NMDA receptors $\rightarrow$ large $Ca^{2+}$ influx $\rightarrow$ activation of calcium/calmodulin kinase II $\rightarrow$ increased insertion and conductance of AMPA receptors in the postsynaptic membrane. | Fundamental molecular basis for learning and memory (especially in the [[hippocampus]]). |

#### Presynaptic Facilitation
Presynaptic facilitation is a specialized form of facilitation where the action of one neuron significantly increases the amount of neurotransmitter released by a second neuron. 

* **Mechanism:** An excitatory interneuron synapses on the presynaptic terminal of a primary neuron (forming an **axoaxonic synapse**).
* **Action:** The interneuron releases a neuromodulator (e.g., serotonin) that binds to metabotropic receptors on the presynaptic terminal, activating the adenylyl cyclase-cAMP pathway.
* **Result:** The elevated cAMP blocks voltage-gated $K^+$ channels. When the primary neuron fires, the delayed $K^+$ efflux prolongs the repolarization phase of the action potential, allowing prolonged $Ca^{2+}$ influx and vastly increasing neurotransmitter release into the [[synaptic cleft]].

> [!warning] Diagram Alert
> Diagram showing an axoaxonic synapse where the facilitating neuron releases serotonin onto the presynaptic terminal of another neuron, highlighting the cAMP cascade, blocked K+ channels, and prolonged Ca2+ influx

#### Clinical and Physiological Significance
* **Motor Unit Recruitment:** Facilitation plays a massive role in normal motor control. Descending pathways from the motor cortex continually send subthreshold impulses to the anterior motor neurons in the spinal cord. While not causing immediate movement, this background facilitation ensures that a voluntary motor command quickly breaches the threshold to produce smooth, coordinated [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
* **Learning and Memory:** Through phenomena like LTP, the structural and functional changes brought on by facilitation lead to the codification of new memories in the hippocampus and neocortex.
* **Reflex Sensitization:** Facilitation ensures that repeated noxious stimuli amplify the [[withdrawal reflex]] via interneuronal networks in the spinal cord, serving a protective function.

***

**Mnemonic for the mechanisms of Synaptic Plasticity / Facilitation:**
**"CPR for the Synapse"**
* **C**alcium residual accumulation (Short-term facilitation)
* **P**rolonged action potential via $K^+$ channel block (Presynaptic facilitation)
* **R**eceptor upregulation (AMPA) via NMDA activation (Long-Term Potentiation)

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
