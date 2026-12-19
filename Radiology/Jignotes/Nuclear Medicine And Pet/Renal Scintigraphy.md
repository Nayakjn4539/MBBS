---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 200
---

# Renal Scintigraphy

**Renal scintigraphy** is a highly sensitive functional imaging modality that evaluates renal perfusion, parenchymal function, and excretion using specific technetium-99m (Tc-99m) labeled radiopharmaceuticals. 

## Radiopharmaceuticals in Renal Imaging

*Mnemonic to remember the agents:*
*   **DMSA:** **D**oes **M**easure **S**cars & **A**natomy
*   **DTPA:** **D**ictates **T**he **P**ure **A**ssessment (of GFR)
*   **MAG3:** **M**easures **A**ll **G**oing **3** (Through) Tubules

| Radiopharmaceutical | Mechanism of Clearance | Clinical Utility & Explanations |
| --- | --- | --- |
| **Tc-99m DMSA** (Dimercaptosuccinic acid) | Extracted and bound within parenchymal cells of the proximal convoluted tubule. <br><br> <ul><li>Low extraction efficiency; takes 2-4 hours to accumulate in the cortex.</li></ul> | <ul><li>**Anatomical & Static Imaging:** Scars, ectopic kidneys, and renal agenesis.</li><li>**Split/Divided Renal Function:** Most accurate non-invasive method for functional distribution.</li></ul> |
| **Tc-99m DTPA** (Diethylene triamine penta-acetic acid) | Excreted exclusively by **glomerular filtration**. | <ul><li>**Functional & Dynamic Imaging:** Ideal for calculating Glomerular Filtration Rate (GFR).</li><li>Slower excretion than MAG3 and requires larger activity doses.</li></ul> |
| **Tc-99m MAG3** (Mercaptoacetyltriglycine) | Excreted predominantly by **tubular secretion** along with some glomerular filtration. | <ul><li>**Dynamic & Functional Imaging:** Best for effective renal plasma flow (ERPF) and renal clearance.</li><li>Faster excretion, lower radiation dose, and superior image quality compared to historical agents like Iodine-131 OIH.</li></ul> |

## Static Renal Imaging: DMSA Scan
The DMSA scan focuses on **structure and relative parenchymal function** rather than dynamic urinary flow.

*   **Timing:** Images are optimally acquired 2 to 4 hours post-injection, as background extracellular fluid levels decline while parenchymal concentration peaks.
*   **Renal Scarring Evaluation:** Pathologies like acute pyelonephritis (lobar nephronia), cysts, and tumors appear as photopenic (cold/photon-deficient) defects.
    *   *Crucial Clinical Point:* DMSA cannot differentiate between acute infection and permanent scarring during an active episode. To evaluate for permanent scars, imaging must be delayed for at least 3 to 6 months post-infection.
*   **Congenital Anomalies:** Excellent for evaluating Horseshoe kidney (demonstrates functioning tissue at the lower pole bridge) and Pelvic/Ectopic kidneys.

## Dynamic Renal Imaging: Renogram Curve Analysis
Dynamic imaging (using DTPA or MAG3) measures the continuous transit of the radiotracer from the bloodstream, into the kidney, and out through the ureters.

**Phases of the Normal Renogram Curve:**
1.  **Perfusion/Vascular Phase (Initial steep rise):** Represents the delivery of the tracer to the renal arteries. Steeper slopes indicate robust perfusion.
2.  **Cortical/Uptake Phase:** The peak of the curve (*Tmax*) represents maximum tracer accumulation. 
3.  **Excretion/Clearance Phase:** A rapid decline as the tracer washes out from the renal tubules and pelvis into the bladder.

## Specialized Dynamic Scans

### 1. Diuresis Renography (Lasix/Furosemide Scan)
**Purpose:** To differentiate a mechanically obstructed kidney from a non-obstructed, baggy/dilated renal pelvis (reservoir effect).

*   **Mechanism:** Furosemide (a loop diuretic) is administered to forcefully wash out stagnant urine.
    *   *F+20 Protocol:* Diuretic is given 20 minutes *after* the radiotracer to test the response of a filled pelvis.
    *   *F-15 Protocol:* Diuretic is given 15 minutes *before* the radiotracer to ensure maximal diuresis at the start (often considered more decisive for minor obstructions).
*   **Interpretation:**
    *   *Normal/Non-obstructed:* Renal activity drops by >50% within 20 minutes of Lasix injection (rapid washout).
    *   *True Obstruction:* The curve remains flat or continues to rise post-Lasix, as resistance to flow cannot be overcome.
    *   *Homsy's Sign:* A delayed double-peak where activity falls initially but rises again, suggestive of low-grade or intermittent obstruction.

### 2. Captopril Scintigraphy
**Purpose:** Highly specific screening test for Renovascular Hypertension caused by Renal Artery Stenosis (RAS).

*   **Pathophysiology:** In RAS, decreased afferent blood flow causes the kidney to rely on Angiotensin II-mediated *efferent arteriolar vasoconstriction* to maintain adequate GFR.
*   **Mechanism:** Captopril (an ACE inhibitor) blocks Angiotensin II, reversing the protective efferent constriction. This abruptly drops the filtration pressure exclusively in the affected kidney.
*   **Interpretation:**
    *   After Captopril administration, the affected kidney shows diminished uptake, a significantly delayed Tmax (>11 minutes), and a flattened or continuously rising excretion curve due to prolonged parenchymal transit time.
    *   *Caution:* Patients must hold baseline ACE inhibitors and diuretics prior to the study and stay well-hydrated to avoid systemic hypotension.

### 3. Indirect Radionuclide Cystography
**Purpose:** Evaluation of Vesicoureteric Reflux (VUR), especially useful in pediatric follow-ups to monitor treatment response.
*   **Mechanism:** Completely avoids urethral catheterization. Conducted at the end of a MAG3 dynamic study when the radiotracer has pooled in the full bladder. The patient is imaged dynamically while actively voiding.
*   **Interpretation:** Reflux is definitively confirmed if kidney/ureter counts transiently *increase* (spike) during micturition due to retrograde flow.

### 4. Acute Renal Failure & Transplantation
*   **Acute Tubular Necrosis (ATN) vs. Rejection:** ATN is common post-operatively in renal transplants. In ATN, renal perfusion remains relatively well-maintained (sharp initial peak), but excretion is virtually absent. This results in a *persistent nephrogram* with a flat excretion curve. In contrast, severe acute rejection often shows severely diminished initial perfusion.
*   **Transplant Perfusion Index:** Calculated by comparing the blood flow in the renal parenchyma to the adjacent iliac artery flow during the first pass of the tracer. A perfusion index >50% is generally associated with good graft function.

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
