---
status: pending
tags: []
subject: Physiology
topic: Photoreceptor Mechanism Of Eye
up: 1417
---

# Photopigments and Rhodopsin

### Structure of Photoreceptors
*   Photoreceptors are specialized neurons in the retina that act as receptors for light stimuli and consist of rods and cones.
*   **Outer Segment:** A modified cilium that contains stacked membrane disks loaded with photopigments.
*   **Inner Segment:** Contains the nucleus and numerous [[mitochondria]] that provide the necessary energy for the [[phototransduction]] process.
*   **Synaptic Terminal:** Forms a base that releases the neurotransmitter glutamate onto bipolar cells in response to light striking the eye.

### Photopigments: Focus on Rhodopsin
*   **[[Photopigments and Rhodopsin|Rhodopsin]]** (also known as visual purple) is the primary photosensitive pigment found in the rods.
*   It is composed of two main components:
    *   **Retinal**: An aldehyde derivative of [[Vitamin A]].
    *   **Opsin**: A G-protein-coupled receptor (GPCR).
*   **Molecular Structure:** Retinal is attached to opsin via a lysine residue at position 296 within the 7th transmembrane domain of the [[G Proteins|GPCR]].

### The Phototransduction Cascade
> [!warning] Diagram Alert
> Flowchart showing the steps of the phototransduction cascade from light striking rhodopsin to the hyperpolarization of the photoreceptor cell

#### 1. The Dark State (Dark Current)
*   In the dark, the retinal molecule inside rhodopsin exists in the **11-cis configuration**.
*   Intracellular levels of cyclic GMP (cGMP) are maintained at a high concentration.
*   This high concentration of cGMP binds to and opens **cGMP-gated cation channels** located in the outer segment membrane, which act as nonselective channels for Na+ and Ca2+.
*   The steady, continuous inward flow of Na+ and Ca2+ creates what is known as the **[[dark current]]**.
*   The influx of cations keeps the photoreceptor in a **depolarized** state.
*   This continuous depolarization drives the constant synaptic release of the neurotransmitter **glutamate**.

#### 2. The Light State (Light-Induced Hyperpolarization)
*   **Photoisomerization:** When incident light strikes the eye, it changes the physical shape of retinal, instantly converting it from the 11-cis isomer to the **all-trans isomer**.
*   **Activation of Opsin:** This structural shift alters the configuration of opsin, transitioning it into its active state.
*   **G-Protein Activation:** Activated opsin then activates its associated heterotrimeric G-protein, known as **transducin** (composed of Tα, Gβ1, and Gγ1 subunits).
*   **Enzyme Activation:** Transducin activates the enzyme **phosphodiesterase**.
*   **Destruction of cGMP:** Activated phosphodiesterase rapidly hydrolyzes cyclic GMP, drastically dropping its cytoplasmic concentration.
*   **Channel Closure:** Without cGMP to hold them open, the cGMP-gated cation channels rapidly close.
*   **Hyperpolarization:** The sudden blockage of Na+ and Ca2+ influx causes the cell membrane to **hyperpolarize**.
*   **Decreased Neurotransmitter Release:** Membrane hyperpolarization halts the release of glutamate, ultimately generating an electrical signal in the downstream bipolar cells and subsequently the ganglion cells.

### Bleaching and Regeneration
*   **Bleaching:** Following its conversion to the all-trans-retinal form, the molecule physically separates from the opsin. This separation alters the pigment's color from a rosy red to a pale yellow, a physiological process properly termed bleaching.
*   **Role of Vitamin A:** Vitamin A is strictly required for the continuous synthesis and regeneration of retinal. A systemic deficiency directly leads to visual abnormalities, particularly compromising night vision.

### Signal Termination
To ensure the eye can rapidly adapt and respond to constantly changing visual environments, the light-activated state must be swiftly deactivated:
*   **Rhodopsin kinase** phosphorylates the active, light-stimulated rhodopsin.
*   A cytosolic protein called **beta-arrestin** subsequently binds to the phosphorylated rhodopsin, terminating its activity and arresting the transduction cascade.
*   The resultant drop in intracellular Ca2+ (due to closed channels) stimulates **guanylyl cyclase** and relieves the inhibition on it, actively restoring cGMP levels to reopen the cation channels.

### Summary Comparison: Dark vs. Light States

| Physiological Feature | Dark State | Light State |
| :--- | :--- | :--- |
| **Retinal Conformation** | 11-cis isomer | All-trans isomer |
| **Intracellular cGMP Levels**| High | Low |
| **cGMP-gated Channels** | Open | Closed |
| **Membrane Potential** | Depolarized (Dark Current) | Hyperpolarized |
| **Glutamate Release** | High (Continuous) | Decreased / Stopped |

> **Mnemonic:** **"Dark is Depolarized"** 
> *In the dark, the channels are Open, causing Depolarization and neurotransmitter Discharge.* 
> *Light LOWERS everything: lowers cGMP, lowers Na+/Ca2+ influx, and lowers glutamate release.*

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
