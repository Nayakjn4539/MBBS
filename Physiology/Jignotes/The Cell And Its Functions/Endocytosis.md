---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 24
---

# Endocytosis

### Endocytosis Overview

Endocytosis is an active cellular process in which the [[plasma membrane]] invaginates and pinches off to internalize substances from the extracellular environment. This vesicular transport mechanism is essential for cellular nutrient uptake, regulation of surface receptors, and immune defense. 

Depending on the size and nature of the ingested material, endocytosis is broadly categorized into two major forms: **[[Phagocytosis]]** (cell eating) and **Pinocytosis** (cell drinking). A highly specialized sub-type of this process is **[[Receptor-mediated endocytosis]]**.

---

### Phagocytosis (Cell Eating)

Phagocytosis is the process by which a cell engulfs large particles, such as bacteria, dead cells, or tissue debris, to destroy or remove them. This function is primarily carried out by specialized immune cells known as professional phagocytes, including [[Leukocyte Classification#Neutrophils|neutrophils]], [[monocytes]], and tissue [[macrophages]]. 

#### Mechanism of Phagocytosis
1. **Recognition and Attachment:** The phagocytic cell recognizes the target particle. This process is often enhanced if the particle is coated with [[antibodies]] (a process called opsonization).
2. **Engulfment:** The cell membrane extends outward, forming pseudopodia that surround the foreign particle.
3. **Phagosome Formation:** The pseudopodia fuse, enclosing the particle within a large intracellular vesicle known as a phagosome.
4. **Phagolysosome Formation:** The phagosome moves deeper into the cytoplasm and fuses with one or more [[lysosomes]] to form a phagolysosome.
5. **Digestion and Exocytosis:** Acid hydrolases and other digestive enzymes from the lysosome degrade the engulfed microbe or debris. The residual waste is then expelled from the cell via [[exocytosis]].

> [!warning] Diagram Alert
> flowchart showing the steps of phagocytosis from engulfment to the formation of a phagolysosome and digestion

---

### Pinocytosis (Cell Drinking)

Pinocytosis is the non-specific ingestion of [[extracellular fluid]] and its dissolved minute solutes. Unlike phagocytosis, which is restricted to specialized cells, pinocytosis occurs continuously in almost all eukaryotic cells.

#### Mechanism of Pinocytosis
1. **Invagination:** A small portion of the plasma membrane folds inward, trapping a small volume of extracellular fluid.
2. **Vesicle Formation:** The invaginated membrane pinches off, creating a minute pinocytic vesicle inside the cell cytoplasm.
3. **Absorption:** The contents of the vesicle are gradually absorbed into the [[cytosol]], allowing the cell to sample its environment and absorb small molecules continuously.

---

### Receptor-Mediated Endocytosis

This is a highly selective form of endocytosis where specific macromolecules (ligands) bind to localized receptor proteins on the plasma membrane. 

#### Mechanism of Receptor-Mediated Endocytosis
1. **Ligand Binding:** The target molecule (e.g., [[cholesterol]] carried in [[low-density lipoproteins]] or [[Low Density Lipoprotein|LDL]]) binds specifically to LDL receptors on the cell surface.
2. **Coated Pit Formation:** The receptor-ligand complexes migrate and cluster into specialized membrane depressions known as coated pits.
3. **Vesicle Internalization:** The coated pits undergo endocytosis as clathrin-coated vesicles. 
4. **Uncoating and Fusion:** Once inside the cell, the vesicle loses its clathrin coat and fuses with early endosomes.
5. **Processing:** The receptors are frequently recycled back to the plasma membrane, while the contents (e.g., LDL) are delivered to lysosomes for degradation and utilization.

---

### Comparison Table: Phagocytosis vs. Pinocytosis

| Feature | Phagocytosis | Pinocytosis |
| :--- | :--- | :--- |
| **Common Name** | Cell eating | Cell drinking |
| **Material Ingested** | Large solid particles (bacteria, dead cells) | Extracellular fluid and dissolved solutes |
| **Vesicle Formed** | Phagosome (large) | Pinocytic vesicle (small) |
| **Membrane Action** | Extends outward (pseudopodia) | Invaginates inward |
| **Cell Types** | Specialized cells (macrophages, neutrophils) | Almost all eukaryotic cells |
| **Specificity** | Can be specific (triggered by receptors/antibodies) | Non-specific |

---

### Mnemonic for Remembering Endocytosis Types

**PAC-MAN drinks PIE**
*   **PAC**: **P**hagocytosis = **A**moeboid pseudopodia = **C**ell eating
*   **PIE**: **P**inocytosis = **I**nvagination = **E**xtracellular fluid (Cell drinking)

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
