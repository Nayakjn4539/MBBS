---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 265
---
# Cytochrome C

Cytochrome C is a highly conserved, small, globular peripheral membrane protein that plays a dual role in cellular survival and death. It acts as a crucial mobile [[Squalene Pathway|electron carrier]] in the Electron Transport Chain (ETC) for ATP production and serves as a primary trigger for [[apoptosis]] when released into the [[cytosol]].

#### Structural Characteristics
*   **Location:** It is loosely bound to the outer surface of the [[ATP Synthase|inner mitochondrial membrane]].
*   **Solubility:** Unlike most other cytochromes (which are lipid-soluble and fixed within the membrane), Cytochrome C is *water-soluble* and easily diffusible.
*   **Prosthetic Group:** It contains a [[heme]] group, specifically a porphyrin ring coordinated with a central iron atom.
*   **Valence Oscillation:** The central iron atom of the heme group reversibly oscillates between the **ferrous state** (Fe2+, reduced) and the **ferric state** (Fe3+, oxidized) during electron transfer.
*   **Capacity:** It functions strictly as a *single-electron carrier*.

> [!warning] Diagram Alert
> structural location of cytochrome c loosely tethered to the outer aspect of the inner mitochondrial membrane between complex iii and iv

#### Role in the Electron Transport Chain
In the Electron Transport Chain, Cytochrome C acts as a mobile shuttle connecting two major transmembrane complexes:
*   **Electron Acceptance:** It collects a single electron from [[Complex III]] (also known as Ubiquinol-Cytochrome c Oxidoreductase or Cytochrome bc1 complex). The Q cycle within Complex III facilitates the switch from a two-electron carrier (ubiquinol) to the single-electron carrier Cytochrome C.
*   **Electron Delivery:** It transports the electron to [[Complex IV]] (Cytochrome c Oxidase), specifically transferring it to the CuA redox center of the complex.
*   **Sequential Transfer:** The overall flow in this segment is: Cytochrome c1 (in Complex III) → Cytochrome C → CuA (in Complex IV) → Cytochrome a → Cytochrome a3 → CuB → Molecular Oxygen.

#### Role in Apoptosis (Programmed Cell Death)
Cytochrome C acts as a primary mediator of the intrinsic apoptotic pathway.
1.  **Stress Trigger:** Oxidative stress, [[reactive oxygen species]] (ROS), or increased mitochondrial calcium leads to mitochondrial membrane permeabilization (MMP).
2.  **Pore Opening:** This causes the transient or permanent opening of the mitochondrial permeability transition pore (MPTP).
3.  **Release:** Because Cytochrome C is loosely bound as a peripheral protein, the dissipation of the proton gradient and opening of the pore release it from the mitochondria into the cytosol.
4.  **Apoptosome Formation:** In the cytosol, it complexes with other pro-apoptotic factors (such as Apaf-1) to form the apoptosome.
5.  **Caspase Activation:** The apoptosome activates initiator caspases, which in turn activate effector caspases, ultimately culminating in apoptosis and cell death.

> [!warning] Diagram Alert
> flowchart showing cytochrome c release from mitochondria through the mptp, forming the apoptosome, and activating the caspase cascade

#### Comparisons

**Table 1: Cytochrome C vs. Other [[Cytochromes]] in the ETC**

| Feature | Cytochrome C | Cytochrome b, Cytochrome c1, & Cytochrome a/a3 |
| :--- | :--- | :--- |
| **Mobility** | Mobile electron carrier | Fixed components of the membrane |
| **Solubility** | Water-soluble (hydrophilic) | Lipid-soluble (hydrophobic) |
| **Membrane association** | Peripheral membrane protein | Integral membrane proteins |

**Table 2: [[Hemoglobin]] vs. Cytochrome C**

| Feature | Hemoglobin | Cytochrome C |
| :--- | :--- | :--- |
| **Prosthetic Group** | Heme | Heme |
| **Primary Function** | Carrier of oxygen (O2) | Carrier of electrons |

#### Mnemonic
To easily remember the specific properties and roles of Cytochrome C, use **CYTOC**:
**C** - **C**omplex III to IV shuttle
**Y** - **Y**ields electrons one at a time
**T** - **T**riggers apoptosis
**O** - **O**uter surface of the inner mitochondrial membrane
**C** - **C**ontains heme iron (Fe2+ ↔ Fe3+)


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
