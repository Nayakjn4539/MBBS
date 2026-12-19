---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 202
---

# DTPA Scan

# DTPA Scan (Diethylene Triamine Penta-Acetic Acid)

**Fundamental Principle:** DTPA is a radiopharmaceutical that is **excreted exclusively by glomerular filtration**. Because it is neither secreted nor reabsorbed by the renal tubules, it acts as the perfect nuclear medicine agent to accurately measure the **Glomerular Filtration Rate (GFR)**. 

**High-Yield Mnemonic for Renal Nuclear Tracers:**
*   **DTPA:** **D**oes **T**he **P**ure **A**rterial-filtration (GFR estimation).
*   **MAG3:** **M**easure **A**ll **G**oing through (Tubular secretion + partial filtration).
*   **DMSA:** **D**elineating **M**orphology & **S**tatic **A**natomy (Cortical scarring).

## 1. Renal Applications of Tc-99m DTPA

### A. Estimation of Glomerular Filtration Rate (GFR)
*   **The Mechanism:** Tc-99m DTPA is injected intravenously. Because it distributes uniformly in the extracellular fluid and is cleared solely by the glomerulus, the rate at which radioactivity falls in the blood is directly proportional to the GFR.
*   **The Method:** GFR can be estimated continuously via dynamic gamma camera imaging, or by taking serial blood samples at timed intervals after injection to measure clearance. 

### B. Captopril-DTPA Scan for Renal Artery Stenosis (RAS)
The Captopril-enhanced DTPA scan is the functional test of choice to determine if Renal Artery Stenosis is hemodynamically significant.
*   **The Pathophysiology:** In RAS, decreased arterial pressure reaches the glomerulus. To maintain adequate GFR, the kidney releases Renin, converting to Angiotensin II, which strictly **constricts the efferent arteriole**. This creates a compensatory back-pressure within the glomerulus.
*   **The Procedure:**
    1.  **Baseline Scan:** A standard Tc-99m DTPA scan is performed to determine the baseline GFR.
    2.  **Intervention:** The patient is administered **Captopril**, an ACE inhibitor.
    3.  **Post-Captopril Scan:** Captopril blocks Angiotensin II, causing the efferent arteriole to dilate. In a normal kidney, this is well-tolerated. In a kidney with RAS, dilating the efferent arteriole destroys the compensatory back-pressure, causing a **massive drop in GFR**.
    4.  **Radiological Findings:** The post-Captopril scan will reveal a delayed time to peak (Tmax) and a flattened or falling excretion phase in the affected kidney.

### C. Renal Transplant Evaluation
*   **The Goal:** DTPA is exceptionally useful in evaluating acute oliguria or anuria in the immediate post-operative period following a renal transplant.
*   **Transplant Perfusion Index:** A fast bolus injection of DTPA allows dynamic visualization of the iliac artery and the transplanted kidney. By comparing the flow in the renal parenchyma to the flow in the adjacent iliac artery, a Perfusion Index is calculated. An index greater than 50% usually indicates good graft function.
*   **Acute Tubular Necrosis (ATN) vs. Rejection:** 
    *   *ATN:* Perfusion to the graft is maintained, but the excretion phase is flat (tracer accumulates but does not drain).
    *   *Severe Rejection / Renal Vein Thrombosis:* Perfusion is severely impaired or completely absent (seen as a photon-deficient area).

## 2. Non-Renal Applications of DTPA

While famous for renal functional imaging, DTPA tagged to different isotopes or administered via different routes has unique applications across multiple systems.

*   **Lung Ventilation Scan (Tc-99m DTPA Aerosol):** Utilized in V/Q (Ventilation/Perfusion) scans for diagnosing Pulmonary Embolism. The patient inhales the aerosolized tracer, which distributes in proportion to regional airway ventilation. It is also used to assess **alveolar capillary permeability**, where clearance rates rapidly increase in acute lung injuries like ARDS.
*   **Cerebrospinal Fluid (CSF) Dynamics (In-111 DTPA):** Used in **Radionuclide Cisternography**. The tracer is injected intrathecally via lumbar puncture to track CSF flow.
    *   *Exam Classic:* This is heavily tested for diagnosing **Normal Pressure Hydrocephalus (NPH)**. In NPH, the scan shows failure of the tracer to reach the cerebral convexities at 24-48 hours, along with abnormal reflux into the lateral ventricles.
*   **Gastric Emptying Study (Tc-99m DTPA Liquid):** DTPA is used as a specific marker for the **liquid phase** of gastric emptying (often mixed into orange juice), while a different solid isotope (like Tc-99m sulfur colloid in scrambled eggs) tracks the solid phase.

## 3. Procedure and Isotope Kinetics

*   **Patient Preparation:** Since mild degrees of urinary obstruction can be masked by a slow urine flow rate, it is crucial that the patient is **well-hydrated** (e.g., drinking 300-500 mL of clear fluids 30 minutes before the study).
*   **Dosage Parameters:** The adult dose is typically around 300 MBq for standard excretion studies, pushed up to 800 MBq if detailed perfusion imaging is required.
*   **DTPA vs. MAG3 Realities:** 
    *   *Advantages:* DTPA is less costly, quicker, and easier to prepare than MAG3. This makes it highly accessible for emergency transplant evaluations.
    *   *Disadvantages:* Because it relies strictly on filtration, excretion is slower than MAG3 (which utilizes active tubular secretion). It also requires a higher radiation dose to obtain diagnostic images, and provides inherently poorer count statistics (lower image quality) compared to MAG3.

## 4. High-Yield Comparison of Renal Scans

| Feature | Tc-99m DTPA | Tc-99m MAG3 | Tc-99m DMSA |
| --- | --- | --- | --- |
| **Primary Use** | Estimating GFR, Renal Transplant perfusion, RAS screening. | Dynamic renal function, clearance, Obstructive uropathy. | Static anatomical imaging, Cortical scarring, Ectopic kidneys. |
| **Mechanism of Excretion** | **100% Glomerular Filtration** <br> (No tubular secretion). | **Tubular Secretion** <br> (Primarily, with partial filtration). | **Tubular Binding** <br> (Extracted and bound to proximal convoluted tubules). |
| **Kinetics** | Fast clearance, but slower than MAG3. | Very rapid clearance <br> (Yields superior image quality). | Slow processing. Peaks at 2-4 hours, remains trapped in the cortex. |
| **Clinical Advantage** | Acts as the truest measurement of patient GFR. | Agent of choice for patients with renal failure or obstruction due to high extraction. | Unmatched high resolution for finding cortical defects and acute pyelonephritis. |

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
