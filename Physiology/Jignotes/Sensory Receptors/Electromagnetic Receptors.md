---
status: pending
tags: []
subject: Physiology
topic: Sensory Receptors
up: 1134
---

# Electromagnetic Receptors

Electromagnetic receptors are a specialized class of sensory receptors that detect light on the [[retina]] of the eye. Through the principle of differential sensitivity, these receptors are highly responsive to photons but remain almost completely nonresponsive to normal ranges of heat, cold, mechanical pressure, or chemical changes in the blood.

#### Types of Electromagnetic Receptors
The two primary types of electromagnetic receptors in the human eye are rods and cones.
*   **Rods**: Abundant in the extrafoveal (peripheral) portion of the retina.
*   **Cones**: The exclusive receptor type found in the fovea centralis, which is the area of the retina with the highest visual acuity.

*(Mnemonic: **C**ones are for **C**olor and **C**entral vision; **R**ods are for **R**educed light and **R**ural/peripheral vision.)*

> [!warning] Diagram Alert
> diagram showing the structure of a rod and cone cell, including the outer segment with membrane disks, inner segment, and synaptic terminal

#### Structure of Photoreceptors
Rods and cones are specially structured neurons that convert light energy into chemical energy, which is then transmitted as a synaptic potential to bipolar cells. Each receptor cell consists of the following components:
1.  **Outer Segment**: A modified cilium that contains the photopigments necessary for light absorption.
2.  **Inner Segment**: Contains the [[nucleus]] and numerous [[mitochondria]] that provide the energy required for the [[phototransduction]] process.
3.  **Synaptic Terminal**: Located at the base of the cell, it releases neurotransmitters when light strikes the eye.

*Note: The optic disk is the area where the [[optic nerve]] and blood vessels exit the eye; it is completely devoid of photoreceptors and creates the physiological blind spot in the visual field.*

#### Mechanism of Phototransduction
The process of converting light into an electrical signal involves a precise cascade of biochemical and electrical events:
*   **In the Dark**:
    *   The retinal portion of the photopigment (e.g., [[Photopigments and Rhodopsin|rhodopsin]]) rests in the **11-cis configuration**.
    *   A cGMP-gated channel (a nonselective cation channel) in the photoreceptor membrane is open, allowing Na+ and Ca2+ to enter the cell.
*   **In the Light**:
    *   The absorption of a photon changes the shape of the retinal, converting it to the **all-trans isomer**.
    *   This conformational change alters the opsin protein, which subsequently activates an associated heterotrimeric [[G Proteins|G-protein]] called transducin.
    *   Through further downstream effects, the cGMP-gated channels close, causing the intracellular concentration of Na+ and Ca2+ to decrease.
    *   This closure causes the cell membrane to hyperpolarize, altering the chemical energy and synaptic potential transmitted to the bipolar cells.

#### Summary of Receptors

| Receptor Type | Location | Photopigment |
| :--- | :--- | :--- |
| **Rods** | Extrafoveal (peripheral) portion of the retina | Rhodopsin |
| **Cones** | Exclusively in the fovea centralis | Cone photopigments |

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
