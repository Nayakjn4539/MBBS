---
status: pending
tags: []
subject: Physiology
topic: Photoreceptor Mechanism Of Eye
up: 1418
---

# Phototransduction

### Photoreceptor Mechanism: Phototransduction

Phototransduction is the process by which light energy is converted into a neural electrical signal within the photoreceptor cells of the [[retina]]. This process involves a complex cascade of biochemical and electrical events occurring primarily in the outer segments of the rods and cones.

#### Functional Anatomy of Photoreceptors
*   **Outer Segment:** A modified cilium containing stacked membranous disks rich in photopigments (e.g., [[Photopigments and Rhodopsin|rhodopsin]]) responsible for absorbing light. 
*   **Inner Segment:** Contains the nucleus and numerous mitochondria to provide energy for the phototransduction process.
*   **Synaptic Terminal:** Releases the neurotransmitter glutamate to communicate with downstream bipolar cells.

> [!warning] Diagram Alert
> Anatomy of a rod and cone cell highlighting the outer segment disks, inner segment organelles, and synaptic terminal

#### The Photopigment: Rhodopsin
In rods, the primary photopigment is rhodopsin (visual purple), which is embedded in the disk membranes. 
*   It consists of two components:
    1.  **Opsin:** A transmembrane [[G Proteins|G-protein coupled receptor]] (GPCR).
    2.  **Retinal:** A light-absorbing aldehyde derivative of [[vitamin A]]. 

#### Mechanism in the Dark: The [[Dark Current]]
Unlike most neurons that depolarize when stimulated, photoreceptors are actively depolarized in the *absence* of light.
1.  In the dark, retinal exists in its resting **11-*cis* configuration**.
2.  Intracellular levels of the second messenger **cyclic GMP (cGMP)** are continuously high.
3.  cGMP binds to and opens **cGMP-gated cation channels** in the outer segment membrane.
4.  This allows a steady influx of **[[sodium]] (Na+)** and **[[calcium]] (Ca2+)** into the cell, a flow known as the dark current.
5.  The influx of positive ions keeps the resting membrane potential partially depolarized (around -40 mV).
6.  This depolarization triggers the continuous exocytosis of the inhibitory/excitatory neurotransmitter **glutamate** from the synaptic terminal onto downstream bipolar cells.

#### Mechanism in the Light: The Phototransduction Cascade
When a photon of light strikes the eye, the following cascade is initiated:
1.  **Photoisomerization:** Light energy is absorbed by rhodopsin, causing the 11-*cis* retinal to rapidly change shape into the **all-*trans* retinal** isomer.
2.  **Receptor Activation:** This shape change causes rhodopsin to undergo a conformational shift (bleaching), becoming highly active.
3.  **G-protein Activation:** Activated rhodopsin interacts with and activates its associated heterotrimeric G-protein, **transducin**.
4.  **Enzyme Activation:** Activated transducin then activates the effector enzyme **phosphodiesterase (PDE)**.
5.  **Destruction of cGMP:** PDE rapidly hydrolyzes intracellular cGMP into 5'-GMP, drastically lowering the concentration of cGMP in the outer segment.
6.  **Channel Closure:** The drop in cGMP causes the cGMP-gated cation channels to close.
7.  **Hyperpolarization:** The sudden cessation of Na+ and Ca2+ influx, while K+ continues to efflux, causes the cell membrane to become more negative. This hyperpolarization is the actual **[[photoreceptor potential]]**.
8.  **Decreased Neurotransmitter Release:** The hyperpolarized state halts the release of **glutamate** at the synaptic terminal.

> [!warning] Diagram Alert
> Phototransduction cascade showing the sequence from light hitting rhodopsin to the closure of cGMP-gated channels and subsequent hyperpolarization

#### Downstream Effects on Bipolar Cells
The reduction in glutamate release alters the activity of the connecting bipolar cells:
*   **On-center bipolar cells:** Have metabotropic glutamate receptors that are normally *inhibited* by glutamate. When light reduces glutamate release, these cells **depolarize** and become excited.
*   **Off-center bipolar cells:** Have ionotropic glutamate receptors that are normally *excited* by glutamate. When light reduces glutamate release, these cells **hyperpolarize**.

#### Termination and Recovery of the Visual Signal
To allow the eye to continuously respond to changing light conditions, the cascade must be rapidly deactivated:
1.  **Rhodopsin Kinase:** Phosphorylates the light-activated rhodopsin.
2.  **Arrestin:** A cytosolic protein that binds to the phosphorylated rhodopsin, completely preventing it from activating more transducin.
3.  **Guanylyl Cyclase Activation:** The closure of cation channels leads to a drop in intracellular Ca2+. This low Ca2+ concentration stimulates guanylyl cyclase (to produce more cGMP) and inhibits phosphodiesterase. 
4.  Rising cGMP levels reopen the cation channels, restoring the dark current and preparing the photoreceptor for the next light stimulus.

### Comparison of Photoreceptor States

| Feature | Dark State | Light State |
| :--- | :--- | :--- |
| **Retinal Conformation** | 11-*cis* retinal | *All-trans* retinal |
| **Transducin / PDE** | Inactive | Active |
| **cGMP Levels** | High | Low |
| **Cation Channels** | Open | Closed |
| **Membrane Potential** | Depolarization (-40 mV) | Hyperpolarization (-70 mV) |
| **Glutamate Release** | High / Continuous | Low / Stopped |

**Mnemonic for the Light Cascade:**
***"Light Strikes, Retinal Flips, Transducin Trips, PDE Clips, cGMP Dips, Channels Zip!"***
* **Light Strikes:** Photon hits rhodopsin.
* **Retinal Flips:** 11-*cis* to all-*trans*.
* **Transducin Trips:** G-protein is activated.
* **PDE Clips:** Phosphodiesterase breaks down cGMP.
* **cGMP Dips:** Intracellular cGMP levels fall.
* **Channels Zip:** Cation channels close (causing hyperpolarization).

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
