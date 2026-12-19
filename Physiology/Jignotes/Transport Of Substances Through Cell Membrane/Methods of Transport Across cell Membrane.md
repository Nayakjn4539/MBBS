---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 50
---
# Methods of Transport Across cell Membrane

### Classification of Transport Mechanisms
The movement of substances across the [[Cell Membrane]] is broadly classified into three major categories based on the energy requirements and the mechanism of movement:
1. **Passive Transport** (Does not require energy)
2. **[[Active Transport]]** (Requires ATP directly or indirectly)
3. **Vesicular Transport** (Requires energy for bulk movement)

> [!warning] Diagram Alert
> Flowchart classifying the methods of transport across the cell membrane into passive, active, and vesicular transport with their respective sub-types

---

### 1. Passive Transport
Movement of substances occurs *down* an electrochemical gradient or concentration gradient. It does not require the direct expenditure of metabolic energy ([[Adenosine Triphosphate|ATP]]). 

#### A. [[Simple Diffusion]]
Kinetic movement of molecules or ions through a membrane opening or intermolecular spaces without any interaction with carrier proteins. 
*   **Lipid-Soluble Substances:** Pass directly through the lipid bilayer. Examples include oxygen, carbon dioxide, nitrogen, and [[steroid hormones]].
*   **Water-Soluble Substances:** Pass through specific ion channels or protein pores. Examples include water (via [[aquaporins]]) and various ions (via specific [[voltage-gated channels]] or ligand-gated channels).
*   **Rate of Simple Diffusion:** Directly proportional to the concentration gradient, electrical gradient, and pressure difference. It does not have a $V_{max}$ (maximum rate).

#### B. [[Facilitated Diffusion]] (Carrier-Mediated Diffusion)
Requires the interaction of a specific carrier protein to move molecules across the membrane. The carrier protein undergoes a conformational change to transfer the molecule.
*   **Characteristics:** 
    *   **Saturation ($V_{max}$):** The rate of diffusion approaches a maximum ($V_{max}$) as the concentration of the substance increases, because the number of carrier proteins is limited.
    *   **Stereospecificity:** Carriers are highly specific (e.g., transports D-glucose but not L-glucose).
    *   **Competition:** Structurally similar molecules can compete for the same carrier.
*   **Examples:** Transport of [[glucose]] (via GLUT transporters) and [[amino acids]] into most cells.

#### C. [[Osmosis]]
The net movement of water across a selectively permeable membrane caused by a concentration difference of water.
*   Water moves from a region of low solute concentration (high water concentration) to a region of high solute concentration (low water concentration).
*   Facilitated by specialized water channels called aquaporins.

---

### 2. Active Transport
Movement of ions or other substances across the membrane *against* a concentration, electrical, or pressure gradient. This process requires a carrier protein and continuous expenditure of cellular energy.

#### A. [[Primary Active Transport]]
Energy is derived directly from the breakdown of ATP or some other high-energy phosphate compound. 
*   **[[Sodium-Potassium Pump]] (Na+-K+ ATPase):** Present in all cells. Extrudes 3 $Na^+$ ions out of the cell and brings 2 $K^+$ ions into the cell for every 1 ATP hydrolyzed. It is electrogenic and maintains the [[Resting Membrane Potential]] and cell volume.
*   **Calcium Pump (Ca2+ ATPase):** Maintains low intracellular $Ca^{2+}$ concentration. Located in the cell membrane and the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SERCA pump).
*   **Hydrogen-Potassium Pump (H+-K+ ATPase):** Found in the [[parietal cells]] of the stomach (secretes gastric acid) and the [[intercalated cells]] of the renal distal tubules. 

#### B. [[Secondary Active Transport]]
Energy is derived secondarily from energy that has been stored in the form of ionic concentration differences between the two sides of a membrane (created originally by primary active transport, usually the $Na^+$ gradient).
*   **Co-transport (Symport):** The transported substance moves in the *same direction* as the driving ion ($Na^+$).
    *   *Examples:* Sodium-glucose co-transport (via [[SGLT]]) in intestinal and renal epithelium, Na+-K+-2Cl- symporter (NKCC) in the thick ascending limb of the Loop of Henle.
*   **Counter-transport (Antiport):** The transported substance moves in the *opposite direction* to the driving ion ($Na^+$).
    *   *Examples:* Na+-Ca2+ counter-transport (NCX) in cardiac muscle, Na+-H+ exchanger (NHE) in proximal renal tubules.

---

### 3. Vesicular Transport (Bulk Transport)
Used for transporting large macromolecules (e.g., large proteins, debris, or bacteria) that cannot pass through carrier proteins or channels. Requires ATP and involves membrane-bound vesicles.

#### A. [[Endocytosis]]
The process of bringing extracellular materials into the cell by invagination of the [[plasma membrane]].
*   **[[Phagocytosis]] (Cell eating):** Ingestion of large particles, such as bacteria or dead cells, primarily by [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Pinocytosis (Cell drinking):** Ingestion of extracellular fluid and minute particles into small vesicles. Occurs continuously in most cells.
*   **[[Receptor-Mediated Endocytosis]]:** Highly specific uptake of molecules (e.g., [[cholesterol]] via LDL, iron via [[Iron|transferrin]]) mediated by receptors concentrated in clathrin-coated pits.

#### B. [[Exocytosis]]
The process of extruding intracellular contents into the extracellular space.
*   Requires an increase in intracellular $Ca^{2+}$ and the interaction of SNARE proteins (e.g., synaptobrevin, syntaxin) to fuse the vesicle with the plasma membrane.
*   *Examples:* Release of neurotransmitters at the [[synaptic cleft]], secretion of peptide hormones (like [[insulin]]).

#### C. Transcytosis
Vesicular transport that moves substances into, across, and then out of a cell. 
*   *Examples:* Transport of maternal [[immunoglobulins]] across intestinal epithelial cells in neonates.

---

### Key Comparisons in Membrane Transport

| Feature | Simple Diffusion | Facilitated Diffusion | Active Transport |
| :--- | :--- | :--- | :--- |
| **Energy Requirement** | None (Passive) | None (Passive) | Yes (ATP) |
| **Direction of Movement** | Down gradient | Down gradient | Against gradient |
| **Carrier Protein Required** | No | Yes | Yes |
| **Saturation ($V_{max}$)** | No | Yes | Yes |
| **Inhibition by Metabolic Poisons** | No | No | Yes |

| Feature | Co-transport (Symport) | Counter-transport (Antiport) |
| :--- | :--- | :--- |
| **Direction of solutes** | Both move in the SAME direction | Solutes move in OPPOSITE directions |
| **Energy Source** | Usually $Na^+$ gradient moving inward | Usually $Na^+$ gradient moving inward |
| **Classic Example** | Sodium-Glucose transporter (SGLT) | Sodium-Calcium exchanger (NCX) |

---

> **Mnemonic for Active Transport Mechanisms:**
> **"Primary C.A.P.S."**
> **C** = Calcium pump (Ca2+ ATPase)
> **A** = Acid (Hydrogen-Potassium pump / H+-K+ ATPase)
> **P** = [[Potassium]]/Sodium pump (Na+-K+ ATPase)
> **S** = **S**econdary relies on the gradient built by Primary!


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
