---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 58
---

# Secondary Active Transport

Secondary active transport is a mechanism of cellular transport in which a carrier protein does not directly hydrolyze [[Adenosine Triphosphate|ATP]] to move substances against their concentration gradient. Instead, the transport is driven by the energy stored in an electrochemical gradient of another solute (usually sodium ions or Na+). This gradient is primarily created and maintained by a [[primary active transport]] mechanism, predominantly the [[Na+-K+ ATPase]] pump. 

When the primary pump transports Na+ out of the cell, it creates a steep concentration gradient (high outside, low inside). The stored potential energy from this gradient is utilized to "drag" other molecules across the [[cell membrane]] against their own concentration gradients. 

> [!warning] Diagram Alert
> mechanism of secondary active transport showing the dependence on the sodium-potassium pump to maintain the sodium concentration gradient

There are two major types of secondary active transport based on the direction of movement of the coupled molecules:
1. **Co-transport** (also known as Symport)
2. **Counter-transport** (also known as Antiport)

---

### 1. Co-transport (Symport)

In co-transport, the driver ion (usually Na+) and the driven molecule or ion cross the cell membrane in the **same direction**. 

#### Mechanism of Action
Due to the large concentration gradient across the membrane, Na+ naturally diffuses inward. The carrier protein involved in this process, known as a symporter, contains binding sites on its exterior surface for both the driver ion and the transported molecule. 
* A conformational change in the carrier protein will **only** occur when both substances are attached to their respective binding sites.
* Once both are bound, the energy from the Na+ gradient causes the protein to flip, transporting both molecules to the interior of the cell simultaneously.

#### Major Examples of Co-transport
*   **[[Oral Rehydration\|Sodium-Glucose Co-transport]]**: Utilizes [[SGLT]] (Sodium-Glucose Linked Transporters) such as SGLT-1 and SGLT-2. This is critical for absorbing [[glucose]] from the intestinal tract and reabsorbing it from the glomerular filtrate in the proximal tubule of the kidneys.
*   **Sodium-Amino Acid Co-transport**: Similar to glucose, [[amino acids]] are absorbed in the intestinal epithelium and the renal tubules using specific symport proteins.
*   **Na+-K+-2Cl- symporter (NKCC2)**: Found in the thick ascending limb of loop of Henle, it moves one Na+, one K+, and two Cl- ions into the [[Simple diffusion|epithelial cells]] in the same direction.

> [!warning] Diagram Alert
> mechanism of sodium-glucose co-transport showing simultaneous binding of sodium and glucose to the carrier protein before conformational change occurs

---

### 2. Counter-transport (Antiport or Exchange Transport)

In counter-transport, the driver ion (usually Na+) and the driven molecule move in **opposite directions** across the cell membrane.

#### Mechanism of Action
The carrier protein involved in this process is called an antiporter or exchanger. 
* The driver ion (Na+) binds to the exterior side of the carrier protein.
* The substance to be extruded from the cell binds to the interior side of the carrier protein.
* Once both are bound, the conformational change takes place. The energy liberated by the inward movement of Na+ drives the outward movement of the other substance against its concentration gradient.

#### Major Examples of Counter-transport
*   **Sodium-Calcium Counter-transport**: The 3Na+-Ca++ antiporter moves three sodium ions inward for every one calcium ion extruded. This is heavily utilized in cardiac muscle cells and smooth muscle cells to maintain a critically low intracellular Ca++ level during the relaxed state.
*   **Sodium-Hydrogen Counter-transport**: Utilizes the Na+-H+ exchanger (NHE). Found heavily in the proximal tubules of the kidneys, this mechanism moves Na+ inward and secretes [[Chemical acid-base buffer systems|hydrogen ions]] (H+) into the tubular lumen, playing a vital role in acid-base balance and the reabsorption of bicarbonate ions.
*   **Chloride-Bicarbonate Exchanger**: Transports chloride ions into the cell in exchange for bicarbonate ions moving out, a process vital for the Hamburger shift (chloride shift) in red blood cells.

> [!warning] Diagram Alert
> diagram illustrating counter-transport mechanism where sodium moves inward while calcium or hydrogen moves outward

---

### Comparison Summary: Co-transport vs. Counter-transport

| Feature | Co-transport (Symport) | Counter-transport (Antiport) |
| :--- | :--- | :--- |
| **Direction of Movement** | Both substances move in the **same direction** (usually inward). | Substances move in **opposite directions** (one inward, one outward). |
| **Driver Ion** | Usually Na+ moving down its electrochemical gradient. | Usually Na+ moving down its electrochemical gradient. |
| **Binding Sites** | Both driver and passenger bind to the *same side* of the carrier protein. | Driver binds to one side (exterior), passenger binds to the *opposite side* (interior). |
| **Key Examples** | Sodium-glucose co-transport, Sodium-amino acid co-transport | Sodium-calcium exchange, Sodium-hydrogen exchange |
| **Clinical Relevance** | Target of gliflozin drugs (SGLT-2 inhibitors) in [[Diabetes mellitus]]. | Essential for cardiac relaxation and renal acidification of urine. |

---

### ðŸ§  Mnemonic to Remember Secondary Active Transport Examples

To quickly recall the major molecules transported by the Sodium gradient, remember **SAG** and **CASH**:

*   **Symport** uses **SAG**:
    *   **S**odium
    *   **A**mino acids
    *   **G**lucose

*   **Antiport** needs **CASH**:
    *   **CA**lcium (Ca++)
    *   **S**odium
    *   **H**ydrogen (H+)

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
