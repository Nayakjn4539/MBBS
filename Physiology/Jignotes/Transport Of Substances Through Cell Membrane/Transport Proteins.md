---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 49
---


# Transport Proteins Across the Cell Membrane

Transport proteins are specialized integral membrane proteins that span the lipid bilayer and provide highly selective pathways for the movement of specific ions and molecules into and out of the cell. They are essential because the hydrophobic core of the [[cell membrane]] acts as an impermeable barrier to most biologically important hydrophilic substances. 

It is estimated that approximately 10% of human genes code for transport proteins, highlighting their physiological significance and their role as major drug targets.

## Classification of Transport Proteins

Membrane transport proteins are broadly classified into three major functional categories: Ion channels, Solute carriers (Carrier proteins), and ATP-dependent transporters.

### 1. Ion Channels
Ion channels form continuous aqueous pores through the membrane, allowing specific ions to pass rapidly when the channel is open. 
*   **Characteristics:** They are characterized by their **selectivity** (the specific ion allowed to pass, e.g., Na+, K+, Cl-), **conductance** (the rate of ion flow, expressed in picosiemens), and **gating** (the mechanism of opening and closing).
*   **Gating Mechanisms:**
    *   **[[Voltage-gated channels]]:** Open or close in response to changes in the [[membrane potential]]. *Example:* Voltage-gated Na+ channels and K+ channels are responsible for generating the [[action potential]] in excitable cells.
    *   **Ligand-gated channels (Chemical gating):** Open or close when a specific chemical ligand binds to the receptor portion of the channel. *Example:* The nicotinic acetylcholine receptor at the neuromuscular junction opens upon binding [[acetylcholine]], allowing Na+ influx.
    *   **Mechanically-gated channels:** Open in response to physical stretch or deformation of the cell membrane.

> [!warning] Diagram Alert
> structural differences between voltage-gated, ligand-gated, and mechanically-gated ion channels in open and closed states

### 2. Carrier Proteins (Solute Carriers)
Solute carriers (SLCs) bind specific molecules or ions and undergo conformational changes to translocate them across the membrane. Unlike channels, carrier-mediated transport reaches a maximum rate (Vmax) when all carrier proteins are saturated.

> **Mnemonic:** To remember the three types of carrier proteins, think of the **USA**!
> **U**niport, **S**ymport, **A**ntiport

*   **Uniporters (Facilitated Diffusion):** Transport a single type of molecule down its concentration gradient without directly utilizing cellular energy.
    *   *Example:* [[Glucose transporters]] (e.g., GLUT-1, GLUT-4) facilitate the passive entry of glucose into cells.
*   **Symporters (Cotransporters):** Couple the movement of two or more substances across the membrane in the **same direction**. This is a form of [[secondary active transport]] where the downhill movement of one ion (usually Na+) drives the uphill movement of another substance.
    *   *Example:* The Na+-glucose symporter ([[SGLT]]) in the intestinal and renal epithelia, or the Na+-K+-2Cl- symporter (NKCC2) in the kidney.
*   **Antiporters (Exchange Transporters):** Transport two or more substances in **opposite directions** across the membrane. This is also a form of secondary active transport.
    *   *Example:* The Na+-H+ antiporter helps regulate intracellular pH, and the Na+-Ca2+ exchanger removes Ca2+ from cardiac muscle cells.

> [!warning] Diagram Alert
> mechanisms of uniport, symport, and antiport carrier proteins showing concentration gradients and binding sites

### 3. ATP-Dependent Transporters (Pumps)
These proteins utilize the energy derived directly from the hydrolysis of [[adenosine triphosphate]] (ATP) to drive molecules against their concentration or electrical gradients. This process is known as [[primary active transport]].

*   **P-type ATPases:** These pumps are phosphorylated during their transport cycle.
    *   *Example:* The [[Na+-K+ ATPase]] (Sodium-Potassium Pump) is ubiquitously expressed in all cells. It extrudes 3 Na+ ions and brings 2 K+ ions into the cell per ATP hydrolyzed, establishing critical electrochemical gradients and maintaining cell volume.
    *   *Example:* The Ca2+-ATPase (e.g., SERCA) pumps Ca2+ into the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] or out of the cell to maintain low cytosolic calcium levels.
*   **V-type ATPases (Vacuolar H+-ATPases):** Found in the membranes of intracellular organelles (e.g., [[lysosomes]], endosomes) where they pump protons (H+) to maintain an acidic interior environment.
*   **ABC Transporters (ATP-Binding Cassette Transporters):** A large family of transporters characterized by specific amino acid domains that bind ATP. They transport diverse molecules, including chloride, cholesterol, bile acids, and various drugs.
    *   *Clinical Example:* The cystic fibrosis transmembrane conductance regulator (CFTR) is an ABC transporter that functions as a chloride channel. Mutations in the CFTR gene lead to [[cystic fibrosis]].

## Summary Comparison of Membrane Transport Proteins

| Feature | Ion Channels | Carrier Proteins (SLCs) | ATP-Dependent Pumps |
| :--- | :--- | :--- | :--- |
| **Mechanism of Action** | Continuous aqueous pore | Conformational change | Conformational change driven by ATP hydrolysis |
| **Energy Requirement** | Passive (down gradient) | Passive or Secondary active transport | Primary active transport (requires ATP) |
| **Transport Rate** | Extremely fast (millions of ions/sec) | Slower (limited by Vmax) | Slow (limited by enzyme kinetics and ATP) |
| **Saturation** | Does not readily saturate | Saturable at Vmax | Saturable |
| **Examples** | Voltage-gated Na+ channel, Nicotinic receptor | GLUT-4, Na+-glucose symporter, Na+-H+ antiporter | Na+-K+ ATPase, V-type H+ pump, CFTR |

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
