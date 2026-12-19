---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 309
---

# Phosphoenolpyruvate Carboxykinase

### Phosphoenolpyruvate Carboxykinase (PEPCK)

Phosphoenolpyruvate carboxykinase (PEPCK) is a vital regulatory enzyme in the metabolic pathway of [[gluconeogenesis]]. It is responsible for bypassing the irreversible pyruvate kinase reaction of [[glycolysis]], allowing the body to synthesize [[glucose]] from non-carbohydrate precursors during states of fasting or starvation. 

#### Reaction Catalyzed
PEPCK catalyzes the simultaneous decarboxylation and phosphorylation of [[oxaloacetate]] to form phosphoenolpyruvate (PEP). 
*   **Substrate:** Oxaloacetate
*   **Product:** Phosphoenolpyruvate
*   **Energy Requirement:** This reaction requires a high-energy phosphate donor, which is strictly GTP (Guanosine Triphosphate). 
*   **Byproducts:** GDP and carbon dioxide (CO2).

> [!warning] Diagram Alert
> conversion of pyruvate to phosphoenolpyruvate via oxaloacetate in gluconeogenesis

#### Cellular Location and Shuttling
The conversion of [[pyruvate]] to phosphoenolpyruvate involves two cellular compartments:
1.  **Inside the [[mitochondria]]:** Pyruvate carboxylase converts pyruvate to oxaloacetate. 
2.  **Transport:** Because the mitochondrial membrane lacks a direct transporter for oxaloacetate, it must be temporarily reduced to malate or transaminated to aspartate.
3.  **Inside the [[cytosol]]:** Once malate or aspartate reaches the cytosol, it is converted back to oxaloacetate. Cytosolic phosphoenolpyruvate carboxykinase then acts on oxaloacetate to generate phosphoenolpyruvate. *(Note: A mitochondrial isozyme of PEPCK also exists, allowing some PEP to be generated directly within the mitochondria and subsequently transported out)*.

#### Regulation of PEPCK
Unlike many metabolic enzymes that are regulated through allosteric effectors or rapid covalent modifications, phosphoenolpyruvate carboxykinase is primarily regulated at the **transcriptional level** (enzyme synthesis and breakdown). 

*   **Upregulation (Induction):** Hormones that signal a fasting or stress state induce the synthesis of PEPCK to stimulate gluconeogenesis. This process is mediated via elevated intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels.
    *   [[Glucagon]]
    *   [[Epinephrine]]
    *   [[Glucocorticoids]] (e.g., [[cortisol]])
*   **Downregulation (Repression):** Hormones signaling a well-fed state repress the transcription of the PEPCK gene.
    *   [[Insulin]]
    *   High [[Blood glucose homeostasis|blood glucose]] levels

**Mnemonic for PEPCK Regulation:**
*   **"G**lucagon and **G**lucocorticoids **G**o make **G**lucose" (Induce PEPCK for gluconeogenesis).
*   **"I**nsulin **I**nhibits" (Represses PEPCK).

#### Key Characteristics of PEPCK

| Feature | Description |
| :--- | :--- |
| **Pathway** | Gluconeogenesis |
| **Reaction** | Oxaloacetate + GTP → Phosphoenolpyruvate + GDP + CO2 |
| **High-Energy Phosphate Donor** | GTP |
| **Main Location** | Cytosol (and Mitochondria) |
| **Inducers (Activators of Transcription)** | Glucagon, Epinephrine, Glucocorticoids |
| **Repressors (Inhibitors of Transcription)** | Insulin |
| **Metabolic State Favoring Activity** | Fasting, [[Starvation]], [[Diabetes mellitus]] |

#### Clinical and Metabolic Significance
*   **Starvation and Fasting:** During prolonged fasting, the depletion of glycogen stores shifts the metabolic burden to gluconeogenesis. The induction of phosphoenolpyruvate carboxykinase by glucagon ensures a continuous supply of glucose for vital organs like the brain and [[Red Cells|erythrocytes]].
*   **Diabetes Mellitus:** In untreated or poorly controlled [[Type 1 Diabetes Mellitus]] or [[Type 2 Diabetes Mellitus]], the lack of effective insulin signaling removes the transcriptional repression on PEPCK. This leads to uninhibited, excessive gluconeogenesis in the liver, heavily contributing to fasting hyperglycemia.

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
