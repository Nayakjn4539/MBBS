---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 29
---

# Intracellular Accumulations-Proteins

### Pathogenesis of Intracellular Protein Accumulations

Excessive intracellular accumulation of [[Protein|proteins]] is a common manifestation of cell injury or altered cellular metabolism. These accumulations typically appear as rounded, eosinophilic (pink), glassy droplets, vacuoles, or aggregates within the cytoplasm on routine H&E stain. 

The accumulation occurs due to an imbalance between the synthesis, transport, and degradation of intracellular proteins. The major mechanisms include:

1. **Excessive Reabsorption:** Increased uptake of proteins by endocytosis/pinocytosis.
2. **Excessive Synthesis:** Cellular production of normal proteins exceeds the capacity of the [[endoplasmic reticulum]] to process and secrete them.
3. **Defective Transport and Secretion:** Genetic mutations cause synthesis of misfolded proteins that cannot be properly transported, leading to retention in the rough endoplasmic reticulum (RER).
4. **Cytoskeletal Abnormalities:** Accumulation and aggregation of normal or mutated cytoskeletal components (e.g., [[microtubules]], [[intermediate filaments]]).

> [!warning] Diagram Alert
> Flowchart depicting the four main mechanisms of intracellular protein accumulation: excessive reabsorption, overproduction, defective transport/misfolding, and cytoskeletal aggregation, showing their respective cellular pathways.

---

### Major Clinical Examples and Morphology

#### 1. Reabsorption Droplets in Renal Tubules
*   **Pathophysiology:** Seen in conditions with heavy [[proteinuria]] (e.g.,[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]]). Normal trace amounts of filtered proteins are reabsorbed by pinocytosis in the proximal convoluted tubules. When filtration is massive, the tubular cells become engorged with reabsorbed protein.
*   **Morphology:** Appears as multiple, pink, glass-like hyaline droplets within the cytoplasm of the tubular epithelial cells.
*   **Reversibility:** If the underlying glomerular disease is treated and proteinuria resolves, the droplets are metabolized and clear completely.

#### 2. Excessive Production of Normal Secretory Proteins
*   **Pathophysiology:** Chronic immune stimulation or plasma cell dyscrasias (e.g., [[multiple myeloma]]) lead to the massive synthesis of [[immunoglobulins]] (antibodies) by plasma cells.
*   **Morphology:** The RER becomes vastly distended, producing large, homogeneous, eosinophilic inclusions.
    *   **Russell bodies:** Intracytoplasmic inclusions of accumulated immunoglobulins.
    *   **Dutcher bodies:** Intranuclear inclusions of accumulated immunoglobulins (pseudo-inclusions that invaginate into the nuclear space).

#### 3. Defective Folding and Transport (Protein-Misfolding Diseases)
*   **Pathophysiology:** A genetic mutation alters the protein structure, preventing it from folding properly. The misfolded protein triggers the unfolded protein response (ER stress) and is retained within the cell instead of being secreted.
*   **Clinical Example:** [[Alpha 1 antitrypsin|Alpha-1 antitrypsin deficiency]] (PiZZ phenotype). 
*   **Morphology:** The mutant alpha-1 antitrypsin protein builds up in the ER of [[Bilirubin Metabolism\|hepatocytes]], appearing as round, eosinophilic, cytoplasmic globules. 
*   **Diagnostic Stain:** These globules are strongly positive for Periodic acid-Schiff stain and are diastase-resistant (PAS-D positive).

#### 4. Accumulation of Cytoskeletal Proteins
*   **Pathophysiology:** The [[cytoskeleton]] consists of [[microfilaments]], microtubules, and intermediate filaments. Pathological injury or aging can cause these proteins to collapse and form tangled intracellular aggregates.
*   **Clinical Examples:**
    *   **[[Alcoholic liver disease]]:** Hepatocyte injury leads to the aggregation of cytokeratin intermediate filaments, forming Mallory-Denk bodies (also called alcoholic hyaline). They appear as eosinophilic, amorphous, rope-like or "tangled skein" inclusions in the perinuclear cytoplasm.
    *   **[[Alzheimer's Disease|Alzheimer disease]]:** Neuronal injury leads to the formation of neurofibrillary tangles, which are intracellular aggregates of abnormally hyperphosphorylated tau protein and neurofilaments.

> [!warning] Diagram Alert
> Microscopic illustration comparing the visual differences between Russell bodies in plasma cells, Mallory-Denk bodies in hepatocytes, and Neurofibrillary tangles in neurons.

---

### Key Protein Accumulations and Their Characteristics

| Cellular Inclusion | Associated Disease/Condition | Composition | Cellular Location |
| :--- | :--- | :--- | :--- |
| **Reabsorption droplets** | Nephrotic syndrome, glomerular diseases | Filtered plasma proteins | [[Proximal convoluted tubule]] cells |
| **Russell bodies** | Multiple myeloma, chronic inflammation | Immunoglobulins | Cytoplasm of plasma cells |
| **Dutcher bodies** | [[Lymphoplasmacytic lymphoma]], Multiple myeloma | Immunoglobulins | Nucleus of plasma cells |
| **Mallory-Denk bodies** | Alcoholic liver disease, Wilson disease | Cytokeratin intermediate filaments | Cytoplasm of hepatocytes |
| **Alpha-1 antitrypsin globules** | Alpha-1 antitrypsin deficiency | Misfolded alpha-1 antitrypsin | Cytoplasm of hepatocytes |
| **Neurofibrillary tangles** | Alzheimer disease | Hyperphosphorylated tau protein | Cytoplasm of neurons |

---

### Special Stains Used in Protein Accumulations

Identifying specific protein accumulations often requires special histochemical stains beyond routine H&E.

| Substance / Accumulation | Primary Stain Used | Interpretation / Result |
| :--- | :--- | :--- |
| **General Intracellular Proteins** | Routine H&E | Eosinophilic (pink), homogenous |
| **Alpha-1 antitrypsin globules** | Periodic acid-Schiff (PAS) with Diastase | PAS positive, Diastase-resistant (Magenta color) |
| **Mallory-Denk bodies** | Masson's trichrome / Immunohistochemistry | Stains blue/red; positive for cytokeratin |
| **Neurofibrillary tangles** | Bielschowsky silver stain | Axons and neurofibrils stain black |

---

### Easy to Remember Mnemonics

**Mnemonic for conditions associated with Mallory-Denk bodies (Alcoholic Hyaline):**
**"New Indian WATCH"**
*   **N** - **N**on-alcoholic steatohepatitis (NASH)
*   **I** - **I**ndian childhood cirrhosis
*   **W** - **W**ilson disease
*   **A** - **A**lcoholic liver disease (Most common)
*   **T** - **T**umors ([[Hepatocellular carcinoma]])
*   **C** - **C**irrhosis ([[Primary biliary cirrhosis]])
*   **H** - **H**epatocellular injury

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
