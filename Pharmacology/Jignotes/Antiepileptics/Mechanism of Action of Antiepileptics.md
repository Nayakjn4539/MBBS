---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 413
---

# Mechanism of Action of Antiepileptics

### Modulation of Voltage-Gated Sodium (Na+) Channels
The normal generation of [[Action Potential|action potentials]] in an epileptic focus involves high-frequency, repetitive neuronal firing. Blockade of voltage-gated sodium channels reduces cell membrane excitability by preventing the influx of sodium ions. These drugs exhibit use-dependent and voltage-dependent blockade, meaning they preferentially bind to and prolong the inactivated state of the sodium channel, thereby halting high-frequency discharges without interfering with normal, low-frequency firing.

*   **Enhancement of Fast Inactivation:** Drugs such as [[phenytoin]], [[carbamazepine]], [[lamotrigine]], [[oxcarbazepine]], and valproate lock the [[Ion channels and pores|sodium channels]] in a fast-inactivated state, delaying their recovery and preventing seizure spread.
*   **Enhancement of Slow Inactivation:** Drugs like lacosamide and [[rufinamide]] specifically enhance the slow inactivation of sodium channels, which also blunts repetitive firing but via a distinctly different biophysical mechanism.

> [!warning] Diagram Alert
> state-dependent blockade of sodium channels illustrating resting, open, and inactivated states with antiepileptic drug binding primarily to the inactivated state

### Modulation of Voltage-Gated Calcium (Ca2+) Channels
Calcium channels govern pacemaker currents in the [[central nervous system]] and modulate the release of neurotransmitters at the synaptic terminal.

*   **T-type Calcium Channel Blockade:** T-type calcium channels in the [[thalamus]] are responsible for the rhythmic oscillatory discharges seen in [[absence seizures]]. Drugs such as ethosuximide, valproate, and [[zonisamide]] specifically block these low-threshold currents.
    *   *Mnemonic:* **E**thosuximide **E**liminates **T**-type currents (used for petit mal / absence seizures).
*   **High-Voltage Activated (HVA) Calcium Channel Blockade ($\alpha_2\delta$ Ligands):** Drugs like [[gabapentin]] and pregabalin bind to the $\alpha_2\delta-1$ subunit of N-type calcium channels and P/Q-type calcium channels. This binding reduces calcium influx into the presynaptic terminal, subsequently decreasing the release of excitatory neurotransmitters such as glutamate.

### Enhancement of Inhibitory Neurotransmission (GABAergic System)
[[Gamma-aminobutyric acid]] (GABA) is the primary inhibitory neurotransmitter in the brain. Facilitation of GABAergic transmission increases chloride ion influx, hyperpolarizing the neuronal membrane and raising the seizure threshold.

*   **GABA-A Receptor Allosteric Modulators:** 
    *   **[[Benzodiazepines]]** (e.g., [[Anticonvulsants#Diazepam|diazepam]], clonazepam, lorazepam): Increase the *frequency* of chloride channel openings.
    *   **[[Barbiturates]]** (e.g., [[phenobarbitone]], primidone): Increase the *duration* of chloride channel openings and, at higher doses, can directly mimic GABA.
*   **GABA Reuptake Inhibitors:** [[Tiagabine]] blocks the GABA transporter 1 (GAT-1) located on neurons and glial cells, preventing the reuptake of GABA and prolonging its inhibitory action in the [[synaptic cleft]].
*   **GABA Transaminase Inhibitors:** [[Vigabatrin]] acts as an irreversible inhibitor of GABA transaminase (GABA-T), the enzyme responsible for the degradation of GABA. This leads to increased intracellular and synaptic stores of GABA.

> [!warning] Diagram Alert
> GABA-A receptor macromolecular complex detailing specific binding sites for GABA, benzodiazepines, and barbiturates leading to chloride influx

### Attenuation of Excitatory Neurotransmission (Glutamatergic System)
Glutamate mediates the majority of excitatory signals in the central nervous system via ionotropic receptors such as NMDA receptors and AMPA receptors.

*   **AMPA Receptor Antagonists:** [[Perampanel]] acts as a selective, non-competitive antagonist at the AMPA receptor, preventing glutamate-mediated excitation and preventing the spread of seizure activity.
*   **NMDA Receptor Antagonists:** Felbamate competes at the glycine binding site of the NMDA receptor, directly dampening excitatory currents.
*   **Glutamate Release Inhibitors:** Lamotrigine and [[topiramate]], via their action on presynaptic sodium channels and calcium channels, substantially decrease the pathological release of glutamate.

### Modulation of Potassium (K+) Channels
Opening of voltage-gated potassium channels leads to an outward flux of potassium ions, which hyperpolarizes the neuron and shifts it away from the threshold required to fire an action potential.
*   **Potassium Channel Openers:** Ezogabine (Retigabine) acts primarily by enhancing transmembrane potassium currents via KCNQ voltage-gated potassium channels ($K_v7$), thereby stabilizing the [[resting membrane potential]].

### Modulation of Synaptic Vesicle Proteins
*   **SV2A Ligands:** [[Levetiracetam]] and its analog [[brivaracetam]] bind specifically to Synaptic Vesicle Protein 2A (SV2A), a ubiquitous protein found on the membrane of synaptic vesicles. This binding is believed to modify the exocytosis of excitatory neurotransmitters during high-frequency firing, dampening the generation of epileptic bursts.

### Broad-Spectrum Drugs with Multiple Mechanisms
Many broad-spectrum antiepileptic drugs employ a combination of the above mechanisms to confer a wider therapeutic reach.

| Antiepileptic Drug | Established Mechanisms of Action |
| :--- | :--- |
| **Valproic Acid / [[Sodium Valproate]]** | 1. Prolongs fast inactivation of sodium channels <br> 2. Inhibits T-type calcium channels <br> 3. Enhances GABA synthesis and inhibits its degradation. |
| **Topiramate** | 1. Blocks voltage-gated sodium channels <br> 2. Potentiates GABA-A receptors <br> 3. Antagonizes AMPA receptors / Kainate receptors <br> 4. Weak carbonic anhydrase inhibition. |
| **Zonisamide** | 1. Blocks voltage-gated sodium channels <br> 2. Blocks T-type calcium channels <br> 3. Mild carbonic anhydrase inhibition. |
| **Felbamate** | 1. Blocks voltage-gated sodium channels <br> 2. NMDA receptor blockade (via glycine binding site) <br> 3. Potentiates GABA-A receptors. |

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
