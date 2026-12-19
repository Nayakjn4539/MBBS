---
status: pending
tags: []
subject: Physiology
topic: Photoreceptor Mechanism Of Eye
up: 1419
---

# Dark Current

### Definition of Dark Current
The dark current is the continuous inward flow of positively charged ions (primarily Na+ and Ca2+) into the outer segment of a photoreceptor when the eye is in an un-stimulated, dark state. Unlike most neurons which rest in a hyperpolarized state, photoreceptors are actively kept in a state of depolarization in the dark.

### Mechanism in the Dark State (Active Dark Current)
In complete darkness, the photoreceptor cell is highly active due to the following sequence of events:
*   **Photopigment Configuration:** The visual pigment inside the photoreceptor contains retinal in the 11-cis retinal configuration.
*   **High cGMP Levels:** Intracellular levels of cGMP are kept high.
*   **Channel Opening:** The high concentration of cGMP keeps cGMP-gated, nonselective cation channels open. 
*   **Ion Influx:** There is a steady, continuous influx of Na+ and Ca2+ into the cell through these channels, which is appropriately termed the dark current (or funny current).
*   **Depolarization:** This continuous influx of positive ions maintains the photoreceptor membrane in a state of depolarization.
*   **Neurotransmitter Release:** Due to this chronic depolarization, the photoreceptor continuously releases the neurotransmitter glutamate from its synaptic terminal onto adjacent bipolar cells.

> [!warning] Diagram Alert
> Flowchart demonstrating the Dark Current mechanism in a rod cell and the subsequent Phototransduction cascade when exposed to light

### Mechanism in the Light State (Stopping the Dark Current)
When light strikes the retina, a process called phototransduction occurs, which actively shuts down the dark current:
*   **Isomerization:** Absorption of a light photon causes the 11-cis retinal to instantly change its shape, converting into the all-trans retinal isomer.
*   **G-Protein Activation:** This structural change activates opsin, which in turn activates its associated heterotrimeric G-protein, known as transducin.
*   **Enzyme Activation:** Activated transducin stimulates phosphodiesterase, an enzyme responsible for degrading cyclic nucleotides.
*   **Reduction of cGMP:** The activated phosphodiesterase rapidly breaks down and decreases the intracellular concentration of cGMP.
*   **Channel Closure:** As cGMP levels drop, the cGMP-gated cation channels close, abruptly halting the influx of Na+ and Ca2+.
*   **Hyperpolarization:** With the dark current blocked, the cell undergoes hyperpolarization.
*   **Neurotransmitter Inhibition:** The hyperpolarized state results in a decreased or completely stopped release of glutamate at the synapse. 

### Comparison Table: Photoreceptors in Dark vs. Light

| Feature | Dark State | Light State |
| :--- | :--- | :--- |
| **Retinal Conformation** | 11-cis retinal | all-trans retinal |
| **cGMP Levels** | High | Low |
| **cGMP-Gated Na+ Channels** | Open (Active dark current) | Closed |
| **Membrane Potential** | Depolarization | Hyperpolarization |
| **Glutamate Release** | High / Continuous | Decreased / Stopped |

> **💡 Easy to Remember Mnemonic for the Dark State:**
> Remember the word **DARK**!
> **D** - **D**epolarized state
> **A** - **A**bundant cGMP
> **R** - **R**elease of Glutamate continuously
> **K** - **K**ations (Na+ and Ca2+) enter the cell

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
