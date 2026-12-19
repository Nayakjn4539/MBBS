---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 702
---

# Chronic Pyelonephritis

**Chronic pyelonephritis** (CPN) is a chronic infectious form of [[tubulointerstitial nephritis]] characterized by progressive inflammation and scarring of the renal tubules, renal interstitium, and the renal pelvis. The chronicity of the process results in progressive damage to an increasing number of nephrons, ultimately culminating in [[chronic renal failure]].

#### Aetiopathogenesis and Mechanisms
The pathogenesis of chronic pyelonephritis is broadly classified into two major mechanisms based on the initiating underlying defect:

1.  **[[Vesicoureteric reflux]] (Reflux Nephropathy):** 
    *   The most common cause of CPN. 
    *   Characterized by the backflow of infected urine from the [[urinary bladder]] up into the [[ureters]] and renal pelvis. 
    *   This causes infection of the peripheral renal papillae and leads to consequent cortical scars predominantly at the poles of the kidney.
2.  **Obstructive pyelonephritis:**
    *   Due to chronic or recurrent obstruction of the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]] (e.g., from calculi, strictures, or tumors).
    *   High-pressure backflow of urine facilitates infection of all the renal papillae uniformly.
    *   Results in diffuse scarring of the kidney and thinning of the renal cortex.

> [!warning] Diagram Alert
> diagrammatic representation of the mechanisms of chronic pyelonephritis showing vesicoureteric reflux with polar scarring versus obstructive pyelonephritis with diffuse scarring and thinning of the cortex

#### Morphology

**Gross Pathology**
*   **Size and Shape:** The kidney is usually small, contracted, and asymmetrically scarred.
*   **Cortical Surface:** The renal capsule is adherent to the cortex, and the surface displays coarse, irregular cortical scars.
*   **Internal Appearance:** Characterized by calyectasis (blunting and deformity of the pelvocalyceal system) and distorted renal calyces.

**Microscopic Features**
The microscopic findings reflect chronic damage and attempted repair:
*   **Interstitium:** Uneven interstitial fibrosis accompanied by a marked inflammatory infiltrate (predominantly chronic inflammatory cells).
*   **Tubules:** Marked tubular atrophy or loss with regions of tubular dilatation and contraction.
*   ***Thyroidization*: ** A hallmark feature where dilated tubules are filled with pink, PAS-positive casts (colloid-like casts) that microscopically resemble thyroid follicles.
*   **Glomeruli:** Initially spared, but late stages may show occasional [[glomerulosclerosis]] secondary to nephron loss, and marked periglomerular fibrosis.
*   **Pelvicalyceal System:** Fibrosis of the calyceal mucosa.
*   **Vessels:** Vascular changes similar to benign arteriosclerosis (e.g., thickened walls).

#### Clinical Features
Unlike the acute presentation of its counterpart, chronic pyelonephritis presents insidiously:
*   **Onset:** Insidious (silent) onset with a progressive, gradual decline in [[Renal Function Tests|renal function]] resulting in renal insufficiency and azotaemia.
*   **Presentation:** Often comes to clinical attention merely due to the discovery of [[Systemic hypertension|hypertension]].
*   **Urine Analysis:** [[Proteinuria]] is typically mild or altogether absent. 

#### Radiological Diagnosis
*   **[[Ultrasonography]]:** Used to determine the size of the kidney and reveal asymmetric contraction.
*   **Pyelogram:** Demonstrates the characteristic asymmetrical contraction, along with blunting and deformity of the pelvocalyceal system.

---

#### High-Yield Comparisons

##### Table 1: Acute vs. Chronic Pyelonephritis
| Feature | [[Acute Pyelonephritis]] | Chronic Pyelonephritis |
| :--- | :--- | :--- |
| **Onset & Symptoms** | Sudden onset with back pain, fever, and malaise | Insidious (silent) onset with progressive decline in renal function |
| **Microscopic Hallmark** | Neutrophilic infiltration | Dilated tubules filled with colloid-like casts (thyroidization) |

##### Table 2: Chronic Glomerulonephritis (CGN) vs. Chronic Pyelonephritis (CPN)
| Feature | Chronic Glomerulonephritis | Chronic Pyelonephritis |
| :--- | :--- | :--- |
| **Primary Disease Site** | Glomerular, cortical | Tubulointerstitial |
| **Distribution** | Diffuse | Patchy |
| **Kidney Involvement** | Symmetrical | Asymmetrical |
| **Cortical Scars** | Fine | Coarse |
| **Calyces** | Normal | Distorted |
| **Proteinuria** | Marked | Mild or absent |
| **Glomerulosclerosis** | > 50% of glomeruli | Occasional |
| **Interstitial & Periglomerular Fibrosis** | Mild | Marked |
| **Tubular Atrophy / Loss** | Mild | Marked |
| **Thyroidization**| Absent | Present |

---
**Mnemonic:** To remember the hallmark features of Chronic Pyelonephritis, think of **"THYROID"**:
*   **T**ubular atrophy
*   **H**ypertension is often the first sign
*   **Y**ields coarse, asymmetrical scars
*   **R**eflux or Obstruction (the two main pathogenesis mechanisms)
*   **O**ccasional glomerulosclerosis
*   **I**nsidious onset
*   **D**ilated tubules with colloid-like casts (Thyroidization)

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
