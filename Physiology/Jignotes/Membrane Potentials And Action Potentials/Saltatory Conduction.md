---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 75
---

# Saltatory Conduction

Saltatory conduction is the highly efficient mechanism by which an [[action potential]] propagates rapidly along a myelinated nerve fiber. The term originates from the Latin word *saltare*, meaning "to leap" or "to dance," accurately describing how the electrical impulse appears to "jump" from one node of Ranvier to the next, bypassing the insulated segments of the axon. 

> [!warning] Diagram Alert
> A myelinated axon showing the myelin sheath, Nodes of Ranvier, and the jumping electrical current of saltatory conduction

#### Anatomical Basis
To fully understand the mechanics of saltatory conduction, one must examine the specific structural adaptations of a myelinated axon:
*   **Myelin Sheath:** A thick, lipid-rich insulating layer enveloping the axon. It is formed by concentric layers of [[Leprosy|Schwann cells]] in the [[peripheral nervous system]] and by oligodendrocytes in the [[central nervous system]]. The myelin sheath acts as a potent electrical insulator that exhibits high membrane resistance and low membrane capacitance, effectively preventing the leakage of ions across the covered segments of the axolemma.
*   **Nodes of Ranvier:** These are short, uninsulated gaps (approximately 1 to 3 millimeters apart) occurring between adjacent myelin segments. The [[cell membrane]] at these nodes possesses a remarkably high concentration of voltage-gated sodium channels (approximately 2,000 to 12,000/µm²) compared to the internodal regions.

#### Mechanism of Action
Because the myelin sheath acts as an effective insulator, electrical current cannot flow directly across the myelinated portions of the axon. Instead, propagation occurs sequentially at the nodes:
1.  When an action potential is generated at the initial segment, a massive influx of sodium ions depolarizes the local membrane.
2.  Because the myelin sheath prevents transmural ion leakage, the positive electrical charges are forced to flow longitudinally through the internal axoplasm to the next node of Ranvier.
3.  This local circuit of current flow easily depolarizes the adjacent node to its threshold potential, triggering the opening of its abundant voltage-gated sodium channels.
4.  A new action potential is generated at this node, and the current rapidly sweeps through the axoplasm to the subsequent node, repeating the regenerative cycle.

#### Physiological Significance
Saltatory conduction provides two profound evolutionary and physiological advantages to the [[Examination of the Newborn#Nervous System|nervous system]]:
*   **Increased Conduction Velocity:** By allowing the depolarizing current to bypass the internodal regions, the action potential travels much faster. A myelinated nerve fiber can conduct impulses at speeds 5 to 50 times faster than an unmyelinated fiber of the equivalent size (reaching speeds up to 120 m/s).
*   **Conservation of Energy:** Because ion fluxes (Na+ influx and K+ efflux) only occur at the small nodes of Ranvier rather than along the entire length of the axon, vastly fewer ions cross the cell membrane. Consequently, the Na+-K+ ATPase pump requires significantly less [[adenosine triphosphate]] (ATP) to re-establish the [[resting membrane potential]], making the process highly energy-efficient.

#### Myelinated vs. Unmyelinated Fibers

| Feature | Myelinated Nerve Fiber | Unmyelinated Nerve Fiber |
| :--- | :--- | :--- |
| **Conduction Type** | Saltatory conduction (jumping) | Continuous, uniform propagation |
| **Speed** | Fast (up to 120 m/s) | Slow (typically < 2 m/s) |
| **Energy Expenditure** | Low (conserves cellular ATP) | High (requires immense Na+-K+ ATPase pump activity) |
| **Ion Channel Distribution** | Highly concentrated at Nodes of Ranvier | Distributed uniformly along the axolemma |
| **Clinical Examples** | Type A fibers (e.g., somatic motor neurons, proprioceptors) | Type C fibers (e.g., postganglionic autonomic fibers, slow pain fibers) |

#### Clinical Correlation: Demyelinating Diseases
Pathologies that destroy the myelin sheath critically disrupt saltatory conduction, resulting in profound neurological deficits.
*   **[[Multiple Sclerosis]] (MS):** An autoimmune disorder characterized by the destruction of myelin in the central nervous system. The loss of myelin exposes internodal segments that inherently lack sufficient voltage-gated sodium channels to propagate the signal. Instead, these segments leak potassium ions, causing hyperpolarization and a complete failure to conduct action potentials. This leads to progressive symptoms including paraparesis, paresthesia, spasticity, and visual disturbances.

> **Mnemonic:** 
> To remember the physiological benefits of Saltatory Conduction, think of the word **JEEP**:
> **J**ump (Action potentials *jump* from node to node)
> **E**nergy **E**fficient (Conserves ATP for the Na+/K+ pump)
> **P**rogress is fast (Significantly increases conduction velocity)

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
