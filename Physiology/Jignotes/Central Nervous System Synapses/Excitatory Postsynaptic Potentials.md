---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1116
---

# Excitatory Postsynaptic Potentials

### **Excitatory Postsynaptic Potential (EPSP)**

An Excitatory Postsynaptic Potential (EPSP) is a transient, local, and non-propagated depolarizing voltage change across the membrane of a postsynaptic neuron. It makes the postsynaptic neuron's membrane potential more positive, bringing it closer to the firing threshold required to generate an [[Action Potential]]. 

#### **Mechanism of Generation**
1. **Neurotransmitter Release:** An action potential arrives at the presynaptic nerve terminal, opening voltage-gated Ca2+ channels. The influx of calcium triggers the exocytosis of excitatory neurotransmitters into the [[Synaptic Cleft]].
2. **Receptor Binding:** The released neurotransmitters diffuse across the cleft and bind to specific Ligand-gated ion channels or G-protein-coupled receptors on the postsynaptic membrane (usually on the dendrites or soma).
3. **Ion Channel Activation:** Binding causes a conformational change that primarily opens nonselective cation channels. 
4. **Ion Influx:** Because of the strong electrochemical gradient, there is a massive influx of Sodium Ions (Na+) into the cell (and a smaller efflux of K+).
5. **Membrane Depolarization:** The influx of positive charges neutralizes some of the negative resting membrane potential, causing a localized depolarization known as the EPSP.

> [!warning] Diagram Alert
> mechanism of generation of Excitatory Postsynaptic Potential showing neurotransmitter release, sodium influx, and membrane depolarization graph

#### **Characteristics of EPSPs**
* **Magnitude:** A single EPSP is extremely small, typically altering the membrane potential by only **0.5 to 2 mV**.
* **Time Course:** The postsynaptic membrane becomes highly permeable to Sodium Ions for just 1 to 2 milliseconds. The potential peaks quickly and then slowly declines exponentially over the next 15 milliseconds as the positive charges leak out and the [[Resting Membrane Potential]] is re-established.
* **Graded Nature:** Unlike action potentials, EPSPs are graded, meaning their amplitude is directly proportional to the amount of neurotransmitter released and the number of receptors activated.
* **Safety Factor:** Most [[Central Nervous System]] synapses have a safety factor of <1. This means a single EPSP is not sufficient to reach the firing threshold (which typically requires a 10 to 20 mV depolarization). This is in stark contrast to the Neuromuscular Junction, which has a high safety factor and reliably triggers a muscle action potential with a single [[End Plate Potential]].

#### **Synaptic Integration and Summation**
Because a single EPSP is rarely strong enough to reach the threshold (-55 mV) from the resting state (-70 mV), the neuron must rely on the algebraic summation of multiple potentials. The soma acts as an electrical integrator. 

* **[[Spatial Summation]]:** Occurs when multiple presynaptic terminals, located at different spatial sites on the postsynaptic neuron, discharge neurotransmitters simultaneously. Since the neuronal soma contains a highly conductive fluid, a potential change in one part of the soma spreads almost equally everywhere. 
* **[[Temporal Summation]]:** Occurs when a single presynaptic terminal fires repetitively in rapid succession. Because an EPSP lasts up to 15 ms, a second EPSP arriving before the first has decayed will add to the previous depolarization, "piggybacking" to reach a higher amplitude.

When the summated EPSPs depolarize the membrane by +15 mV (reaching the firing level), an Action Potential is spontaneously generated.

#### **Site of Action Potential Initiation**
Even though EPSPs are generated over the extensive dendritic tree and soma, the actual Action Potential is initiated at the **Initial Segment** (just beyond the Axon Hillock). 
* *Why here?* The Initial Segment has a remarkably high density of voltage-gated Na+ channels (approximately 7 times more than the soma), giving it the lowest threshold for excitation in the entire neuron. 

#### **Common Excitatory Neurotransmitters in the CNS**
* **[[Glutamic acid|Glutamate]]:** The most abundant excitatory neurotransmitter in the brain and spinal cord, responsible for about 75% of excitatory transmission in the CNS. It acts on AMPA, Kainate, and NMDA receptors to generate EPSPs.
* **[[Acetylcholine]] (ACh):** Secreted by large pyramidal cells of the motor cortex, neurons in the basal ganglia, and autonomic neurons. In most central synapses, it exerts an excitatory effect.
* **[[Norepinephrine]]:** Often acts as an excitatory neuromodulator/neurotransmitter released from regions like the locus coeruleus to increase wakefulness and alertness.

*Mnemonic for major Excitatory Neurotransmitters:* **G.A.N.** (Generate Action Now)
* **G**lutamate
* **A**cetylcholine
* **N**orepinephrine

#### **Comparison: EPSP vs. Action Potential**

| Feature | Excitatory Postsynaptic Potential (EPSP) | Action Potential |
| :--- | :--- | :--- |
| **Propagation** | Local, non-propagated (decremental) | Actively propagated without decrement |
| **Summation** | Can be summated (Spatial & Temporal) | Cannot be summated (due to refractory periods) |
| **Amplitude** | Graded (0.5 - 2 mV) | All-or-none (large amplitude, ~100 mV) |
| **Ion Channels** | Ligand-gated ion channels | Voltage-gated ion channels |
| **Polarity** | Depolarizing only (in EPSP) | Depolarization followed by rapid repolarization |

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
