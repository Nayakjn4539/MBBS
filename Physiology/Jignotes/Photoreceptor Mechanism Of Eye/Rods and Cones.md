---
status: pending
tags: []
subject: Physiology
topic: Photoreceptor Mechanism Of Eye
up: 1416
---

# Rods and Cones

### Structure of Photoreceptors

The [[retina]] contains highly specialized sensory neurons known as photoreceptors, which convert light energy into electrical signals. These cells are broadly divided into two structural and functional categories: rods and cones. 

> [!warning] Diagram Alert
> structure of a rod and a cone cell including outer segment inner segment and synaptic terminal

Both types of photoreceptors share a similar morphological blueprint composed of three primary regions:
*   **Outer Segment**: A highly modified cilium consisting of a stack of membranous disks. These disks contain the light-sensitive photopigments necessary for absorbing photons. In rods, the outer segment is long and cylindrical, whereas in cones, it is shorter and tapered.
*   **Inner Segment**: Contains the [[nucleus]], numerous [[mitochondria]], and other cellular organelles. This region is the metabolic powerhouse of the cell, providing the massive amounts of ATP required for the phototransduction process.
*   **Synaptic Terminal**: Located at the base of the cell. It stores and releases the inhibitory neurotransmitter glutamate onto the adjacent bipolar cells and horizontal cells in the retina.

### Comparison of Rods and Cones

The distribution and physiological properties of rods and cones allow the human eye to see across a vast range of lighting conditions.

| Feature | Rods | Cones |
| :--- | :--- | :--- |
| **Abundance** | Very high (~120 million per eye) | Lower (~6 million per eye) |
| **Retinal Location** | High concentration in the peripheral retina | Concentrated strictly in the fovea centralis |
| **Sensitivity to Light** | Extremely high; specialized for scotopic vision (dim light/night vision) | Low; specialized for photopic vision (bright daylight) |
| **Visual Acuity** | Low; high degree of neural convergence | High; one-to-one synapse with bipolar cells in the fovea |
| **Color Vision** | Absent (black and white vision only) | Present (red, green, and blue light absorption) |
| **Photopigment** | [[Photopigments and Rhodopsin\|Rhodopsin]] (visual purple) | Photopsins (color pigments) |

> **Mnemonic:** 
> Remember **R**ods are for **R**oaming in the dark (high sensitivity, night vision). 
> Remember **C**ones are for **C**olor and **C**larity (high visual acuity).

### The Photopigments

The light-absorbing molecules in the outer segment disks are crucial for initiating vision. The primary pigment in rods is rhodopsin, which consists of two tightly bound components:
1.  **Opsin**: A transmembrane G-protein-coupled receptor (GPCR).
2.  **Retinal**: A light-absorbing aldehyde derivative of Vitamin A. 

*Clinical Note:* A deficiency in dietary Vitamin A limits the synthesis of retinal, resulting in [[Retinitis Pigmentosa and Night Blindness|night blindness]] (nyctalopia) due to impaired rod function.

### Mechanism of Phototransduction

Unlike most other sensory neurons that depolarize when stimulated, photoreceptors are unique because they are **depolarized in the dark** and **hyperpolarize in response to light**.

> [!warning] Diagram Alert
> phototransduction cascade showing light hitting rhodopsin activating transducin phosphodiesterase and closing sodium channels

#### 1. In the Dark (The Dark Current)
*   In the absence of light, intracellular levels of cyclic guanosine monophosphate (cGMP) are remarkably high.
*   cGMP constantly binds to and opens cGMP-gated non-selective cation channels in the outer segment membrane.
*   This allows a steady influx of Na+ and Ca2+ into the cell, creating a depolarizing current known as the **[[dark current]]**.
*   Because of the dark current, the resting membrane potential of the photoreceptor is relatively depolarized (around -40 mV).
*   This continuous depolarization causes voltage-gated Ca2+ channels at the synaptic terminal to remain open, resulting in the continuous release of the neurotransmitter glutamate.
*   Depending on the specific receptor type on the downstream neuron, this steady glutamate release generally inhibits ON-center bipolar cells.

#### 2. In the Light (Phototransduction Cascade)
*   A photon of light strikes rhodopsin in the outer segment.
*   The light energy causes a rapid conformational change in the pigment, converting **11-cis retinal** into its active isomer, **all-trans retinal**. This separation process is called **bleaching** (changing the pigment from rosy red to pale yellow).
*   The altered rhodopsin activates an associated heterotrimeric G-protein known as **transducin** (specifically the Tα subunit).
*   Activated transducin subsequently activates the enzyme **phosphodiesterase** (PDE).
*   Phosphodiesterase rapidly hydrolyzes intracellular cGMP into an inactive form (5'-GMP), causing a sharp drop in cytosolic cGMP levels.
*   Without cGMP bound to them, the cGMP-gated cation channels close, abruptly halting the influx of Na+ and Ca2+.
*   As positive ions stop entering (while K+ continues to leak out through potassium channels), the cell rapidly **hyperpolarizes** (membrane potential drops to around -70 mV).
*   Hyperpolarization closes the voltage-gated Ca2+ channels at the synaptic terminal, causing a **decrease in the release of glutamate**.
*   The reduction in glutamate release removes the inhibition on the ON-center bipolar cells, thereby exciting them and propagating the visual signal through the ganglion cells and down the [[optic nerve]] to the brain.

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
