---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 201
---

# DMSA Scan

# Technetium-99m DMSA Scan (Dimercaptosuccinic Acid)

## Basic Principles and Pharmacokinetics
*   **Radiopharmaceutical:** Technetium-99m-2,3-dimercaptosuccinic acid (99mTc-DMSA).
*   **Target Tissue & Mechanism of Uptake:** DMSA is extracted by and firmly bound within the parenchymal cells of the **proximal convoluted tubules** in the renal cortex. Because it becomes fixed in the tissue rather than flowing rapidly through the collecting system, it is the premier agent for **static, structural, and anatomical evaluation** of the kidneys.
*   **Kinetics and Excretion:** The extraction efficiency of DMSA is relatively low. It takes approximately 3 hours for about 50% of the injected tracer to become localized in the renal cortex, while the remaining 50% is excreted unchanged in the urine. 
*   **Impact of Renal Failure:** In patients with impaired renal function, there is decreased renal uptake of the tracer. Consequently, more activity accumulates in the liver and undergoes appreciable biliary excretion. 
*   **Patient Preparation:** Unlike dynamic renography (which requires high urine flow), the state of patient hydration has little influence on DMSA kinetics, so **no specific patient preparation is needed**.

## Clinical Indications
*   **Detection of Renal Scarring:** DMSA is the gold standard and agent of choice for evaluating permanent renal cortical scarring, typically seen as a sequela of vesicoureteric reflux (reflux nephropathy) or recurrent urinary tract infections. 
*   **Differential (Split) Renal Function:** Provides the most accurate non-invasive estimation of the distribution of functional tissue between the two kidneys. This is possible because of the tracer's high kidney-to-background ratio and stable kinetics. 
*   **Evaluation of Congenital Anomalies:** 
    *   *Horseshoe Kidneys:* Excellent for proving the presence of functioning bridging renal tissue (the isthmus) crossing the midline.
    *   *Ectopic Kidneys:* Helps locate and assess the function of pelvic kidneys.
    *   *Agenesis vs. Dysplasia:* Can confirm total absence of function in a multicystic dysplastic kidney, differentiating it from forms of cystic disease that preserve some renal parenchyma.
*   **Assessment of Duplex Collecting Systems:** Establishes the exact functional contribution of the upper versus lower moieties. This is vital when planning surgery, as the upper pole is often damaged by obstruction (e.g., ureterocele), and the lower pole is often damaged by reflux.
*   **Pseudotumor vs. True Mass:** Easily differentiates an anatomical variant like a prominent column of Bertin (pseudotumor) from a true neoplasm.
*   **Preoperative Surgical Planning:** Determines residual functional tissue in patients with bilateral renal tumors, helping surgeons decide if a conservative approach (partial nephrectomy) is viable over a radical nephrectomy.

> **Mnemonic for DMSA Indications: D M S A**
> *   **D**ifferential function (Split renal function)
> *   **M**alformations (Horseshoe, ectopic, agenesis) & Masses (Pseudotumor vs true mass)
> *   **S**carring (Reflux nephropathy, Pyelonephritis)
> *   **A**natomy (Static structural imaging)

## Procedure and Image Acquisition
*   **Dosing:** The typical adult activity is 80 MBq, which must be scaled down for children based on body surface area. Adverse reactions are exceedingly rare.
*   **Timing of Imaging:**
    *   Because the concentration of DMSA in the renal parenchyma slowly increases while blood and extracellular fluid levels decline, imaging must be delayed to achieve the maximum kidney-to-background ratio.
    *   Images are optimally acquired **2 to 4 hours** post-injection (typically 2-3 hours in children, and 3-4 hours in adults).
    *   *Timing relative to Infection:* If the clinical goal is to diagnose *acute* focal pyelonephritis (acute lobar nephronia), imaging is performed at the time of the infection. However, if the goal is to detect *permanent scarring*, the scan must be delayed for **at least 3 to 6 months** after the acute infective episode. This allows time for the acute tissue edema and temporary ischemia to resolve, ensuring that any persistent defect is truly a permanent fibrotic scar.
*   **Projections and Views:**
    *   Standard views include posterior and posterior oblique projections.
    *   *Geometric Mean:* If there is marked renal asymmetry (e.g., an ectopic pelvic kidney, transplant kidney, or horseshoe kidney), an **anterior view** is absolutely mandatory. A kidney in the pelvis sits much further anteriorly than a normal retroperitoneal kidney. Relying only on a posterior view would falsely underestimate the function of the ectopic kidney due to soft-tissue attenuation. Calculating the geometric mean (the square root of the product of the anterior and posterior counts) corrects for this depth variation.

## Image Interpretation: Normal vs. Pathology
*   **Normal Scan:** Shows beautifully defined demarcation of the renal cortex and medulla, outlining the normal size, shape, and location of both kidneys.
*   **Renal Scarring:** Appears as a photon-deficient wedge, indentation, or discontinuity in the cortical contour, characteristically associated with volume loss and cortical thinning.
*   **Acute Infection (Pyelonephritis / Lobar Nephronia):** Presents as an area of diminished tracer uptake (often a subsegmental wedge) but with preservation of the normal renal outline, meaning there is no volume loss at this acute stage.
*   **True Mass Lesions (Cysts, Tumors, Abscesses):** True masses destroy or displace normal functioning tubular cells. Because they cannot extract DMSA, they appear as distinct **cold (photon-deficient) defects** against the background of normal cortex.
*   **Pseudotumors (e.g., Prominent Column/Septum of Bertin):** A hypertrophied column of Bertin is just an infolding of normal functional renal cortex. Therefore, it will accumulate DMSA normally or even in excess, appearing "hot" or isointense, which definitively rules out a malignancy.

## Comparison of Renal Radionuclide Scans

| Agent | Target & Mechanism | Primary Clinical Utility |
| --- | --- | --- |
| **Tc-99m DMSA** | Proximal convoluted tubules (Bound statically) <br> • ~50% fixed in renal cortex | • **Static / Structural anatomical evaluation** <br> • Evaluation of **Renal cortical scarring** <br> • **Split/Differential renal function** <br> • Evaluation of Congenital anomalies |
| **Tc-99m DTPA** | Glomerulus (Filtered only) <br> • Not secreted or reabsorbed | • **GFR estimation** <br> • Dynamic renal clearance <br> • Renovascular hypertension (via Captopril scan) |
| **Tc-99m MAG3** | Proximal tubules (Highly Secreted) > Glomerulus (Filtered) | • **Dynamic renal function / Clearance** <br> • Evaluation of **Obstructive uropathy** (via Diuretic renogram) <br> • Renal transplant evaluation |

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
