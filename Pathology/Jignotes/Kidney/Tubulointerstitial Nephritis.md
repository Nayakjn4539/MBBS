---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 700
---

# Tubulointerstitial Nephritis

### Definition and Overview
Tubulointerstitial nephritis (TIN) is defined as the inflammatory involvement of the renal tubules and the renal interstitium, with a characteristic initial sparing of the glomeruli (which may only become involved in the very late, end-stages of the disease). 

### Classification and Aetiology
TIN encompasses a heterogeneous group of disorders and is primarily divided into two main components:
1.  **[[Pyelonephritis]]:** Predominantly caused by bacterial infections affecting the renal pelvis and renal parenchyma.
2.  **[[Glomerulonephritis#Interstitial Nephritis|Interstitial nephritis]]:** Typically non-infectious, predominantly triggered by drugs or toxins.

The aetiology of tubulointerstitial diseases can be categorized into four major groups:
*   **Infectious causes:** Recurrent or chronic bacterial infections (e.g., [[chronic pyelonephritis]]) cause progressive damage to nephrons.
*   **Toxic causes:** Prolonged exposure to high doses of analgesics (like phenacetin, [[aspirin]], and [[acetaminophen]]) leads to chronic analgesic nephritis. Other nephrotoxic heavy metals include [[lead]], [[cadmium]], and uranium.
*   **Obstructive causes:** Chronic back-pressure due to obstructions from renal stones, blood clots, tumours, urethral strictures, or an enlarged prostate.
*   **Vascular causes:** Conditions like long-standing primary hypertension lead to [[nephrosclerosis]], causing ischaemia and renal tissue necrosis.

### Acute Drug-Induced Interstitial Nephritis
This is a prominent and classic form of non-bacterial TIN that typically results in [[acute renal failure]] (specifically intrarenal azotemia). 

**Key Triggers:**
*   [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]]
*   NSAIDs
*   Diuretics

**Clinical Presentation & Diagnosis:**
*   Patients typically present days to weeks after initiating the offending drug.
*   *Classic Presentation:* Oliguria, [[fever]], and a skin rash.
*   *Urine Analysis:* The hallmark laboratory finding is the presence of [[Neutrophil Structure and Function|eosinophils]] within the urinary sediment (eosinophiluria).

> **Mnemonic:** To remember the presentation of Acute Drug-Induced Interstitial Nephritis, think **PROFE**:
> **P**enicillins/Pills (NSAIDs/Diuretics)
> **R**ash
> **O**liguria
> **F**ever
> **E**osinophils in urine

**Prognosis and Complications:**
*   The condition usually resolves completely upon the prompt cessation of the inciting drug.
*   If unchecked, it can progress to severe complications, notably [[NSAID-Associated Nephropathy#Renal Papillary Necrosis|renal papillary necrosis]].

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of acute drug-induced interstitial nephritis, from drug ingestion to hapten-mediated immune response, recruitment of eosinophils, leading to tubular injury and acute renal failure

### Renal Papillary Necrosis
Renal papillary necrosis is a catastrophic complication of severe tubulointerstitial damage characterized by the localized coagulative necrosis of the renal papillae. 

**Clinical Presentation:** 
Classically presents with episodes of gross hematuria and severe flank pain.

> **Mnemonic:** Causes of Renal Papillary Necrosis - **SAD P**apilla
> **S**ickle cell trait or disease
> **A**nalgesic abuse (chronic)
> **D**iabetes mellitus
> **P**yelonephritis (severe, acute)

### Pyelonephritis (Acute vs. Chronic)
Pyelonephritis represents the infectious arm of tubulointerstitial nephritis, commonly stemming from ascending bacterial infections from the lower [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]]. 
*   **[[Acute pyelonephritis]]:** Presents abruptly with back pain, fever, and malaise. 
*   **Chronic pyelonephritis (CPN):** Features an insidious (silent) onset characterized by a progressive decline in [[Renal Function Tests|renal function]] and coarse asymmetric cortical scarring. A hallmark histological finding in CPN is **thyroidization** of the kidney, wherein dilated renal tubules are filled with densely eosinophilic, colloid-like casts mimicking thyroid follicles.

**Contrasting Features of Acute and Chronic Pyelonephritis**

| Feature | Acute Pyelonephritis | Chronic Pyelonephritis |
| :--- | :--- | :--- |
| **Onset** | Sudden onset | Insidious (silent) onset |
| **Clinical Presentation** | Back pain, fever, and malaise | Progressive decline in renal function |
| **Histological Hallmark** | Neutrophilic exudates | Thyroidization (dilated tubules with colloid-like casts) |

*Table 1: Key differences in the clinical and morphological presentation of acute versus chronic pyelonephritis based on pathological findings.*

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
