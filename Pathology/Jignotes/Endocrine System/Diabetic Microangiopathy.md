---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 888
---

# Diabetic Microangiopathy

Diabetic microangiopathy encompasses the chronic microvascular complications that arise secondary to the long-term metabolic derangements seen in [[diabetes mellitus]]. The severity and progression of these complications are directly correlated with the degree of poor glycemic control, which is clinically assessed by measuring the mean [[glycated hemoglobin]] (HbA1c) levels. 

#### Pathogenesis
*   The fundamental mechanism involves persistent hyperglycemia leading to the non-enzymatic attachment of [[glucose]] to proteins, producing glycated products and initiating vascular damage.
*   Targeting a good control of [[Blood glucose homeostasis|blood glucose]] (maintaining HbA1c < 7.0%) is proven to significantly reduce the onset and progression of these complications.

> [!warning] Diagram Alert
> flowchart demonstrating the pathogenesis of microvascular damage through persistent hyperglycemia and nonenzymatic glycosylation

#### Major Microvascular Complications
The classic triad of microvascular complications in diabetes mellitus can be remembered using a simple mnemonic.

> **Mnemonic: RNP**
> *   **R** - Retinopathy
> *   **N** - Nephropathy
> *   **P** - Peripheral neuropathy

These major complications specifically include:
1.  **[[Diabetic Retinopathy]]**: Microvascular damage affecting the retinal vessels. 
2.  **[[Diabetic Nephropathy]]**: Progressive renal damage due to glomerular and vascular changes.
3.  **Peripheral Neuropathy**: Ischemic and metabolic damage to peripheral nerves.

---

#### Focus: Diabetic Nephropathy
Among the microvascular complications, diabetic nephropathy is a leading cause of morbidity and mortality. 

##### Natural History & Evolution
*   **Initial Stage**: The disease typically begins with [[Proteinuria|microalbuminuria]].
*   **Progression in Type 1 DM**: In approximately 80% of patients, microalbuminuria progresses over a period of 10 to 15 years to overt nephropathy. This is followed by a progressive decline in the glomerular filtration rate (GFR), ultimately resulting in end stage renal disease.
*   **Progression in Type 2 DM**: Between 20% to 40% of patients with microalbuminuria will progress to overt nephropathy. Subsequently, about 20% of these patients will develop end stage renal disease.

> [!warning] Diagram Alert
> flowchart showing the evolution of diabetic nephropathy from microalbuminuria to decreased glomerular filtration rate and end stage renal disease

##### Histopathology: Diabetic Glomerulosclerosis
The morphological hallmark of renal microangiopathy is diabetic glomerulosclerosis, which primarily affects the glomerular capillaries. Key histological lesions include:

**1. Nodular Glomerulosclerosis (Kimmelstiel-Wilson lesions)**
*   **Specificity**: These nodular lesions are highly specific for diabetes mellitus, particularly [[type 1 diabetes mellitus]] (juvenile-onset diabetes) or islet cell antibody-positive patients.
*   **Morphology**: Characterized by one or more ovoid or spherical, laminated, hyaline, acellular masses located within a lobule of the glomerulus.
*   **Surrounding Structures**: The nodules are peripherally surrounded by glomerular capillary loops, which may have a normal or thickened basement membrane.
*   **Staining Properties**: The nodules are intensely PAS-positive and contain both [[Lipids|lipid]] and [[Coagulation Cascade)\|fibrin]].
*   **Pathologic Consequence**: As these nodules enlarge, they progressively compress the glomerular capillaries and obliterate the entire glomerular tuft.

**2. Fibrin Caps**
*   **Morphology**: Appears as homogeneous, brightly eosinophilic material depositing on the wall of a peripheral capillary within a glomerular lobule.

##### End-Stage Renal Changes
*   The obliteration of the glomerular tuft and involvement of arterioles lead to severe renal ischaemia.
*   This ischemia induces secondary tubular atrophy and interstitial fibrosis.
*   **Gross Appearance**: The end result is a small, contracted kidney.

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
