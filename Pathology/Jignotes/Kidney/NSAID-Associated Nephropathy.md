---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 705
---

# NSAID-Associated Nephropathy

NSAID-Associated Nephropathy (also overlapping with Analgesic Nephropathy) encompasses a spectrum of kidney diseases resulting from the adverse effects of NSAIDs (NSAIDs) and other common analgesics on the renal parenchyma. Toxic injury to the kidney from these agents primarily targets the renal tubules and the interstitium, eventually leading to varying degrees of renal impairment.

### Etiology
*   **Implicated Drugs:** High doses or chronic abuse of NSAIDs, phenacetin, [[aspirin]], and [[acetaminophen]].
*   **Mechanism of Chronicity:** Some toxic substances, including these analgesics, induce slow and progressive tubular injury, which can ultimately culminate in [[chronic renal failure]] (CRF).

---

### Major Clinicopathological Manifestations

NSAID exposure can lead to several distinct clinical and pathological syndromes in the kidney:

#### 1. Acute Interstitial Nephritis / Acute Renal Failure
*   **Pathogenesis:** A hypersensitivity or toxic reaction to the drug leading to acute intrarenal azotemia.
*   **Clinical Presentation:** Typically presents days to weeks after starting the offending drug. Symptoms include:
    *   Oliguria
    *   [[Fever]]
    *   Rash
*   **Laboratory Findings:** [[Eosinophil Structure and Function|Eosinophils]] may be characteristically seen in the urine.
*   **Prognosis:** The condition generally resolves with the prompt cessation of the offending drug. However, if unrecognized, it may progress to [[NSAID-Associated Nephropathy#Renal Papillary Necrosis|renal papillary necrosis]].

#### 2. Renal Papillary Necrosis (Necrotizing Papillitis)
*   **Pathogenesis:** A severe complication commonly seen in chronic analgesic abuse nephropathy. It occurs due to the concentration of the drug in the renal medulla, leading to toxic and ischemic damage to the renal papillae. It may affect one or both kidneys.
*   **Clinical Presentation:** Patients typically present with gross hematuria and flank pain.

#### 3. Membranous Nephropathy
*   **Pathogenesis:** NSAIDs (along with other drugs like penicillamine) are known secondary causes of [[membranous nephropathy]], a common cause of [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] in adults.
*   **Mechanism:** Driven by immune complex deposition rather than direct tubular toxicity.

> [!warning] Diagram Alert
> flowchart showing the progression of NSAID-induced kidney injury from acute tubulointerstitial nephritis to renal papillary necrosis and chronic renal failure

---

### Morphologic Features

#### Renal Papillary Necrosis
| **Feature** | **Description** |
| :--- | :--- |
| **Gross Appearance** | The necrotic papillae appear as yellow to grey-white, sharply defined areas. They characteristically have a congested border and closely resemble an [[infarction]]. The renal pelvis may be dilated. |
| **Microscopic Appearance**| The necrotic area demonstrates classical coagulative necrosis, identical to what is seen in [[renal infarcts]]. The dead tissue is sharply separated from the surrounding viable tissue by a dense zone of polymorphs. |

#### Membranous Nephropathy (NSAID-induced)
| **Feature** | **Description** |
| :--- | :--- |
| **Light Microscopy (H&E)** | Shows a characteristically thick glomerular basement membrane (GBM). |
| **Electron Microscopy (EM)**| Reveals characteristic subepithelial immune complex deposits with a classic "spike and dome" appearance. |

---

### High-Yield Mnemonic

**Mnemonic to remember the major causes of Renal Papillary Necrosis:**
**SODA**
*   **S** - Sickle cell trait or [[sickle cell disease]]
*   **O** - Obstructive pyelonephritis (Severe [[acute pyelonephritis]])
*   **D** - [[Diabetes mellitus]]
*   **A** - Analgesic abuse (chronic use of phenacetin, aspirin, or NSAIDs)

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
