---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 112
---

# McArdle Disease

### McArdle's Disease (Type V Glycogenosis)

McArdle's disease is an inherited metabolic disorder classified under the umbrella of [[glycogen storage diseases]]. It specifically affects the skeletal muscle due to an inability to properly break down stored [[glycogen]] into usable energy during physical exertion. 

#### Etiopathogenesis
*   **Enzyme Defect:** The condition is caused by a specific deficiency of the enzyme muscle phosphorylase. 
*   **Metabolic Consequence:** The lack of this enzyme blocks the degradation of glycogen, leading to the abnormal accumulation of glycogen within the muscle tissues. 

> [!warning] Diagram Alert
> flowchart demonstrating normal glycogen metabolism in skeletal muscles highlighting the enzymatic block at muscle phosphorylase in McArdle's disease

#### Clinical Features
*   **Age of Onset:** The disease typically manifests and becomes common during the 2nd to 4th decades of life.
*   **Muscular Symptoms:** Patients classically present with painful muscle cramps. 
*   **Triggering Factors:** The muscular pain and cramping are characteristically precipitated or worsened especially after [[Glycogenesis|exercise]]. 

#### Laboratory Findings
*   **Urine Analysis:** The detection of myoglobinuria (the presence of [[myoglobin]] in the urine due to muscle breakdown) is observed in approximately half (50%) of the cases. 

#### Differential Enzyme Defect: Type V vs. Type VI Glycogenosis
To avoid confusion in exams, it is crucial to differentiate the phosphorylase enzyme defects based on the target organ. 

| Feature | Type V Glycogenosis (McArdle's Disease) | Type VI Glycogenosis |
| :--- | :--- | :--- |
| **Deficient Enzyme** | Muscle phosphorylase | Liver phosphorylase |
| **Primary Organ Affected** | Skeletal muscle | Liver |

#### Quick Mnemonic
To easily remember the key features of this disease, use the **"4 M's"** of **M**cArdle's:
*   **M**yophosphorylase deficiency (muscle phosphorylase)
*   **M**uscle accumulation of glycogen
*   **M**uscle cramps (painful, post-exercise)
*   **M**yoglobinuria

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
