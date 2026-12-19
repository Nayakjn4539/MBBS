---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 12
---

### ORGANIZATION OF THE CELL

The cell is the fundamental structural and functional unit of the living body. In humans and other multicellular organisms, cells organize into tissues and organ systems to coordinate and maintain body functions. The cell is principally divided into two major compartments: the [[nucleus]] and the [[cytoplasm]]. 

> [!warning] Diagram Alert
> schematic drawing of a typical eukaryotic cell showing the nucleus cell membrane and various intracellular organelles

#### Protoplasm
The different substances that make up the cell are collectively called [[protoplasm]]. The protoplasm is composed mainly of five basic substances:
*   **Water:** The principal fluid medium in most cells (except fat cells). 
*   **Electrolytes:** Provide inorganic chemicals for cellular reactions and operate cellular control mechanisms. Important [[Normal maintenance fluid and electrolyte requirements|electrolytes]] include potassium, magnesium, phosphate, sulfate, bicarbonate, and smaller quantities of sodium, chloride, and calcium. 
*   **Proteins:** Constitute 10% to 20% of the cell mass. They are divided into two types:
    *   ***Structural proteins:*** Form long filaments, [[microtubules]], and the [[cytoskeleton]] of cellular organelles (e.g., cilia, nerve axons). 
    *   ***Functional proteins:*** Mainly enzymes that catalyze specific intracellular chemical reactions.
*   **Lipids:** Include [[phospholipids]], [[cholesterol]], and [[sphingomyelin]]. They form the structural barriers of the cell (such as the [[cell membrane]] and intracellular membranes) because they are insoluble in water.
*   **Carbohydrates:** Present mostly as [[glycoproteins]] and [[glycolipids]]. They play major structural and functional roles in cellular recognition and nutrition.

> **Mnemonic:** To remember the composition of protoplasm: **W**e **E**at **P**roteins, **L**ipids & **C**arbohydrates (**W**ater, **E**lectrolytes, **P**roteins, **L**ipids, **C**arbohydrates).

---

#### The Cell Membrane (Plasmalemma)
The cell membrane (or [[plasma membrane]]) is a thin, pliable, elastic protective sheath enveloping the cell, measuring only 7.5 to 10 nm thick. 
*   **Function:** It separates the intracellular fluid (ICF) from the extracellular fluid (ECF) and acts as a selectively permeable barrier regulating the exchange of substances. 
*   **Structure:** It follows the **Fluid Mosaic Model** proposed by Singer and Nicolson. 
*   **Composition:** 
    *   ***Proteins (55%):*** Arranged in a mosaic pattern, functioning as channels, carriers, receptors, and enzymes.
    *   ***Lipids (40%):*** Phospholipid bilayer (provides fluidity), sphingomyelin, and cholesterol (critical for membrane stability).
    *   ***Carbohydrates (5%):*** Attached to proteins or lipids on the outer surface, forming the glycocalyx.

> [!warning] Diagram Alert
> fluid mosaic model of the cell membrane showing the phospholipid bilayer integral proteins peripheral proteins and carbohydrate chains

---

#### Intracellular Organelles
The cytoplasm contains an aqueous solution (cytosol) filled with suspended organic molecules, ions, cytoskeletal elements, and membrane-bound organelles.

| Organelle | Primary Function |
| :--- | :--- |
| **Nucleus** | Contains the genome (DNA organized into chromosomes); controls cell replication, cell function, and acts as the site for DNA transcription. |
| **[[Mitochondria]]** | "Powerhouses of the cell"; responsible for ATP synthesis via oxidative phosphorylation, and calcium storage. |
| **[[Ribosomes]]** | Translation of mRNA into cytosolic proteins (free ribosomes) or membrane-bound/secreted proteins (attached to the rough ER). |
| **[[Rough Endoplasmic reticulum\|Rough Endoplasmic Reticulum]]** | Dotted with ribosomes; functions in the translation, processing, and folding of proteins intended for the membrane or secretion. |
| **[[Cytoplasm and its organelles\|Smooth Endoplasmic Reticulum]]** | Lacks ribosomes; synthesizes lipids and steroid hormones, stores calcium (e.g., sarcoplasmic reticulum in muscle), and detoxifies drugs. |
| **[[Golgi Apparatus]]** | Modification, sorting, and packaging of proteins and lipids for delivery to other organelles or for exocytosis/secretion. |
| **[[Lysosomes]]** | "Suicidal bags" containing acid hydrolases; responsible for intracellular degradation, phagocytosis, and autophagy. |
| **[[Peroxisomes]]** | Contain oxidases (like catalase); detoxify harmful substances (e.g., alcohol to acetaldehyde) and catabolize very long-chain fatty acids. |
| **Endosomes** | Sort and internalize large particles, small molecules, and water; remove receptors from the plasma membrane. |
| **[[Waste Disposal)#Proteasomes\|Proteasomes]]** | Responsible for the degradation of misfolded or targeted intracellular proteins. |

##### Key Organelle Marker Enzymes
Identifying specific marker enzymes helps in locating and studying distinct cellular organelles:

| Cellular Location | Marker Enzyme |
| :--- | :--- |
| Cell membrane | Na+-K+ ATPase |
| [[Endoplasmic reticulum]] | Glucose-6-phosphatase |
| Golgi apparatus | Galactosyl transferase |
| Lysosomes | Acid phosphatase |
| Peroxisomes | Catalase |
| Mitochondria | ATP synthase |
| Nucleus | RNA polymerase |

---

#### The Cytoskeleton
The [[cell cytoskeleton]] is a dynamic network of fibrillar proteins that maintains cell shape, anchors organelles, and facilitates cell movement. 

1.  **Microtubules:** The largest cytoskeletal structures. They form the structural core of cilia, flagella, nerve axons, and the mitotic spindle. 
2.  **[[Microfilaments]]:** Primarily composed of actin. They reside largely in the outer zone of the cytoplasm (ectoplasm) to provide elastic support for the cell membrane and drive muscle contraction (along with myosin).
3.  **[[Intermediate Filaments]]:** The most abundant cytoskeletal element; highly cell-specific and serve as excellent tumor markers (e.g., keratin in epithelial cells, desmin in muscle cells, GFAP in astrocytes).

> [!warning] Diagram Alert
> structural comparison of microtubules microfilaments and intermediate filaments within the cell cytoskeleton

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
