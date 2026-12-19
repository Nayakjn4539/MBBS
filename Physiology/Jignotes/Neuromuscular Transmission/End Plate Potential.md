---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 106
---

# End Plate Potential

### Genesis of End Plate Potential (EPP)

The end plate potential (EPP) is a localized, graded depolarization occurring at the motor end plate of a skeletal muscle fiber in response to signals from a motor neuron. 

* **Mechanism**: When a nerve impulse arrives at the presynaptic terminal, it triggers the [[exocytosis]] of [[acetylcholine]] (ACh) vesicles into the [[synaptic cleft]]. 
* **Receptor Binding**: ACh diffuses across the cleft and binds to nicotinic acetylcholine receptors (ligand-gated ion channels) located at the crests of the junctional folds on the postsynaptic membrane.
* **Ion Flux**: The opening of these channels allows a massive influx of sodium ions (Na+) down their concentration and electrical gradients, along with a smaller efflux of potassium ions (K+).
* **Depolarization**: The net entry of positive charges neutralizes the highly negative [[resting membrane potential]] (-80 to -90 mV), causing the localized membrane potential to rise in the positive direction by as much as 50 to 75 mV. This specific local depolarization is the end plate potential.

> [!warning] Diagram Alert
> flowchart showing arrival of action potential to the release of acetylcholine and the subsequent genesis of the end plate potential and muscle action potential

### Characteristics of the End Plate Potential

* **Graded and Local**: The EPP is a graded potential, meaning its magnitude depends on the amount of [[Neurotransmitter Exocytosis|neurotransmitter]] released. It is non-propagated and decays exponentially as it spreads passively away from the end plate.
* **Excitatory Nature**: In skeletal muscle, the EPP is always a depolarizing (excitatory) potential.
* **Action Potential Initiation**: An EPP normally rises quickly to reach the firing threshold (which requires a potential increase of about 15 to 30 mV). Once threshold is reached, adjacent voltage-gated sodium channels open, generating a propagated muscle action potential that travels across the [[sarcolemma]] to initiate muscle contraction.

### The Safety Factor

The normal EPP generated at the neuromuscular junction is approximately 70 mV, which is vastly larger than the minimum 15 mV depolarization required to bring the muscle membrane to threshold. 

* **Definition**: This massive physiological reserve is known as the safety factor. 
* **Mechanism**: The motor nerve releases enough ACh to activate about 10 times the number of [[nicotinic receptors]] strictly required to trigger an [[action potential]]. 
* **Significance**: Because of this 10-fold safety factor, stimulation of a healthy motor neuron almost never fails to excite its target muscle fibers, preventing conduction failure even under conditions of fatigue or minor receptor loss.

### Miniature End Plate Potential (MEPP)

Even when the motor nerve is completely at rest, the motor end plate exhibits tiny, spontaneous depolarizations known as miniature end plate potentials (MEPPs).

* **Quantal Release**: MEPPs are caused by the random, spontaneous release of the contents of a single synaptic vesicle (a quantal event) due to Brownian movement within the presynaptic terminal.
* **Magnitude**: Each vesicle contains about 4,000 to 10,000 molecules of ACh. The release of a single vesicle opens around 2,000 ACh channels, generating a minute potential change of about 0.5 mV.
* **Functional Impact**: Because MEPPs are extremely small and far below the threshold required to activate voltage-gated sodium channels, they do not trigger a muscle action potential on their own.

### Clinical & Applied Physiology: Weakening of the EPP

Various toxins, drugs, and disease states can compromise the EPP, potentially dropping it below threshold and leading to muscle weakness or flaccid paralysis.

* **Curare**: Acts as a competitive blocker of nicotinic acetylcholine receptors. ACh is released normally but cannot bind to its receptors, resulting in an EPP that is too weak to elicit a muscle action potential.
* **[[Botulinum Toxin]]**: Cleaves essential docking proteins (like SNAP-25) in the nerve terminal, preventing the exocytosis of ACh. The drastically reduced ACh release leads to a sub-threshold EPP and profound muscle paralysis.
* **[[Myasthenia Gravis]]**: An autoimmune disease characterized by the presence of autoantibodies against nicotinic acetylcholine receptors on the motor end plate. The destruction and reduced number of these receptors drastically lowers the safety factor. With repeated stimulation, the normal decline in ACh release (presynaptic rundown) results in an EPP that fails to reach threshold, causing severe [[muscle fatigue]].

> **Mnemonic to remember EPP inhibitors:**  
> **B**otulinum blocks **B**efore the cleft (inhibits ACh release).  
> **C**urare **C**ompetes in the **C**left (blocks ACh receptors).  
> **M**yasthenia **M**utilates the **M**uscle side (autoantibodies destroy receptors).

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
