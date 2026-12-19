---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 945
---

# Osteocytes

Osteocytes are the most abundant cells found within mature bone tissue. They originate from [[osteoblasts]] that have become completely encased within the bone matrix during the process of [[bone formation]] and mineralization. 

> [!warning] Diagram Alert
> osteocyte within a lacuna showing dendritic processes extending through canaliculi to connect with neighboring bone cells

#### Structural Characteristics
*   **Location:** Reside in small, fluid-filled cavities within the bone matrix known as **lacunae**.
*   **Cellular Extensions:** They possess long, filmy cytoplasmic processes that extend through narrow channels in the bone matrix called **canaliculi**.
*   **Cell-to-Cell Network:** The extensions of one osteocyte connect with those of neighboring osteocytes and surface osteoblasts via **[[gap junctions]]**. 
*   **Osteocytic membrane system:** This extensive, interconnected cellular network spreads throughout the bone structure. It functions as a functional membrane that separates the active bone volume from the [[extracellular fluid]] (ECF).
*   **Haversian system:** The concentric layers of bone, along with this interconnected network of osteocytes and the central canal, collectively form the structural unit of compact bone known as an osteon or Haversian system.

#### Physiological Functions

**1. Mechanosensation and Bone Remodeling**
*   **Detecting Mechanical Stress:** Osteocytes function as the primary mechanosensors of bone. They can sense mechanical stress or load placed on the bone.
*   **Signaling Bone Formation:** When stress is detected, they transmit chemical signals to surface osteoblasts to initiate additional local bone formation to reinforce the bone structure.
*   **Detecting Microdamage:** They can detect structural microdamage within the bone matrix and subsequently initiate localized bone remodeling to repair the damaged area.

**2. Calcium and Phosphate Mobilization (Osteocytic Osteolysis)**
*   **Rapid Phase of Calcium Mobilization:** Along with osteoblasts, osteocytes are involved in the rapid release of [[calcium]] and [[phosphate]] from bone into the extracellular fluid.
*   **Response to PTH:** When [[Parathyroid hormone]] (PTH) levels rise, it acts on this cell network to stimulate the removal of bone salts (hydroxyapatite) from the immediate vicinity of the osteocytes within the bone matrix. This process is known as **osteolysis**. 
*   *Note:* Unlike the slow, destructive bone resorption carried out by [[osteoclasts]], this rapid mobilization by osteocytes does not destroy the organic collagen matrix.

#### Comparison of Major Bone Cells

| Feature | Osteoblasts | Osteocytes | Osteoclasts |
| :--- | :--- | :--- | :--- |
| **Origin** | Osteoprogenitor cells (mesenchymal) | Trapped osteoblasts | Fusion of macrophage precursors |
| **Primary Function** | Bone deposition (matrix synthesis) | Mechanosensation, rapid calcium mobilization | [[Bone resorption]] (matrix destruction) |
| **Location** | Bone surfaces | Deep within bone matrix in lacunae | Bone surfaces (Howship's lacunae) |
| **Abundance** | Moderate | Most abundant (make up >90% of bone cells) | Rare |

#### Mnemonic for Osteocyte Functions
**"S-E-N-S-E"**
*   **S**tress sensors (detect mechanical stress)
*   **E**ntrapped osteoblasts (their origin)
*   **N**etwork formers (communicate via canaliculi)
*   **S**ignals bone remodeling (instruct osteoblasts/osteoclasts)
*   **E**xtracellular fluid barrier (forms the osteocytic membrane system)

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
