---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 361
---

# Imaging of urinary tract

### Urinary Tract Imaging Modalities

Imaging of the urinary tract is a critical component in diagnosing and managing pediatric kidney disorders and congenital anomalies of the kidney and urinary tract (CAKUT). The choice of imaging depends on the specific clinical indication, emphasizing the principle of maximizing diagnostic yield while minimizing radiation exposure.

#### 1. [[Ultrasonography]] (USG)
Ultrasonography is the key first-line, non-invasive investigation for any suspected disorder of the renal tract. 
*   **Indications:** Antenatal screening for fetal anomalies, evaluation of [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTI), abdominal masses, and [[acute kidney injury]].
*   **Diagnostic Utility:** 
    *   Demonstrates renal size, renal parenchymal echogenicity, and loss of corticomedullary differentiation.
    *   Detects anatomical abnormalities such as hydronephrosis, multicystic dysplastic kidney, [[renal cysts]], and renal calculi.
    *   Serial measurements are used to monitor renal growth and track the progression or resolution of pelvicalyceal dilatation.
*   **Doppler flow studies:** Used concurrently to detect vascular abnormalities, renal vein thrombosis, renovascular stenosis, and the nutcracker phenomenon.

#### 2. Micturating Cystourethrogram (MCUG / MCU)
A radiocontrast study that involves urethral catheterization and serial radiographs taken as the child voids urine. 
*   **Indications:** Essential for diagnosing and grading [[vesicoureteric reflux]] (VUR) and evaluating lower urinary tract anatomy.
*   **Diagnostic Utility:**
    *   Gold standard for detecting posterior urethral valves in boys (shows dilated posterior urethra and abrupt caliber change).
    *   Identifies neurogenic bladder (elongated pine cone appearance, trabeculations), bladder diverticula, and ureteroceles.
*   **Important Considerations:** The procedure is invasive and distressing to children. Antibiotic prophylaxis is required following the procedure to prevent ascending urinary tract infection.

#### 3. [[Radionuclide Imaging]] (Nuclear Scans)
These procedures are highly sensitive, non-invasive, and expose patients to less radiation compared to traditional radiocontrast studies. 

*   **DMSA scan (Dimercaptosuccinic acid):**
    *   A static radionucleotide scan where the isotope concentrates in the renal cortex.
    *   **Gold Standard** for detecting renal cortical scarring and evaluating the split/divided [[Renal Function Tests|renal function]] (normal contribution is 45-55% per kidney).
    *   Should be performed 4 to 6 months after an acute episode of [[pyelonephritis]] to differentiate permanent renal scars from reversible acute inflammation.
*   **DTPA scan (Diethylenetriaminepentaacetic acid):**
    *   A dynamic renogram freely filtered by the glomeruli without tubular reabsorption.
    *   Used to evaluate renal perfusion, glomerular filtration rate (GFR), and urinary drainage.
    *   **Frusemide washout test:** Helps differentiate true mechanical obstruction (e.g., pelviureteric junction obstruction) from non-obstructive urinary stasis.
*   **MAG3 scan (Mercaptoacetyltriglycine):**
    *   A versatile dynamic renogram that provides excellent information on both renal structure and function. 
    *   Highly useful to differentiate reflux from obstruction, determine the anatomical site of obstruction, and follow up vesicoureteric reflux.

#### 4. Plain Radiograph of Abdomen (X-ray KUB)
*   **Indications:** Detects radio-opaque renal calculi (calcium stones), [[nephrocalcinosis]], and underlying bony abnormalities such as spina bifida occulta or sacral anomalies.
*   Also useful in confirming fecal loading or constipation in children with bladder bowel dysfunction.

#### 5. Intravenous Urogram (IVU / IVP)
*   Largely replaced by ultrasonography and radionuclide renography due to radiation and contrast risks.
*   **Current Utility:** Indicated primarily for precise anatomical delineation of complex anomalies such as a duplex collecting system, horseshoe kidney, or ectopic ureter.

#### 6. Advanced Cross-Sectional Imaging
*   **[[Computed Tomographyscan|Computed Tomography]] (CT):** High-resolution non-contrast CT is highly sensitive for detecting minute urinary tract calculi. CT is also used for complex renal trauma. Use is limited due to high ionizing radiation exposure.
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) / Magnetic Resonance Urography:** Avoids ionizing radiation. Used for accurate calculation of total kidney volume in [[autosomal dominant polycystic kidney disease]] (ADPKD) and precise anatomical mapping prior to complex urological surgeries.

---

### Easy to Remember Mnemonics for Nuclear Scans

*   **DMSA**: **D**etects **M**orphology & **S**carring **A**ccurately (Static scan; look for scars and split function).
*   **DTPA**: **D**ynamic **T**est for **P**elviureteric **A**ssessment (Dynamic scan; uses frusemide to check for obstruction and measures GFR).

> [!warning] Diagram Alert
> flowchart showing the stepwise choice of imaging modalities for pediatric urinary tract infections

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
