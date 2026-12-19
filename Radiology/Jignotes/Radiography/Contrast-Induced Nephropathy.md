---
status: pending
tags: []
subject: Radiology
topic: Radiography
up: 37
---

# Contrast-Induced Nephropathy

# Contrast-Induced Nephropathy (CIN)

## Definition & Diagnostic Criteria
Contrast-Induced Nephropathy (CIN) is a sudden, acute deterioration in renal function that follows the recent intravascular administration of iodinated contrast media, occurring in the absence of any other nephrotoxic events. 

Diagnostic criteria generally rely on the following threshold elevations in baseline serum creatinine within **48 to 72 hours (1-3 days)** of contrast administration:
*   An absolute increase of **0.5 mg/dL (44 micromol/L)** above baseline.
*   A relative increase of **>25%** to **50%** above baseline.

*Note: In most cases, patients are asymptomatic and the creatinine level naturally returns to baseline within 10 to 14 days*.

## Pathophysiology: The "Why"
The exact mechanism of CIN is multifactorial, but it fundamentally boils down to osmotic overload and ischemia. The core pathological mechanisms include:
1.  **Renal Vasoconstriction & Hypoperfusion:** High osmolality of contrast media triggers intense renal vasoconstriction mediated by endothelin and adenosine, leading to severe local ischemia.
2.  **Direct Cellular Toxicity:** Direct damage to the proximal convoluted tubules by the contrast agent itself.
3.  **Tubular Obstruction:** Cast formation within the tubules leads to intrarenal obstruction.
4.  **Oxidative Stress:** Free radical-mediated injury compromises the tubular cellular architecture.

## Clinical & Laboratory Markers
While serum creatinine is the traditional gold standard, it is a delayed marker. Understanding the progression of lab values is crucial for early detection:
*   **Serum Creatinine:** Peaks in **3 to 5 days** (can take 5 to 7 days in severe oliguric patients). 
*   **Estimated GFR (eGFR):** A drop below 60 mL/min is a highly sensitive functional indicator.
*   **Cystatin C:** Considered by some studies to be a more accurate and earlier marker of GFR changes than serum creatinine.
*   **Plasma Neutrophil Gelatinase-Associated Lipocalin (NGAL):** An emerging biomarker for acute tubular injury.

## Risk Factors
Understanding who is at risk is half the battle. Use this simple mnemonic to remember the high-risk profiles: **MADD CHART**.

*   **M**ultiple Myeloma *(especially with Bence Jones proteinuria)*
*   **A**nemia
*   **D**ehydration & Hypovolemia
*   **D**iabetes Mellitus *(diabetic nephropathy carries the greatest risk of irreversible renal deterioration)*
*   **C**hronic Kidney Disease (CKD) *(Pre-existing renal impairment is the **single most important** risk factor)*
*   **H**eart Failure (CHF) & Hypertension
*   **A**ge *(Elderly patients, particularly >70 years old)*
*   **R**enal-toxic drugs *(Concurrent use of NSAIDs and aminoglycosides)*
*   **T**oo much contrast *(Administration of high volumes or high-osmolality contrast media)*

## Prevention & Management Strategies
CIN is usually a self-limiting condition managed with supportive care, fluid regulation, and electrolyte balancing. However, proactive prevention is vastly superior to reactive management.

| Strategy Category | Recommendation / Clinical Rationale |
|---|---|
| **Intravenous Hydration** | **The single most effective preventative measure.**<br>Administer 0.9% Normal Saline at ~100 mL/hr, beginning 4-12 hours before and continuing 4-24 hours after the intravascular injection. |
| **Contrast Selection** | Opt for **Low Osmolar Contrast Media (LOCM)** or **Iso-Osmolar Contrast Media (IOCM)**.<br>Substituting extremely hypertonic High Osmolar Contrast Media (HOCM) significantly decreases osmotic overload on diseased kidneys. |
| **Pharmacotherapy** | **N-Acetyl Cysteine (NAC):** Dosed at 150 mg/kg IV pre-procedure and 50 mg/kg post-procedure (or 600 mg orally twice daily). *Clinical Caveat: Highly controversial; evidence suggests NAC might artificially lower serum creatinine without actually preventing the underlying renal tubular injury*.<br>**Other Supportive Agents:** Vitamin C (Ascorbic acid), Sodium Bicarbonate infusions, and Rosuvastatin. |
| **Strictly Not Recommended** | **Diuretics:** Mannitol and Furosemide show no benefit in CIN risk reduction and are contraindicated for prophylaxis.<br>**Hemodialysis:** Prophylactic hemodialysis does not reduce CIN incidence, although hemofiltration has shown some benefit. |

## The Metformin Dilemma
A vital clinical scenario you must watch out for involves diabetic patients managed with **Metformin**. 

*   **The Danger:** Metformin + Chronic Renal Insufficiency + IV Iodinated Contrast = **Lactic Acidosis**.
*   **The Protocol:** If a patient has pre-existing comorbidities or renal impairment, stop Metformin on the morning of the procedure and suspend it for **48 hours post-procedure**. You must check and verify normal renal function before restarting the medication to avoid life-threatening lactic acidosis.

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
