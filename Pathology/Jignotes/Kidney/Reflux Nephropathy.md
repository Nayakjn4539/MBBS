---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 703
---


*Clinical Note: Some specific pathophysiological mechanisms of vesicoureteral reflux detailed below are drawn from external medical expertise to provide a complete and comprehensive answer. You may want to independently verify this specific outside information. The structural findings, clinical features, and associations with FSGS and chronic pyelonephritis are fully supported by the provided sources.*

# Reflux Nephropathy

Reflux nephropathy is a prominent form of chronic tubulointerstitial disease characterized by renal scarring due to the retrograde flow of urine from the [[urinary bladder]] back into the [[ureters]] and renal pelvis (known as vesicoureteral reflux). It is the most common cause of [[chronic pyelonephritis]] and is a major contributor to [[chronic renal failure]] (CRF) in both children and adults.

### Aetiopathogenesis
The development of reflux nephropathy involves a combination of anatomical abnormalities and recurrent infections:
*   **Vesicoureteral Reflux (VUR):** A congenital or acquired incompetence of the vesicoureteral valve allows urine to reflux upward during micturition. 
*   **Intrarenal Reflux:** Infected or sterile urine is forced into the renal parenchyma through the compound papillae, which are anatomically more susceptible to reflux, particularly at the upper and lower poles of the kidney.
*   **Infectious Component:** The refluxing urine often carries bacteria, leading to repeated episodes of urinary tract infection (UTI) and [[acute pyelonephritis]].
*   **Progressive Damage:** Chronic inflammation and fluid back-pressure lead to progressive destruction of nephrons, localized ischemia, and [[fibrosis]].

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of reflux nephropathy from initial vesicoureteral reflux and recurrent UTIs to chronic pyelonephritis, nephron loss, and eventual secondary focal segmental glomerulosclerosis

### Morphologic Features

#### Gross Pathology
*   **Asymmetry:** The kidneys are irregularly and asymmetrically contracted.
*   **Cortical Scars:** Broad, deep, U-shaped scars are visible on the cortical surface. These scars characteristically overlie a blunted and deformed calyx.
*   **Polar Predilection:** Scarring is most prominent at the upper and lower poles of the kidney due to the specific anatomy of the papillae in these regions.

#### Microscopic Pathology
*   **Tubules:** Show variable patterns of atrophy, dilatation, and contraction. The dilated tubules are frequently filled with pink, PAS-positive casts that resemble the colloid of the thyroid gland, an appearance classically termed **thyroidization**.
*   **Interstitium:** Demonstrates uneven interstitial fibrosis accompanied by a prominent chronic inflammatory infiltrate predominantly composed of [[lymphocytes]], plasma cells, and [[macrophages]].
*   **Glomeruli:** 
    *   Glomeruli may appear relatively normal in early stages.
    *   In late stages, they undergo [[glomerulosclerosis]] secondary to extensive nephron loss.
    *   A critical complication is the development of secondary **[[Focal Segmental Glomerulosclerosis]]** (FSGS) due to adaptive hyperfiltration in the surviving intact nephrons.
*   **[[Blood Vessels]]:** Small arteries and arterioles demonstrate changes identical to benign arteriosclerosis or hyaline arteriolosclerosis, driven by associated [[systemic hypertension]].

### Clinical Features
*   Often insidious in onset; frequently suspected in children with recurrent [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   Gradual onset of renal insufficiency leading to azotaemia.
*   Patients often present with significant systemic hypertension.
*   Presence of [[proteinuria]]; if secondary Focal Segmental Glomerulosclerosis develops, proteinuria can reach the nephrotic range.
*   Bilateral and progressive disease leads to chronic renal failure and eventual uraemia.

### Laboratory and Radiological Diagnosis
1.  **[[Routine urine analysis|Urine Analysis]]:** 
    *   May demonstrate sterile pyuria or bacteriuria.
    *   Urine microscopy may reveal waxy casts and broad casts, which are indicative of advanced chronic renal disease.
2.  **Imaging:**
    *   **[[Ultrasonography]]:** Used to determine the size and shape of the kidney, revealing asymmetrical contraction and cortical thinning.
    *   **Pyelogram (Intravenous/Retrograde):** The diagnostic hallmark is the demonstration of asymmetrical contraction of the kidneys alongside characteristic **blunting and deformity of the pelvocalyceal system**.

---

### Differential Diagnosis: Secondary Causes of FSGS
Because reflux nephropathy strongly predisposes the patient to secondary FSGS, it is critical to distinguish it from primary forms and other secondary causes.

**Table: Causes of Focal Segmental Glomerulosclerosis (FSGS)**
| Category | Aetiology / Associated Conditions |
| :--- | :--- |
| **Primary FSGS** | Idiopathic (Defect in Phospholipase A2 receptor gene) |
| **Secondary FSGS** | **Reflux nephropathy** |
| | Renal ablation surgery |
| | [[IgA nephropathy]] |
| | [[Sickle cell anemia]] |
| | [[HIV  AIDS\|HIV infection]] |
| | Heroin abuse |
| | Systemic hypertension |

---

### Mnemonic for Reflux Nephropathy
To easily recall the core concepts and complications, use the mnemonic **REFLUX**:
*   **R**ecurrent UTIs
*   **E**nd-stage renal disease / chronic renal failure 
*   **F**ocal segmental glomerulosclerosis (FSGS)
*   **L**oss of nephrons / Lymphocytic infiltrate
*   **U**neven interstitial fibrosis and asymmetric kidneys
*   **X**-ray (Pyelogram) shows blunted and deformed calyces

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
