---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 199
---

# AL related Amyloidosis

# AL Amyloidosis (Primary Systemic Amyloidosis)

## Definition and Overview
*   **AL amyloidosis**, also known as **primary systemic amyloidosis**, is the most common form of systemic [[amyloidosis]].
*   It is characterized by the extracellular deposition of misfolded **AL fibril proteins** (amyloid light chains).
*   It is a systemic condition, meaning the amyloid deposits are generalized and affect multiple organ systems throughout the body.

## Biochemical Composition
*   **AL protein**: The amyloid fibril is composed of intact **immunoglobulin light chains**, the amino-terminal fragment of light chains, or a combination of both.
*   **Light Chain Types**: The AL fibril protein is more frequently derived from the **lambda (Î») light chain** than the **kappa (Îº) light chain** (lambda is twice as common). 
*   In any given case of AL amyloidosis, there is amino acid sequence homology among the deposited fibrils.

## Pathogenesis
> [!warning] Diagram Alert
> Flowchart of pathogenesis of AL Amyloidosis showing monoclonal B-cell proliferation leading to amyloid deposition
1.  **Monoclonal Proliferation**: There is a monoclonal proliferation of **plasma cells**, **[[B lymphocytes]]**, or their precursors.
2.  **Excess Production**: These neoplastic cells synthesize abnormal amounts of a single specific immunoglobulin or, more importantly, an excess of free light chains.
3.  **Circulation**: The free, unpaired light chains (also clinically referred to as **Bence Jones proteins**) circulate in the serum. Because of their small molecular size, they are also excreted and concentrated in the urine.
4.  **Partial Degradation**: Limited proteolysis of these larger protein molecules occurs within **[[macrophages]]** that are anatomically closely associated with the amyloid deposits.
5.  **Fibril Formation**: The light chains undergo misfolding into a cross-Î²-pleated sheet configuration, forming insoluble **AL fibrils** that deposit in the extracellular spaces, encroaching on and causing pressure atrophy of adjacent cells.

## Associated Diseases
AL amyloidosis is typically associated with **plasma cell dyscrasias** (immunocyte dyscrasias). The underlying conditions include:
*   **[[Multiple myeloma]]**: About 5-15% of patients with multiple myeloma develop systemic AL amyloidosis.
*   **WaldenstrÃ¶m's macroglobulinemia**
*   **Heavy chain disease**
*   **Solitary plasmacytoma**
*   **Nodular malignant lymphoma** (B-cell lymphoma)
*   *Note*: The majority of patients with AL amyloidosis do not have overt multiple myeloma but rather a subtle monoclonal plasmacytosis in the bone marrow that secretes the precursor proteins.

## Clinical Features and Organ Involvement
The distribution of AL amyloid is systemic, classically presenting as a "Pattern I" distribution. The organs commonly involved include:
*   **[[Heart]]**: Results in **[[restrictive cardiomyopathy]]**, conduction disturbances, arrhythmias, and insidious congestive heart failure. Cardiac failure is a common cause of death.
*   **Kidneys**: This is the most common organ involved. Progressive obliteration of glomeruli leads to *[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]]**, renal failure, and uremia.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]]** / **Bowel**: Can cause malabsorption, diarrhea, and digestive disturbances.
*   **[[Tongue]]**: Nodular deposition causes enlargement, leading to **[[macroglossia]]** (tumor-forming amyloid of the tongue), which hampers speech and swallowing.
*   **Skin**: Can manifest as pinch purpura.
*   **Peripheral Nerves**: Results in peripheral and autonomic neuropathy.
*   **Blood Vessels**: Vascular amyloidosis causes vascular fragility, leading to spontaneous or post-traumatic bleeding. Additionally, AL amyloid can bind and inactivate **[[Coagulation Cascade)|Factor X]]**, leading to a life-threatening bleeding disorder.

## Laboratory Diagnosis and Staining
### Histopathology
*   **Tissue Biopsy**: Diagnosis depends absolutely on the histologic demonstration of amyloid deposits. The most common sites targeted for biopsy are the **[[kidney]]** (if renal manifestations are present), **rectum**, **gingiva**, or an **abdominal fat pad aspirate**.
*   **H&E Stain**: The deposits appear as an amorphous, eosinophilic, structureless, hyaline extracellular substance.
*   **Congo Red Stain**: This is the gold standard stain. It imparts a pink or red color (congophilia) under ordinary light. Under **polarizing microscopy**, the stained amyloid characteristically shows **apple-green birefringence** due to its cross-Î²-pleated sheet configuration.

### Distinguishing AL from AA Amyloidosis
*   **Permanganate Treatment**: When a tissue section is pre-treated with potassium permanganate or trypsin prior to Congo red staining, the congophilia **persists** in **primary amyloid** (AL type). In contrast, the stain turns negative in secondary amyloid (AA type).

### Systemic Investigations
*   **Serum and Urine Protein Electrophoresis** and **Immunoelectrophoresis**: Used to detect the monoclonal immunoglobulin peak (M-spike) and free light chains (**Bence Jones proteins**).
*   **Bone Marrow Aspirate**: Often shows monoclonal plasmacytosis, confirming the underlying plasma cell dyscrasia.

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
