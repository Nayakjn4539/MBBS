---
status: pending
tags: []
subject: Biochemistry
topic: Special Membrane Structures
up: 37
---


# Special Membrane Structures: Intercellular Junctions

Intercellular junctions are specialized morphological regions of the [[plasma membrane]] where neighboring cells come into close approximation. They are fundamental for tissue organization, structural integrity, and metabolic or electrical communication between cells. 

> [!warning] Diagram Alert
> structural overview and locations of different intercellular junctions between two adjacent cells

### Classification of Intercellular Junctions

Intercellular connections can be broadly classified into two major groups based on their primary roles in tissues:

*   **Group I:** Junctions that fasten cells to one another and to their surrounding tissues (providing structural integrity and barrier functions).
*   **Group II:** Junctions that permit the transfer of ions and small molecules from one cell to another (providing communication).

---

### Group I: Junctions that Tie Cells Together

#### 1. Tight Junctions (Zonula Occludens)
Tight junctions form a continuous seal around the apical portion of epithelial cells, virtually fusing the membranes of adjacent cells. 
*   **Structure:** Under an electron microscope, in areas of close approximation, only 3 layers of the plasma membrane are seen instead of the usual 4. They are composed of specialized transmembrane proteins, including occludin, claudins, and junctional adhesion molecules (JAMs).
*   **Functions:**
    *   **Barrier Function:** They seal off subepithelial spaces from the lumen, preventing the free diffusion of macromolecules between cells.
    *   **Selective Permeability:** They permit [[calcium]] and other small molecules to pass through narrow hydrophilic pores, enabling a basic form of intercellular communication.
*   **Clinical Significance:** The absence or disruption of tight junctions is heavily implicated in the loss of contact inhibition seen in [[Molecualr Basis of Cancer|cancer cells]], promoting metastasis and tumor progression.

#### 2. Anchoring Junctions
These structures provide strong mechanical attachments between adjacent cells or between a cell and the [[Pathogenesis of Atherosclerosis|extracellular matrix]].
*   **Desmosomes and Zonula Adherens:** Function to strongly hold or fasten adjacent cells together. They rely on adhesion proteins such as cadherins (in adherens junctions), which are linked to the internal actin microfilaments via anchoring proteins like catenins. 
*   **Hemidesmosomes and Focal Adhesions:** These junctions serve to firmly attach cells to their underlying basal lamina (basement membrane).

---

### Group II: Junctions for Intercellular Transfer

#### Gap Junctions (Communicating Junctions)
[[Gap junctions]] are specialized regions of the membrane that form direct cytoplasmic tunnels between adjoining cells, placing them in metabolic and electrical contact. They are vital for ensuring that cells within an organ (especially those not in direct contact with a blood supply) receive adequate nutrients and synchronized signals.

*   **Structure:** 
    *   At the gap junction, the intercellular space narrows from 25 nm to just 3 nm.
    *   The channel is formed by a structure called a connexon. 
    *   Each connexon is a hexameric structure made up of six identical protein subunits known as connexins.
    *   A connexon from one cell docks end-to-end with a corresponding connexon from the neighboring cell to create a complete, membrane-spanning continuous channel.
*   **Functions:**
    *   Provides a narrow hydrophilic core (diameter of 1.2 to 2 nm) that acts as a cytoplasmic tunnel.
    *   Mediates electrical coupling and the rapid diffusion of ions and small molecules (usually < 1000 Da in size).
    *   **Exclusion:** While small metabolites easily pass, macromolecules (like large proteins and nucleic acids) are excluded.
*   **Regulation of Gap Junctions:** 
    *   The channels are normally in an **open state**.
    *   **Closure triggers:** They rapidly close in response to an increase in cytoplasmic calcium levels, a drop in transmembrane potential, or cellular acidification. This is a protective mechanism to isolate damaged or dying cells from healthy tissue.

> [!warning] Diagram Alert
> structure of a gap junction showing connexons and connexin subunits bridging two plasma membranes

---

### Summary Table of Intercellular Junctions

| Junction Type | Primary Proteins Involved | Main Function | Location/Notes |
| :--- | :--- | :--- | :--- |
| **Tight Junctions** | Occludin, claudins, JAMs | Create a semipermeable seal; prevent macromolecule diffusion. | Apical region of epithelial cells; loss linked to [[Molecualr Basis of Cancer\|cancer]]. |
| **Zonula Adherens** | Cadherins, catenins | Fasten adjacent cells; link to actin microfilaments. | Lateral cell membranes. |
| **Desmosomes** | Desmosomal cadherins | Strong mechanical attachment between cells. | Tissues experiencing intense mechanical stress (e.g., skin, heart). |
| **Hemidesmosomes** | Integrins | Anchor cells to the basal lamina. | Basal surface of epithelial cells. |
| **Gap Junctions** | Connexins | Mediate metabolic and electrical contact; transfer small molecules/ions. | Heart muscle, smooth muscle, neurons, avascular tissues. |

---

### Mnemonic to Remember Junction Functions

**"Tight Gaps Anchor Down"**
*   **Tight** = **T**ight junctions (Seal and prevent leaks)
*   **Gaps** = **G**ap junctions (Gateways for communication and ions)
*   **Anchor Down** = **A**dherens/Desmosomes (Anchor cells to each other) & Hemidesmosomes (Anchor cells Down to the basement membrane)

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
