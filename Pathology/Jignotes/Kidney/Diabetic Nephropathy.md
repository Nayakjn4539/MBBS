---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 698
---

# Diabetic Nephropathy

Diabetic Nephropathy is a major microvascular complication of both Type 1 and Type 2 [[Diabetes Mellitus]] and stands as one of the leading causes of [[Clinical Manifestations of Renal Disease|End-Stage Renal Disease]] (ESRD) worldwide. It is characterized by progressive renal damage driven by chronic hyperglycemia, culminating in proteinuria, declining Glomerular Filtration Rate (GFR), and systemic hypertension.

#### Pathogenesis
The mechanism of glomerular injury in Diabetic Nephropathy is primarily a non-immunological metabolic injury. 

*   **Non-enzymatic glycosylation (NEG):** Chronic hyperglycemia leads to the non-enzymatic attachment of glucose to proteins in the vascular basement membrane. 
*   **Vascular Changes:** NEG of the vascular basement membrane results in hyaline arteriolosclerosis. 
*   **Haemodynamic Alterations:** This arteriosclerotic process preferentially involves the efferent arteriole more severely than the afferent arteriole. The resulting resistance in the efferent outflow leads to high glomerular filtration pressure (hyperfiltration injury).
*   **Matrix Production:** The resulting physical stress and metabolic disturbances trigger mesangial cells to produce excess extracellular matrix, leading to progressive [[glomerulosclerosis]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of diabetic nephropathy from non-enzymatic glycosylation to hyperfiltration and eventual glomerulosclerosis

#### Clinical Evolution & Progression
The progression of the disease typically follows a defined timeline, particularly well-documented in Type 1 Diabetes Mellitus:
1.  **[[Proteinuria|Microalbuminuria]]:** The earliest detectable clinical sign. In 80% of patients with Type 1 DM, microalbuminuria progresses over 10–15 years to overt nephropathy. In Type 2 DM, 20–40% of patients with microalbuminuria progress to overt nephropathy. Tests for microalbuminuria (detecting small amounts of urinary albumin excretion) are vital since routine dipstick tests may be negative at this stage.
2.  **Clinical/Overt Proteinuria:** Indicated by a positive routine dipstick test, which may manifest as non-nephrotic proteinuria initially and later progress to full-blown [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]].
3.  **Progressive Renal Failure:** Characterized by a steady fall in Glomerular Filtration Rate and eventual progression to End-Stage Renal Disease.

#### Morphological Changes
The pathological hallmarks of Diabetic Nephropathy affect all four compartments of the kidney: glomeruli, vessels, tubules, and the interstitium.

##### 1. Glomerular Lesions
Glomerular changes are the most prominent and diagnostic features of the disease.
*   **Capillary basement membrane thickening:** The earliest morphological change is a widespread, uniform thickening of the glomerular basement membrane (GBM) accompanied by mesangial widening.
*   **Diffuse glomerulosclerosis:** The most common finding. It is characterized by an overall thickening of the GBM and a diffuse increase in the mesangial matrix along with the proliferation of mesangial cells.
*   **Nodular glomerulosclerosis:** Also uniquely known as **Kimmelstiel-Wilson lesions** or intercapillary glomerulosclerosis. This finding is pathognomonic and highly specific for diabetic nephropathy. 
    *   *Microscopic appearance:* Seen as ovoid or spherical, laminated, hyaline, acellular masses located at the periphery of the glomerular lobule. 
    *   These nodules are Periodic acid-Schiff (PAS)-positive and contain lipid and fibrin. 
    *   As the nodules enlarge, they compress surrounding glomerular capillaries and obliterate the glomerular tuft.
*   **Exudative Lesions:** Formed by the accumulation of proteins, lipids, and fibrin.
    *   *Fibrin cap:* A homogeneous, brightly eosinophilic material appearing on the wall of a peripheral capillary loop.
    *   *Capsular drop:* Similar eosinophilic material deposited on the parietal layer of Bowman's capsule.

> [!warning] Diagram Alert
> microscopic appearance of nodular glomerulosclerosis showing Kimmelstiel-Wilson nodules, fibrin caps, and thickened basement membrane

##### 2. Tubular Lesions
*   **Armanni-Ebstein lesions:** These are specific tubular changes seen in diabetics. Because normal cellular uptake of glucose is impaired and filtrate glucose is very high, heavy glycogen deposits occur in the epithelium of the [[proximal convoluted tubule]] (PCT) and the descending [[loop of Henle]].
    *   *Microscopic appearance:* The glycogen deposits produce clear vacuoles in the cytoplasm of the affected tubular cells.

##### 3. Vascular Lesions
*   **Hyaline arteriolosclerosis:** Strongly affects both afferent and efferent arterioles, causing marked thickening of the vessel walls and luminal narrowing.

##### 4. Interstitial Lesions & Associated Conditions
*   **Tubular Atrophy & Interstitial Fibrosis:** Progressive glomerular and arteriolar involvement leads to renal ischemia. This results in tubular atrophy and fine interstitial fibrosis, ultimately producing a small, contracted kidney grossly.
*   **Infections:** Diabetics have a high susceptibility to urinary tract infections. [[Acute pyelonephritis]] and [[chronic pyelonephritis]] are common.
*   **Renal papillary necrosis:** Also known as necrotizing papillitis, this is a severe complication of acute pyelonephritis in the setting of diabetes, presenting with gross hematuria and flank pain.

#### Comparison of Glomerulosclerosis Types

| Feature | Diffuse Glomerulosclerosis | Nodular Glomerulosclerosis (KW Lesions) |
| :--- | :--- | :--- |
| **Frequency** | Most common morphological finding | Less common, but highly specific/pathognomonic |
| **Distribution** | Diffuse involvement of all lobules and most glomeruli | Focal and segmental initially; affects single or multiple lobules |
| **Morphology** | Global mesangial matrix expansion and GBM thickening | Ovoid, acellular, laminated, PAS-positive hyaline masses |
| **Effect on Capillaries** | Gradual generalized narrowing | Compresses peripheral capillary loops, obliterating the tuft |

#### Mnemonic for Diabetic Nephropathy Morphology
To remember the key pathological findings in the kidney, use the mnemonic **KIDNEY**:
*   **K** - **K**immelstiel-Wilson nodules (Nodular glomerulosclerosis, pathognomonic)
*   **I** - **I**nfections (Acute pyelonephritis & Renal papillary necrosis)
*   **D** - **D**iffuse glomerulosclerosis (Most common finding)
*   **N** - **N**on-enzymatic glycosylation of basement membranes
*   **E** - **E**fferent arteriole > Afferent arteriole (Hyaline arteriolosclerosis)
*   **Y** - **Y**ellow/clear vacuoles in tubules (Armanni-Ebstein lesions due to glycogen)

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
