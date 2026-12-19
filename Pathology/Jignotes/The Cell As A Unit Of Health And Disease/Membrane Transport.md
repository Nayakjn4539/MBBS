---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 8
---

# Membrane Transport

*(Note: While the provided sources briefly mention the plasma membrane as a barrier and the presence of ion channels, the detailed classification and mechanisms of membrane transport discussed below are supplemented with standard medical knowledge outside the provided sources, which you may want to independently verify.)*

## Overview of the [[Plasma Membrane]] Barrier
The plasma membrane (and all other organellar membranes) is a dynamic, fluid bilayer of amphipathic [[phospholipids]]. 
*   **Structure:** It consists of hydrophilic head groups that face the aqueous environment and hydrophobic lipid tails that interact with each other in the core.
*   **Function:** This structure forms a highly selective barrier to the passive diffusion of large or charged molecules.
*   **Composition:** The bilayer has a heterogeneous composition of different phospholipids that are asymmetric, meaning specific lipids preferentially associate with the extracellular or cytosolic faces to interact with specific membrane proteins. 

Because of this strict barrier, cells require specialized membrane transport mechanisms to acquire nutrients, excrete waste, and maintain intracellular Functional Organization Of The Human Body And Control Of Internal Environment.

> [!warning] Diagram Alert
> flowchart showing the classification of membrane transport into passive, active, and vesicular transport

## Classification of Membrane Transport

### 1. Passive Transport
This type of transport does not require metabolic energy. Substances move *down* their concentration or electrochemical gradient (from an area of higher concentration to an area of lower concentration).

*   **[[Simple Diffusion]]:** The unassisted movement of small, non-polar, and uncharged molecules (e.g., $O_2$, $CO_2$, steroid hormones) directly through the lipid bilayer.
*   **[[Facilitated Diffusion]]:** The movement of larger, polar, or charged molecules (e.g., [[glucose]], [[amino acids]], ions) across the membrane via specific transmembrane [[transport proteins]].
    *   *Channel proteins:* Form hydrophilic pores allowing specific ions to pass.
    *   *Carrier proteins:* Bind to specific molecules, undergo a conformational change, and release the molecule on the other side.
*   **[[Osmosis]]:** The specific passive movement of water molecules across a selectively permeable membrane, often facilitated by specialized protein channels called [[aquaporins]].

### 2. [[Active Transport]]
This process requires energy (usually from [[Adenosine Triphosphate|ATP]]) to move substances *against* their concentration or electrochemical gradient (from an area of lower concentration to an area of higher concentration).

*   **[[Primary Active Transport]]:** Utilizes energy directly derived from the hydrolysis of ATP. 
    *   *Example:* The [[Sodium-Potassium Pump]] ($Na^+/K^+$ ATPase) maintains the electrochemical gradients by pumping 3 $Na^+$ ions out of the cell and 2 $K^+$ ions into the cell.
    *   *Mnemonic:* **NOKIA** – **N**a+ **O**ut, **K**+ **I**n, **A**TP used.
*   **[[Secondary Active Transport]]:** Uses the energy stored in an electrochemical gradient created by primary active transport to move other substances. 
    *   **Symporters (Cotransporters):** Move two or more substances in the *same* direction (e.g., Sodium-glucose cotransporter).
    *   **Antiporters (Exchangers):** Move substances in *opposite* directions (e.g., Sodium-calcium exchanger).

### 3. Vesicular Transport (Bulk Transport)
Used for the transport of macromolecules, large particles, or fluid volumes that cannot pass through carrier proteins. It requires energy and involves the dynamic folding and fusion of the [[cell membrane]].

*   **[[Endocytosis]]:** The process of bringing materials *into* the cell.
    *   **[[Phagocytosis]] ("Cell eating"):** Ingestion of large solid particles, such as dead cells or bacteria, primarily performed by specialized cells like [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]].
    *   **Pinocytosis ("Cell drinking"):** Non-specific engulfment of extracellular fluid and dissolved solutes.
    *   **[[Receptor-Mediated Endocytosis]]:** Highly specific uptake triggered when ligands bind to specific cell surface receptors (e.g., uptake of [[Low-Density Lipoproteins|low-density lipoprotein]] or iron).
*   **[[Exocytosis]]:** The process of expelling materials *out* of the cell. Intracellular vesicles fuse with the plasma membrane to release contents like neurotransmitters, hormones, or digestive enzymes.
*   **Transcytosis:** A combination of endocytosis and exocytosis used to transport substances entirely across a cell layer (commonly seen in [[Mechanisms maintining Fluidity of Blood|endothelial cells]] lining blood vessels).

## Regulation of Transport via Membrane Receptors
Membrane transport is tightly regulated by structural proteins and receptors on the cell surface.
*   **Ion channels:** Activated receptors for ion exchange regulate the inward or outward movement of ions such as sodium, potassium, and calcium, dictating cellular excitability.
*   **G-protein receptors:** Trans-membranous receptors that bind specific ligands and activate intracellular phosphorylating enzymes. This often involves generating a "second messenger" (like cyclic-AMP), which can subsequently modulate the activity of various transport channels and intracellular metabolic functions.

## Summary Comparison of Transport Types

| Feature | Passive Transport | Active Transport | Vesicular Transport |
| :--- | :--- | :--- | :--- |
| **Energy Requirement** | None | Requires ATP | Requires ATP |
| **Movement Direction** | Down the gradient | Against the gradient | Independent of gradient |
| **Mechanism** | Simple diffusion, ion channels, carriers | Protein pumps | Vesicle formation and fusion |
| **Typical Cargo** | $O_2$, $CO_2$, water, glucose | Ions ($Na^+$, $K^+$, $Ca^{2+}$) | Bacteria, large proteins, bulk fluids |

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
