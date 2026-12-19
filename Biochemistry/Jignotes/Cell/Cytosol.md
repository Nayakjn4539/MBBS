---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 32
---

# Cytosol

### Definition and Characteristics
The cellular matrix and the organelle-free sap of the cell are collectively referred to as the cytosol. 
*   **Physical Properties:** It acts as an aqueous, gel-like medium that contains several enzymes, metabolites, and salts. It has a highly concentrated protein content.
*   **Laboratory Isolation:** The cytosol is defined biochemically as the portion of the [[cytoplasm]] that remains in the supernatant after the gentle breakage of the [[plasma membrane]] and subsequent differential centrifugation of the extract at 150,000 *g* for 1 hour.
*   **Structural Support:** It contains a complex network of protein filaments that spread throughout the cell, forming the [[cytoskeleton]] (which includes [[microtubules]], actin filaments, and [[intermediate filaments]]).

> [!warning] Diagram Alert
> structure of a cell highlighting the cytosol and suspended organelles

### Cellular Components within the Cytosol
While the cytosol lacks membrane-bound organelles, it plays host to several critical non-membranous structures:
*   **Free ribosomes:** Often existing in the form of a polysome (multiple ribosomes attached to a single mRNA), these two-subunit structures are the primary sites of protein synthesis.
*   **Enzymes and Cofactors:** The cytosol acts as a large reaction compartment where substrates and cofactors interact with various soluble enzymes.

### Marker Enzymes
To identify the cytosol during cellular fractionation, specific [[Cytosol#Marker Enzymes|marker enzymes]] are utilized. The primary marker enzymes for the cytosol include:
1.  **[[Lactate dehydrogenase]] (LDH)**.
2.  **[[Glucose-6-phosphate dehydrogenase]] (G6PD)**.

### Metabolic Functions
The cytosol is the central hub for numerous metabolic pathways. A major role of the cytosol is to support the synthesis of proteins on the rough endoplasmic reticulum by readily supplying the required energy and cofactors. 

#### Pathways Exclusively in the Cytosol
The following metabolic pathways take place entirely within the cytosol:
*   **Carbohydrate Metabolism:** [[Glycolysis]], Glycogen metabolism (glycogenesis and glycogenolysis), and the [[Energetics of HMP Shunt Pathway|HMP shunt pathway]] (Hexose Monophosphate Shunt).
*   **Lipid Metabolism:** Fatty acid synthesis.
*   **Protein/Amino Acid Metabolism:** Protein synthesis (translation) and Transaminations.
*   **Nucleotide Metabolism:** Purine synthesis.

> **Mnemonic:** To remember the major pathways occurring exclusively in the cytosol:
> **G**reat **G**uys **H**elp **F**ix **P**eople's **P**roblems
> *   **G**lycolysis
> *   **G**lycogen metabolism
> *   **H**MP shunt
> *   **F**atty acid synthesis
> *   **P**rotein synthesis
> *   **P**urine synthesis

#### Pathways Shared Between the Cytosol and Organelles
Several metabolic pathways are compartmentalized, meaning they take place partly in the cytosol and partly within other organelles (like [[mitochondria]] or the [[endoplasmic reticulum]]):

| Metabolic Pathway | Cytosolic Component |
| :--- | :--- |
| **[[Heme synthesis]]** | Intermediate steps occur in the cytosol. |
| **[[Urea cycle]]** | Later steps (Argininosuccinate to Urea) occur in the cytosol. |
| **Pyrimidine synthesis** | Most steps occur in the cytosol, except for the dihydroorotate dehydrogenase step. |
| **[[Cholesterol synthesis]]** | Early steps take place in the cytosol and [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]]. |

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
