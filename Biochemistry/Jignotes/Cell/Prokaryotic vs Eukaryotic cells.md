---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 24
---

# Prokaryotic vs Eukaryotic cells

### Overview of Cell Types
The biological world is divided into two major groups of organisms based on the structural complexity and internal organization of their cells: Prokaryotes and Eukaryotes. The fundamental distinction lies in the presence or absence of a true, membrane-bound [[nucleus]] and specialized subcellular organelles.

> [!warning] Diagram Alert
> comparison of a typical prokaryotic bacterial cell and a eukaryotic animal cell highlighting the differences in internal organization and organelles

### 1. Prokaryotic Cells
The term prokaryote originates from Greek (*pro* = before; *karyon* = nucleus). These are relatively simple, primitive cells that lack a defined nuclear envelope and internal compartmentalization. 

**Key Characteristics:**
*   **Size:** Generally smaller, ranging from 1 to 10 Âµm in diameter.
*   **Nucleus:** Lack a true nucleus. The genetic material is densely packed in an irregularly shaped region called the nucleoid, which is not separated from the [[cytoplasm]] by a membrane.
*   **Genetic Material:** Possess a single, circular chromosome of [[DNA]] that is completely devoid of [[histones]] (basic proteins).
*   **Organelles:** Completely lack membrane-bound subcellular organelles such as [[mitochondria]], [[endoplasmic reticulum]], [[Golgi apparatus]], and [[lysosomes]].
*   **Ribosomes:** Contain smaller 70S [[ribosomes]] (composed of 50S and 30S subunits) that float freely in the cytoplasm.
*   **Energy Metabolism:** Since they lack mitochondria, the enzymes responsible for energy metabolism and oxidative processes are bound directly to the [[plasma membrane]].
*   **Cell Envelope:** Typically enveloped by a rigid cell wall (often containing peptidoglycan) outside the plasma membrane.
*   **Cell Division:** Reproduce asexually through simple binary fission; they do not undergo [[mitosis]] or [[meiosis]].
*   **Cytoskeleton:** Lacks a complex [[cytoskeleton]] network.
*   **Transcription & Translation:** Both [[Inhibitors of RNA Synthesis|RNA synthesis]] and protein synthesis occur simultaneously in the same cellular compartment.
*   **Examples:** Bacteria, cyanobacteria (blue-green algae), and archaea.

### 2. Eukaryotic Cells
The term eukaryote originates from Greek (*eu* = true; *karyon* = nucleus). These are highly organized, complex cells that make up multicellular organisms and some advanced unicellular organisms.

**Key Characteristics:**
*   **Size:** Significantly larger, typically ranging from 10 to 100 Âµm in diameter.
*   **Nucleus:** Possess a well-defined, true nucleus surrounded by a double-layered nuclear envelope (perinuclear membrane). It contains a nucleolus rich in RNA.
*   **Genetic Material:** DNA is linear and tightly complexed with histones to form highly structured chromatin and multiple [[chromosomes]].
*   **Organelles:** Contain a rich variety of distinct membrane-bound subcellular organelles (e.g., mitochondria, endoplasmic reticulum, Golgi apparatus, lysosomes, [[peroxisomes]]) which compartmentalize cellular functions.
*   **Ribosomes:** Contain larger 80S ribosomes (composed of 60S and 40S subunits). They can be free-floating or studded onto the outer surface of the rough endoplasmic reticulum.
*   **Energy Metabolism:** The enzymes of energy metabolism, [[electron transport chain]], and [[Oxidative Phosphorylation|oxidative phosphorylation]] are localized within the mitochondria (the "powerhouse" of the cell).
*   **Cell Division:** Somatic cells divide by mitosis, while sexual reproduction involves meiosis.
*   **Cytoskeleton:** Possess a highly dynamic cytoskeleton made of [[microtubules]], [[microfilaments]], and [[intermediate filaments]] that provide shape, support, and facilitate movement.
*   **Transcription & Translation:** Highly compartmentalized; RNA synthesis and processing happen within the nucleus, while protein synthesis takes place in the cytoplasm.
*   **Examples:** Animals, plants, fungi, and protists.

### Detailed Comparison Table

| Feature | Prokaryotic Cells | Eukaryotic Cells |
| :--- | :--- | :--- |
| **Cell Size** | Small (1-10 Âµm) | Large (10-100 Âµm) |
| **Nucleus** | Not well-defined; presents as a nucleoid | Well-defined, surrounded by a nuclear envelope |
| **Genetic Material (DNA)** | Circular, not complexed with histones | Linear, heavily associated with histones |
| **Membrane-bound Organelles** | Absent | Present (e.g., mitochondria, lysosomes, Golgi apparatus) |
| **Ribosomes** | Smaller, 70S (50S + 30S), free in cytoplasm | Larger, 80S (60S + 40S), often bound to endoplasmic reticulum |
| **Energy Metabolism Site** | Enzymes bound to the plasma membrane | Enzymes located in the mitochondria |
| **Cell Division** | Primarily by binary fission; no mitosis | Follows the cell cycle involving mitosis and meiosis |
| **Cytoskeleton** | Absent | Present |
| **Transcription and Translation** | Occur simultaneously in the same compartment | RNA synthesis in nucleus, protein synthesis in cytoplasm |
| **Examples** | Bacteria, Cyanobacteria | Fungi, Plants, Animals |

### Mnemonic for Quick Recall
**PRO** rhymes with **NO**:
*   **NO** true nucleus
*   **NO** membrane-bound subcellular organelles
*   **NO** histones attached to DNA
*   **NO** mitosis

**EU** rhymes with **DO**:
*   **DO** have a true nucleus
*   **DO** have membrane-bound subcellular organelles
*   **DO** have histones attached to DNA
*   **DO** undergo mitosis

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
