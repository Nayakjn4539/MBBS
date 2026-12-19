---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 485
---

# Primary Hyperoxaluria Type I

### Overview of Primary Hyperoxaluria Type I
Primary Hyperoxaluria Type I (PH1) is a rare, autosomal recessive [[Inborn errors of metabolism|inborn error of metabolism]] linked to the catabolic pathway of [[glycine]]. It is the most common and severe form of the primary hyperoxalurias, characterized by the continuous, excessive endogenous production of oxalate, leading to severe renal damage and systemic oxalosis.

### Biochemical Defect
The core pathology of Primary Hyperoxaluria Type I lies in the defective metabolism of glyoxylate, an intermediate in glycine metabolism.

*   **Defective Enzyme:** Alanine-glyoxylate aminotransferase (also known as glycine transaminase). 
*   **Normal Function:** Normally, this enzyme converts glyoxylate back to glycine using [[alanine]] as the amino group donor. 
*   **Cofactor:** The enzyme is strictly dependent on [[Vitamin B6|pyridoxine]] (Vitamin B6) in the form of pyridoxal phosphate (PLP).
*   **Subcellular Localization & Protein Targeting Defect:** The normal enzyme is strictly localized to the hepatic peroxisomes. In a large subset of PH1 patients, a protein targeting defect occurs. Due to genetic mutation, the enzyme is aberrantly mistargeted to the [[mitochondria]] instead of the [[peroxisomes]]. Because the required substrate pool is in the peroxisome, the mistargeted enzyme is functionally inactive.

> [!warning] Diagram Alert
> biochemical pathway showing glyoxylate accumulation and its subsequent oxidation to oxalate due to alanine-glyoxylate aminotransferase deficiency

### Pathogenesis
1. **Accumulation of Substrate:** The failure to transaminate glyoxylate leads to its massive intracellular accumulation.
2. **Alternative Oxidation:** The accumulated glyoxylate is subsequently oxidized into oxalate (oxalic acid).
3. **Insolubility:** Oxalate cannot be further metabolized by humans and must be excreted by the kidneys. It forms highly insoluble calcium oxalate complexes in physiological fluids.
4. **Tissue Deposition:** The continuous heavy load of oxalate saturates renal excretion, causing crystal precipitation in the urinary tract and, eventually, widespread tissue deposition.

### Clinical Manifestations
The clinical course is typically severe, with rapid progression to [[Clinical Manifestations of Renal Disease|End-Stage Renal Disease]] (ESRD).

*   **Renal System:** 
    *   **[[Urolithiasis]]:** Recurrent, progressive bilateral calcium oxalate stones in the urinary tract, leading to renal colic and [[hematuria]].
    *   **[[Nephrocalcinosis]]:** Deposition of calcium oxalate directly into the renal parenchyma.
    *   **Recurrent urinary tract infections:** Secondary to stone formation and obstruction.
    *   **[[Acute renal failure|Renal failure]]:** Progressive loss of kidney function. More than 50% of patients develop renal failure by age 15, and up to 80% by age 30.
*   **Systemic Oxalosis:** Once renal clearance declines, oxalate builds up in the blood and deposits in extrarenal tissues:
    *   **Cardiovascular:** Deposition in blood vessels causing spasms of large arteries, Raynaud syndrome, and [[gangrene]].
    *   **Musculoskeletal:** Bone deposits causing deep bone pain and osteosclerosis.
    *   **Ocular:** Vision-associated problems and retinal oxalate deposition.
    *   **Neurological:** [[Uremia]] and peripheral neuropathies.

### Laboratory Findings and Diagnosis
| Parameter | Finding in Primary Hyperoxaluria Type I |
| :--- | :--- |
| **Urine Oxalate** | Massively elevated (up to 600 mg/day vs. normal < 50 mg/day). |
| **Urine Glycine** | Normal (differentiating it from [[glycinuria]]). |
| **Serum Oxalate** | Markedly elevated, especially as GFR declines. |
| **Urine Sediment** | Presence of calcium oxalate crystals. |
| **Definitive Diagnosis** | Enzyme assay from [[liver biopsy]] confirming absent or misplaced alanine-glyoxylate aminotransferase activity; or genetic testing. |

### Treatment and Management
Management aims to reduce oxalate production and increase its solubility to delay renal failure.

*   **Vitamin B6 therapy (Pyridoxine):** Administered in high doses. A significant subset of patients are "B6-responsive", where the cofactor helps stabilize the residual enzyme activity and reduces oxalate production.
*   **Hyperhydration:** High fluid intake to dilute urine and prevent crystal precipitation.
*   **Dietary Modifications:** Restriction of oxalate-rich foods (e.g., leafy green vegetables, spinach, beetroot, sesame seeds, tea, cocoa). Note: Dietary restriction alone is insufficient because the bulk of the oxalate is endogenously synthesized.
*   **Dialysis:** Standard hemodialysis is generally ineffective at clearing the massive and continuous systemic load of oxalate.
*   **Organ Transplantation:** Early liver transplantation is curative as it provides a normal source of the peroxisomal enzyme. It is frequently combined with a kidney transplant (dual organ transplant) to replace the irreparably damaged kidneys.

> **ðŸ’¡ Mnemonic to remember the core defect:**
> **"P-H-1"** 
> **P**eroxisomal targeting defect
> **H**alts **1** enzyme: Alanine-glyoxylate aminotransferase
> Resulting in huge **Oxalate** stones.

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
