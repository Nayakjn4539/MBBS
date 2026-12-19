---
status: pending
tags: []
subject: Biochemistry
topic: Cytoskeleton
up: 40
---

# Microfilaments

### Microfilaments (Actin Filaments)

Microfilaments, also commonly known as actin filaments, are the thinnest structural components of the cytoskeleton. They form a dynamic and tangled meshwork within the cell, providing essential structural support, dictating cell shape, and driving cellular movement.

#### Structural Characteristics
*   **Diameter:** Approximately 5 to 9 nm (the narrowest of the cytoskeletal filaments).
*   **Primary Composition:** They are composed almost exclusively of the contractile protein [[actin]].
*   **Forms of Actin:** 
    *   **G-actin (Globular actin):** The free, unpolymerized monomeric form.
    *   **F-actin (Filamentous actin):** The polymerized, fibrous form created when multiple G-actin monomers fuse together.
*   **Location:** They are found in almost all eukaryotic cells. They predominantly form a dense meshwork just underneath the [[plasma membrane]], forming a highly labile region known as the cell cortex.

> [!warning] Diagram Alert
> flowchart showing the polymerization of globular g-actin monomers into filamentous f-actin in the presence of atp magnesium and potassium ions

#### Polymerization Dynamics
The transition between monomeric and polymeric states is highly dynamic and allows the cell to rapidly change shape and move.
*   **Energy Dependency:** Polymerization is largely dependent on the ratio of [[Adenosine Triphosphate|ATP]] to [[Adenosine Diphosphate\|ADP]] within the cell.
*   **Required Ions:** The assembly of G-actin into F-actin specifically requires the presence of magnesium ions (Mg++) and potassium ions (K+).
*   **Dynamic Instability:** The repeated dissociation and reassembly (treadmilling) of the actin filaments is the fundamental mechanism driving cell motility.

| Feature | G-actin | F-actin |
| :--- | :--- | :--- |
| **Structure** | Globular monomer | Filamentous polymer |
| **Role** | Building block | Structural and contractile element |
| **State** | Unpolymerized | Polymerized |

#### Physiological Functions
*   **Maintenance of Cell Shape:** By forming the cell cortex beneath the plasma membrane, they provide rigidity and determine the overall morphology of the cell.
*   **Cellular Motility:** Essential for cell crawling, [[Phagocytosis|phagocytosis]], and the formation of pseudopodia (e.g., in [[macrophages]] and granulocytes).
*   **Muscle Contraction:** In striated muscle, microfilaments act as the thin filaments of the sarcomere. They slide against the thick filaments composed of [[myosin]] to generate mechanical force and cellular contraction. 
*   **Cytokinesis:** Forms the contractile ring during cell division to physically separate the two daughter cells.

#### Associated Cytoskeletal Proteins
Microfilaments do not act alone; they interact with various anchoring and regulatory proteins to integrate with the rest of the cell.
*   **[[Red Cell Fragility and Membrane Specialties|Spectrin]] and Ankyrin:** In red blood cells (and other cell types), a meshwork of actin filaments and spectrin is securely anchored to the plasma membrane by the protein ankyrin.
*   **Adducin:** A [[calmodulin]]-associated protein that enhances the binding of spectrin to actin.
*   **Dystrophin:** In muscle cells, this vital structural protein connects the intracellular actin filaments to a glycoprotein complex in the [[sarcolemma]] (muscle cell membrane). 
*   **[[Tropomyosin]] and [[Cardiac troponins|Troponin]]:** Regulatory proteins that bind to actin filaments in skeletal muscle and [[cardiac muscle]] to control calcium-dependent contraction.

#### Clinical Significance
*   **[[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|Malignant transformation]]:** The labile cell cortex formed by microfilaments often disappears or drastically reorganizes as a cell's motility increases during cancer metastasis and malignant transformation. 
*   **[[Muscular Dystrophy]]:** Mutations in the gene encoding dystrophin result in [[Duchenne muscular dystrophy]] and [[Becker muscular dystrophy]]. Without functional dystrophin to anchor the microfilaments to the extracellular matrix, muscle fibers become fragile and undergo progressive degeneration.
*   **[[Hereditary Spherocytosis]]:** Defects in spectrin or ankyrin disrupt the tethering of the plasma membrane to the actin cytoskeleton, causing red blood cells to lose their biconcave shape and become fragile spheres prone to hemolysis.

#### Mnemonic
To easily remember the core features of Microfilaments, remember **ACTIN**:
*   **A** - **A**nchors to the plasma membrane (via ankyrin, spectrin, or dystrophin)
*   **C** - **C**ontraction of muscles (slides with myosin)
*   **T** - **T**hin filaments (5 to 9 nm diameter)
*   **I** - **I**ntracellular movement and motility
*   **N** - **N**eeds ATP, [[magnesium]], and [[potassium]] to polymerize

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
