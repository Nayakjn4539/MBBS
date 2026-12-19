---
status: pending
tags: []
subject: Biochemistry
topic: Glycogen Metabolism
up: 334
---

# Debranching enzyme

### Overview of Debranching Enzyme
The debranching enzyme is a crucial bifunctional enzyme that participates in [[glycogenolysis]] (the breakdown of stored glycogen). While [[glycogen phosphorylase]] is responsible for breaking the primary $\alpha$(1→4) linkages of glycogen, it cannot act on the branch points. It stops cleaving when it reaches four glucosyl residues away from an $\alpha$(1→6) branch point, leaving behind a highly branched, short-chained intermediate known as a limit dextrin. The debranching enzyme is required to remodel this limit dextrin so that glycogen degradation can continue. 

> [!warning] Diagram Alert
> mechanism of action of debranching enzyme acting on a limit dextrin to release free glucose

### Enzymatic Activities
The debranching enzyme consists of a single polypeptide chain that exhibits two distinct, coordinated catalytic activities to remove the branches:

| Enzymatic Activity                                                | Alternate Name            | Mechanism of Action                                                                                                                                                                             | Product                                                         |
| :---------------------------------------------------------------- | :------------------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------- |
| **Oligo-$\alpha$(1→4)$\rightarrow\alpha$(1→4)-glucantransferase** | 4:4 transferase       | Removes the outer 3 glucosyl residues of the 4-residue branch and transfers them to the nonreducing end of another chain. It breaks an $\alpha$(1→4) bond and creates a new $\alpha$(1→4) bond. | An elongated linear chain accessible to glycogen phosphorylase. |
| **Amylo-$\alpha$(1→6)-glucosidase**                               | $\alpha$(1→6)-glucosidase | Hydrolytically cleaves the single remaining glucose residue that is attached via the $\alpha$(1→6) branching linkage.                                                                           | A single molecule of free glucose.                          |

*Key Concept:* The cooperative action of glycogen phosphorylase and the debranching enzyme results in the complete breakdown of [[glycogen]]. While glycogen phosphorylase produces glucose 1-phosphate, the amylo-$\alpha$(1→6)-glucosidase activity of the debranching enzyme directly releases free glucose. 

### Clinical Correlation: Cori's Disease
A genetic deficiency in the debranching enzyme (specifically affecting liver and muscle) leads to Type III Glycogen Storage Disease (GSD III), which is also known as Cori's disease, Forbes' disease, or Limit dextrinosis. 

*   **Pathology:** The inability to properly degrade branch points leads to the extensive accumulation of limit dextrin (abnormal glycogen with short outer branches) in the liver, skeletal muscle, and heart. 
*   **Clinical Presentation:** 
    *   Fasting hypoglycemia (typically milder than in [[von Gierke Disease|Von Gierke's disease]]).
    *   Massive [[Chronic Liver Disease|hepatomegaly]] in infancy.
    *   Progressive muscle weakness and [[Muscular Dystrophy|myopathy]].
    *   Hyperlipidemia and fasting ketosis.
    *   *Diagnostic Clue:* Unlike Von Gierke's disease, blood lactate and uric acid levels are typically normal.

> **Mnemonic for Glycogen Storage Diseases:**
> Remember **ABCD** for the two major branching/debranching diseases:
> *   **A**nderson disease = **B**ranching enzyme defect.
> *   **C**ori's disease = **D**ebranching enzyme defect.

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
