---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 9
---

# Cytoskeleton

### Overview of the Cytoskeleton
The cytoskeleton is a dynamic intracellular network of filamentous proteins that maintains cell shape, provides structural integrity, and facilitates movement. It is divided into three principal components based on their structural features and size: [[microfilaments]], [[intermediate filaments]], and [[microtubules]].

> [!warning] Diagram Alert
> Schematic representation of the three major cytoskeletal components (microfilaments, intermediate filaments, and microtubules) within a cell highlighting their relative sizes and localizations

### 1. Microfilaments
*   **Size:** These are the smallest cytoskeletal structures.
*   **Function:** Actively participate in cell motility and cell division. 
*   **Examples in Pathology & Physiology:**
    *   In normal red blood cells, actin microfilaments associate with spectrin to form a two-dimensional sub-membrane skeleton that maintains the biconcave shape of the erythrocyte.
    *   In [[chronic myeloid leukemia]] (CML), the abnormal BCR/ABL fusion protein demonstrates an increased binding affinity to actin microfilaments, altering the cellular infrastructure.

### 2. Microtubules
*   **Size:** These are the largest of the cytoskeletal filaments.
*   **Function:** Along with microfilaments, they play a critical role in cell motility, intracellular transport, and mitotic spindle formation during cellular division.

### 3. Intermediate Filaments (IFs)
*   **Size:** They have an average diameter of 10 nanometers, placing them intermediate in size between microfilaments and microtubules.
*   **Structure:** They are composed of a superfamily of highly alpha-helical proteins. 
*   **Function:** Their most important function is providing mechanical support for the [[plasma membrane]], especially where it comes into contact with other cells or the [[Pathogenesis of Atherosclerosis|extracellular matrix]]. 
*   *Note on Motility:* Unlike microfilaments and microtubules, intermediate filaments **do not** participate in cell motility.
*   **Location:** The vast majority of IFs are located in the cytoplasm, with the notable exception of lamins, which are exclusively nuclear. 

#### Diagnostic Utility of Intermediate Filaments in Pathology
Intermediate filaments are highly tissue-specific. Because neoplasms generally retain the intermediate filament profile of their cell of origin, identifying these filaments via [[immunohistochemistry]] (IHC) is extremely valuable for categorizing undifferentiated [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]].

| Intermediate Filament Type | Normal Tissue Expression | Diagnostic Usefulness in Neoplasia |
| :--- | :--- | :--- |
| **Cytokeratin** | All [[Simple diffusion\|epithelial cells]] | Carcinoma, Mesothelioma |
| **[[Clinical Aspects of Neoplasia\|Vimentin]]** | Mesenchymal cells | Sarcoma, [[Melanoma]], [[Lymphoma]] |
| **Desmin** | Muscle cells (skeletal, smooth, and cardiac) | Myogenic tumors (e.g., [[Rhabdomyosarcoma]]) |
| **Glial fibrillary acidic protein (GFAP)** | Glial cells (astrocytes, ependymal cells) | Glial tumors (e.g., [[Astrocytoma]]) |
| **Neurofilament** | Neurons and neural crest derivatives | Neural tumors (e.g., [[Neuroblastoma]]) |

> **Mnemonic for Intermediate Filament Tumor Markers:**
> **C**ute **V**ampires **D**rink **G**reat **N**ectar
> *   **C**ytokeratin = **C**arcinoma (Epithelial)
> *   **V**imentin = **V**ascular/Mesenchymal (Sarcomas)
> *   **D**esmin = **D**umbbells/Muscles (Myogenic tumors)
> *   **G**FAP = **G**lial cells (Astrocytomas)
> *   **N**eurofilament = **N**eurons (Neuroblastoma)

### The Cytoskeleton in Cell Death
The cytoskeleton undergoes deliberate destruction during [[apoptosis]] (genetically programmed cell death). Once the apoptotic pathway is initiated, caspases activate endogenous proteases that systematically break down the cytoskeleton. This catastrophic loss of structural support causes the dying cell to shrink, condense, and eventually fragment into membrane-bound apoptotic bodies without eliciting an inflammatory response.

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
