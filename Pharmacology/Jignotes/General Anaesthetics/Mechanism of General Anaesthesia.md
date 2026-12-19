---
status: pending
tags: []
subject: Pharmacology
topic: General Anaesthetics
up: 374
---

# Mechanism of General Anaesthesia

### Theories of General Anaesthesia

The exact molecular mechanism by which general anaesthetics produce a reversible loss of consciousness and sensation is complex. Historically, it was explained by physical theories, but modern pharmacology attributes the effects to specific protein interactions. 

*   **Lipid Theory (Meyer-Overton rule):** Formulated in 1901, this theory proposed a direct correlation between the lipid solubility (oil:gas partition coefficient) of an anaesthetic and its clinical potency (measured by minimal alveolar concentration or MAC). It assumed that dissolving inert molecules into the lipid bilayer of cell membranes caused a functional disturbance, expanding the membrane or increasing fluidity.
*   **Protein Target Theory (Modern Consensus):** The unitary lipid theory has been largely discarded. It is now established that anaesthetic molecules bind to hydrophobic pockets within specific membrane proteins, predominantly ligand-gated ion channels, rather than acting non-specifically on the [[cell membrane]].

---

### Cellular and Synaptic Mechanisms

At the cellular level, general anaesthetics act primarily by depressing synaptic transmission rather than interfering with axonal conduction. They achieve this delicate balance by altering the function of specific ion channels to either enhance inhibition or reduce excitation.

> [!warning] Diagram Alert
> mechanism of action of general anaesthetics showing interaction with inhibitory and excitatory ion channels at the synaptic cleft

#### 1. Enhancement of Inhibitory Neurotransmission
*   **GABAA receptors:** This is the most important target for the majority of intravenous anaesthetics (like [[propofol]], [[barbiturates]], etomidate) and halogenated inhalational agents. Anaesthetics bind to specific allosteric sites on the GABAA receptor-chloride channel complex, increasing its sensitivity to the inhibitory neurotransmitter [[gamma-aminobutyric acid]] (GABA). This prolongs the opening of chloride channels, leading to chloride influx, membrane hyperpolarization, and profound CNS depression.
*   **Glycine receptors:** Glycine is another inhibitory neurotransmitter operating via chloride channels in the spinal cord and medulla. Many inhaled anaesthetics, barbiturates, and propofol augment glycine activity, which is primarily responsible for the immobility (loss of responsiveness to painful surgical stimuli).
*   **Two-pore domain K+ channels:** These background potassium channels (e.g., TREK, TASK) are directly activated by volatile and gaseous anaesthetics. Activation causes K+ efflux, reducing membrane excitability and contributing to hypnotic and analgesic effects. 

#### 2. Inhibition of Excitatory Neurotransmission
*   **NMDA receptors:** These are excitatory glutamate receptors. Drugs like ketamine, [[nitrous oxide]] (N2O), and xenon exert their primary anaesthetic effects by binding to and blocking NMDA receptors rather than acting via GABA. 
*   **Nicotinic acetylcholine receptors:** Certain fluorinated anaesthetics and barbiturates inhibit neuronal cation channels gated by [[nicotinic receptors]], which likely mediates amnesia and [[analgesia]].

### Summary of Receptors Affected by Anaesthetics

| Target Receptor | Action of Anaesthetics | Resulting Ion Shift | Major Drugs Involved |
| :--- | :--- | :--- | :--- |
| **GABAA receptors** | Potentiated (Allosteric) | ↑ Cl- influx | Propofol, Barbiturates, Etomidate, Volatile anaesthetics |
| **Glycine receptors** | Potentiated | ↑ Cl- influx | Volatile anaesthetics, Propofol, Barbiturates |
| **Two-pore domain K+ channels** | Activated | ↑ K+ efflux | Inhalational anaesthetics (Volatiles, Gases) |
| **NMDA receptors** | Blocked (Inhibited) | ↓ Ca2+ / Na+ influx | Ketamine, Nitrous oxide, Xenon |
| **Nicotinic acetylcholine receptors** | Blocked (Inhibited) | ↓ Na+ / Ca2+ influx | Fluorinated anaesthetics, Barbiturates |

---

### Neuroanatomical Sites of Action

Anaesthetics do not possess a single "target site" in the brain; instead, they cause an irregularly descending depression of the [[central nervous system]]. 
*   **[[Reticular activating system]] (Midbrain):** Depression here leads to the loss of consciousness and sleep.
*   **Thalamic sensory relay nuclei:** Profound suppression of thalamic activity disrupts sensory input ascending to the cortex, acting as a "switch" between awake and anesthetized states.
*   **Cerebral cortex:** Suppression of specific cortical areas (mesial parietal cortex, posterior cingulate cortex) mediates amnesia and loss of higher cognitive functions. General anaesthetics uniformly reduce the cerebral metabolic rate (CMR) and cerebral blood flow (CBF).
*   **Spinal cord:** Depression of spinal reflexes (particularly via glycine receptors) produces skeletal [[Excitation-Contraction Coupling#Muscle Relaxation|muscle relaxation]] and immobility to surgical incision.
*   **Medulla oblongata:** The vital autonomic and respiratory centres located here are the most resistant to anaesthetics and are paralyzed last, only at toxic or excessively deep planes of anaesthesia.

---

**Mnemonic for Anaesthetic Receptor Targets:**
To remember the receptor targets for General Anaesthesia, use the mnemonic **KINGS**:
*   **K** - K+ channels (Two-pore domain) are activated.
*   **I** - Inhibitory GABAA receptors are potentiated.
*   **N** - NMDA receptors are blocked.
*   **G** - Glycine receptors are potentiated.
*   **S** - Synaptic nicotinic acetylcholine receptors are blocked.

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
