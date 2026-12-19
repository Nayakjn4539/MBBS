---
status: pending
tags: []
  [
    Cell_Membrane,
    Plasmalemma,
    Fluid_Mosaic_Model,
    Phospholipids,
    Integral_Proteins,
    Glycocalyx,
    Cellular_Physiology,
  ]
subject: Physiology
topic: The Cell And Its Functions
up: 15
---

# Cell membrane

### **Overview of the Cell Membrane**

The `cell membrane (also known as the `plasmalemma or [[plasma membrane]]) is a thin, pliable, and elastic protective sheath that envelops the cell. It separates the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF) from the [[extracellular fluid]] (ECF) and acts as a selectively permeable boundary regulating the exchange of substances between them. It is extremely thin, measuring only 7.5 to 10 nm in thickness.

> [!warning] Diagram Alert
> diagram illustrating the fluid mosaic model of the cell membrane showing lipid bilayer, integral proteins, peripheral proteins, and glycocalyx

### **Structural Model**

The structural organization of the cell membrane is best explained by the `Fluid mosaic model proposed by Singer and Nicolson. In this model, the membrane is depicted as a fluid lipid bilayer in which various protein molecules are embedded, floating like "icebergs in a sea of lipids".

### **Composition of the Cell Membrane**

The membrane is composed of three major macromolecules:

1.  **Proteins** (55%)
2.  **Lipids** (40%)
3.  **Carbohydrates** (5%)

> **Mnemonic:** To remember the abundance of components from most to least, use **"Please Leave Carbs"**:
> **P**roteins (55%)
> **L**ipids (40%)
> **C**arbs (5%)

#### **1. Membrane Lipids (40%)**

The lipid component is primarily responsible for the structural integrity and fluidity of the cell membrane. The `lipid bilayer is amphipathic, meaning it has hydrophilic (water-loving) heads facing the ECF and ICF, and hydrophobic (water-fearing) tails facing inward, away from water.

- **[[Phospholipids]]:** The most abundant membrane lipids.
  - _Phosphatidylcholine_ (Lecithin): Major lipid, also found abundantly in lung surfactant.
  - _Sphingomyelin:_ A minor lipid in most cells but forms a major part of the `myelin sheath in nerve fibers.
  - _Phosphatidylinositol:_ Present on the inner surface of the membrane and acts as an important component of the second messenger system (IP3/DAG pathway).
- **[[Cholesterol]]:** A critical lipid hidden between phospholipid molecules that regulates the fluidity and stability of the membrane.
- **[[Glycolipids]]:** Lipids attached to carbohydrate chains, expressed almost exclusively on the outer surface. On red blood cells, they are responsible for determining `blood groups.

#### **2. Membrane Proteins (55%)**

Proteins are arranged in a mosaic pattern and mediate most of the specific functions of the membrane.

- **`Integral proteins (Transmembrane proteins):** These span the entire thickness of the lipid bilayer.
  - _Functions:_ They act as `ion channels (e.g., CFTR chloride channels), `carrier proteins for facilitated diffusion or active transport, `membrane pumps (e.g., Na+-K+ ATPase), and `receptors for water-soluble hormones and neurotransmitters.
- **`Peripheral proteins:** These do not penetrate the lipid bilayer. They are loosely attached to either the inner or outer surface, often bound to integral proteins.
  - _Functions:_ They function almost entirely as [[Enzyme|enzymes]] or as controllers of intracellular transport and the cell cytoskeleton.
- **Lipid-anchored proteins:** Proteins covalently bound to lipid molecules (e.g., GPI anchors). Mutations in genes synthesizing these anchors (like the PIGA gene) can lead to the destruction of the RBC membrane, causing conditions like [[Paroxysmal Nocturnal Hemoglobinuria]].

#### **3. Membrane Carbohydrates (5%)**

Membrane carbohydrates almost invariably occur in combination with proteins or lipids in the form of [[glycoproteins]] or `glycolipids`.

- **`Glycocalyx:** The carbohydrate moieties protrude to the outside of the cell, forming a loose, fuzzy, carbohydrate-rich coat called the glycocalyx.
  - _Functions:_
    - Possesses an overall negative electrical charge, which repels other negative objects.
    - Acts as a biological marker for `cell recognition and immunity.
    - Facilitates intercellular connections and cell-to-cell adhesion.
    - Acts as receptor components for binding hormones (e.g., insulin).

### **Major Functions of the Cell Membrane**

| Function                    | Description                                                                                                                                                                                                        |
| :-------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Boundary and Protection** | Envelops the cell contents and separates the `intracellular environment from the outside world.                                                                                                                    |
| **Selective Permeability**  | Regulates the entry and exit of molecules. Highly permeable to lipid-soluble substances (O2, CO2, alcohol) while restricting water-soluble molecules (ions, glucose) without specific transporters.                |
| **Signal Transduction**     | Contains `membrane receptors that bind to [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], `neurotransmitters, and `growth factors, initiating intracellular cascades. |
| **Cellular Transport**      | Facilitates bulk transport mechanisms such as [[endocytosis]] (pinocytosis, phagocytosis) and [[exocytosis]].                                                                                                      |
| **Cell Adhesion**           | Adhesion molecules (cadherins, `integrins) link the membrane to the extracellular matrix or to neighboring cells, creating tissues.                                                                            |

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
