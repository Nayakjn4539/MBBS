---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 679
---

# Glomerulosclerosis

Glomerulosclerosis refers to the scarring or hardening of the glomeruli within the kidney. This process disrupts the normal filtration barrier, leading to protein leakage into the urine, and can progressively advance to [[chronic renal failure]]. The condition typically presents clinically as a[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]] or progressive renal insufficiency. It encompasses various distinct pathological entities, most notably [[Focal Segmental Glomerulosclerosis]] and Diabetic Glomerulosclerosis.

---

### Focal Segmental Glomerulosclerosis (FSGS)

Focal Segmental Glomerulosclerosis is a major cause of nephrotic syndrome, particularly noted as the most common cause in adults, African Americans, and Hispanics. 

The terminology defines its morphological distribution:
*   **Focal:** Involves only some glomeruli (less than 50% of the total glomeruli).
*   **Segmental:** Involves only a portion of the affected glomerular tuft.

#### Aetiology
FSGS is classified based on its underlying cause into primary and secondary forms:
1.  **Primary FSGS:** Idiopathic in nature.
2.  **Secondary FSGS:** Arises as a secondary response to a variety of insults or adaptations. 

> **Mnemonic for Secondary FSGS Causes:**
> **"High Hippos Sing Rap"**
> *   **H**eroin abuse
> *   **H**IV infection
> *   **S**ickle cell disease
> *   **R**eflux nephropathy and **R**enal ablation surgery
> *(Note: Systemic hypertension and IgA nephropathy are also secondary causes).*

#### Pathological Features

| Examination Type | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy (LM)** | Shows focal and segmental sclerosis (<50% of the glomerulus involved). |
| **Electron Microscopy (EM)** | Diffuse effacement of podocyte foot processes. |
| **[[Immunofluorescence]] (IF)** | Negative; there are no immune complex deposits. |

#### Clinical Course & Prognosis
Patients typically present with nephrotic syndrome (manifesting with [[proteinuria]], hypoalbuminaemia, hyperlipidaemia, and lipiduria). Unlike [[Minimal Change Disease]], FSGS has a poor response to corticosteroid therapy and relentlessly progresses to chronic renal failure.

> [!warning] Diagram Alert
> Flowchart detailing the progression of podocyte injury leading to focal segmental sclerosis and eventual chronic renal failure

---

### Diabetic Glomerulosclerosis

[[Diabetic nephropathy]] is a major microvascular complication of long-standing [[diabetes mellitus]]. The evolution of the disease typically moves from [[Proteinuria\|microalbuminuria]] to overt [[Diabetic Nephropathy\|nephropathy]], eventually resulting in a progressive fall in the glomerular filtration rate (GFR) and end-stage renal disease. 

Pathologically, it manifests primarily in two forms within the glomeruli:

#### 1. Nodular Glomerulosclerosis (Kimmelstiel-Wilson Lesions)
*   **Specificity:** Highly specific for [[type 1 diabetes mellitus]] or islet cell antibody-positive diabetes. It is the most specific finding in diabetic nephropathy.
*   **Morphology:** Characterized by ovoid or spherical, laminated, hyaline, and acellular masses located within a glomerular lobule. 
*   **Staining:** These nodules are distinctively pink and PAS-positive nodules that contain [[Lipids|lipid]] and [[Coagulation Cascade)\|fibrin]].
*   **Architecture:** The nodules are peripherally surrounded by glomerular capillary loops which may have normal or thickened glomerular basement membranes. 
*   **Progression:** As these nodules enlarge, they compress the glomerular capillaries, ultimately obliterating the glomerular tuft and leading to renal ischaemia, tubular atrophy, and small, contracted kidneys.

> [!warning] Diagram Alert
> Histological illustration of Kimmelstiel-Wilson nodules showing spherical pink PAS-positive hyaline masses in the periphery of the glomerular tuft

#### 2. Diffuse Glomerulosclerosis
*   **Prevalence:** This is the most common finding in diabetic nephropathy.
*   **Features:** Involves widespread thickening of the glomerular basement membrane and an increase in mesangial matrix throughout the glomeruli.

#### Other Associated Diabetic Lesions
*   **Fibrin Caps:** Homogeneous, brightly eosinophilic material appearing on the wall of a peripheral capillary of a lobule.
*   **Armanni-Ebstein Lesions:** Glycogen-filled vacuoles seen in the tubular epithelial cells.

---

### Other Forms & Causes of Glomerulosclerosis

*   **Collapsing Glomerulosclerosis:** A morphological variant of FSGS characterized by the collapse of the glomerular tuft and hyperplasia of the overlying visceral epithelial cells. 
*   **Secondary to Tubulointerstitial Damage:** Glomerulosclerosis can occur secondary to advanced nephron loss in end-stage diseases like [[chronic pyelonephritis]].
*   **[[Lupus Nephritis]] (Grade VI):** The advanced stage of renal involvement in [[Systemic Lupus Erythematosus]] (SLE) is characterized as dense sclerosing lupus nephritis (Grade VI), where extensive global sclerosis replaces the functional glomerular architecture.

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
