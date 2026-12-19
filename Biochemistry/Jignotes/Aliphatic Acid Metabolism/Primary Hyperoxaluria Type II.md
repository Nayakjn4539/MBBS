---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 486
---

# Primary Hyperoxaluria Type II

Primary Hyperoxaluria Type II is a rare autosomal recessive metabolic disorder of aliphatic acid metabolism, often referred to clinically as Glyceric Aciduria. It is characterized by an enzymatic defect that leads to the abnormal accumulation and urinary excretion of oxalate and glyceric acid.

#### Enzyme Defect and Pathophysiology
The fundamental defect in Primary Hyperoxaluria Type II is the deficiency or loss of the enzyme D-glyceric dehydrogenase, which is also known as the glyoxylate reductase enzyme complex. Other sources may refer to this specific defect as a deficiency in cytoplasmic glyoxalate oxidase activity. 

*   **Metabolic Block:** Under normal physiological conditions, this enzyme helps metabolize glyoxylate. When the enzyme is deficient, glyoxylate cannot be processed normally and is instead shunted toward the excessive production of oxalate.
*   **Crystal Formation:** Because humans cannot effectively degrade oxalate, the excess is excreted via the kidneys. In the urinary tract, the highly concentrated oxalate readily binds with [[calcium]] to form insoluble calcium oxalate crystals.

> [!warning] Diagram Alert
> metabolic pathway showing the conversion of glyoxylate to oxalate and the enzymatic block at D-glyceric dehydrogenase

#### Clinical Manifestations
Overall, Primary Hyperoxaluria Type II presents as a milder condition and is less serious than [[Primary Hyperoxaluria Type I]].
*   **[[Urolithiasis]]:** The hallmark of the disease is the recurrent formation of kidney stones made of calcium oxalate.
*   **[[Hematuria]]:** Patients frequently present with blood in the urine due to the mechanical damage caused by the stones.
*   **Renal Colic:** Severe, spasmodic flank pain resulting from the passage of stones through the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].
*   While systemic oxalosis (deposition of calcium oxalate in extra-renal tissues) and [[Acute renal failure|renal failure]] are severe risks in Type I, they are significantly less common in Type II.

#### Diagnosis and Management
Management principles are primarily aimed at preventing the supersaturation of oxalate in the urine and minimizing crystal precipitation.
1.  **Hydration Therapy:** The cornerstone of management is maintaining a very high water intake to continuously flush the kidneys and increase oxalate excretion without allowing it to precipitate. 
2.  **Dietary Modifications:** Patients must minimize their dietary intake of oxalates. Foods that should be heavily restricted or avoided include:
    *   Leafy green vegetables (especially spinach)
    *   Sesame seeds
    *   Tea and cocoa
    *   Beetroot and rhubarb

#### Comparison of Primary Hyperoxalurias

| Feature | Primary Hyperoxaluria Type I | Primary Hyperoxaluria Type II |
| :--- | :--- | :--- |
| **Enzyme Defect** | Alanine-glyoxylate aminotransferase | D-glyceric dehydrogenase |
| **Cellular Location** | Hepatic [[peroxisomes]] (protein targeting defect) | Cytoplasm |
| **Associated Metabolite** | High oxalate only | High oxalate and L-glycerate |
| **Clinical Severity** | High risk of [[nephrocalcinosis]] and renal failure | Milder condition, primarily causing urolithiasis |

> **Mnemonic to remember the enzyme for Type II:**
> "**T**wo **G**ood **G**uys" 
> **T**ype **T**wo = **G**lyceric aciduria / D-**G**lyceric dehydrogenase.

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
