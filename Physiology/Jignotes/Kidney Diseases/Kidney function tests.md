---
status: pending
tags: []
subject: Physiology
topic: Kidney Diseases
up: 391
---

# Kidney function tests

### Classification of Kidney Function Tests (KFTs)

Kidney function tests are employed to accurately diagnose renal diseases, assess the severity of damage, judge prognosis, and evaluate therapy. They are broadly divided based on physiological principles and clinical utility.

#### 1. Physiological Classification
Physiologically, these tests evaluate the two principal mechanisms of urine formation: glomerular ultrafiltration and [[tubular reabsorption]]/secretion.

| Test Category | Specific Tests Included |
| :--- | :--- |
| **Glomerular Function Tests** | Blood urea determination, Blood creatinine estimation, Inulin clearance test, Creatinine clearance test, Urea clearance test, PAH clearance test, Estimation of proteins in the urine |
| **Tubular Function Tests** | Urine concentration test, Urine dilution test, Detection of uric acid excretion, Test for acidification of urine, Test for alkalinisation of urine, Test for amino acids in urine |

#### 2. Clinical Classification
In the clinical setting, investigations are grouped into four major tiers to systematically evaluate a patient's kidney status.

*   **Routine tests:** Complete urine analysis (physical and biochemical characteristics), measurement of Blood Urea Nitrogen (BUN), and measurement of serum electrolytes.
*   **Tests for further assessments:** Clearance tests, determination of urine and plasma osmolality, and concentration/dilution tests.
*   **Specific tests:** Tests assessing renal acidification, renal handling of sodium, measurement of renal plasma flow, and excretion of exogenous compounds (e.g., PSP test).
*   **Special tests:** Ultrasonography, CT scan, MRI, and renal biopsy.

> **Mnemonic:** To remember the clinical classification tiers, use **R-F-S-S** (Like a radio signal): **R**outine, **F**urther, **S**pecific, **S**pecial.

---

### Routine Urine Analysis

Urine analysis is a fundamental, inexpensive, and fast (usually <5 minutes) tool performed routinely in clinical laboratories. It evaluates physical and biochemical characteristics of urine.

*   **Physical Characteristics:** Volume, color, odor, specific gravity, and osmolality.
*   **Biochemical Characteristics:** Tested via dipstick reagent strips. Detects pH, bilirubin, blood, glucose, ketones, and protein.
*   **[[Proteinuria]]:** It is normal to find *trace* amounts of protein in the urine, derived from filtration escaping proximal tubule reabsorption or from the secretion of Tamm-Horsfall glycoprotein by the thick ascending limb of Henle's loop. Greater than trace amounts is highly indicative of renal disease. 
*   **Other Abnormalities:** [[Glycosuria]] (glucose in urine), Bence-Jones proteinuria, and microalbuminuria.

---

### Glomerular Function Tests & Clearance

Tests assessing the Glomerular Filtration Rate (GFR) provide the most useful index for determining the severity of renal disease. 

#### The Concept of Clearance
[[Clearance]] is defined as the quantity of blood or plasma completely cleared of a substance per unit of time (expressed in ml/min). It assesses the amount of plasma that passes through the glomeruli per minute with the complete removal of a given substance.

#### Common Glomerular Markers
1.  **Inulin clearance test:** Inulin is freely filtered and neither reabsorbed nor secreted. It represents the gold standard for exact GFR measurement.
2.  **Creatinine clearance test:** Creatinine is an endogenous byproduct of muscle metabolism used as the most standard clinical marker to estimate GFR.
3.  **Plasma concentration of creatinine (PCr):** PCr is inversely related to GFR. 
    *   *Clinical Note:* A 50% loss of functioning nephrons reduces GFR by only about 25% due to compensation by remaining nephrons. GFR must decline substantially (almost 20%) before an increase in PCr is readily detected in clinical settings. 
    *   *eGFR (Estimated GFR):* Clinically, eGFR calculation incorporates PCr alongside age, sex, body size, and race.
4.  **Blood Urea Nitrogen (BUN):** Blood urea concentration is a good index of renal function. However, estimating urinary urea alone is non-specific because increased protein intake independently increases urea in the urine.

> [!warning] Diagram Alert
> Graph showing the inverse relationship between Glomerular Filtration Rate (GFR) on the x-axis and Plasma Creatinine concentration (PCr) on the y-axis, demonstrating how GFR must significantly drop before PCr visibly rises

---

### Tubular Function Tests

These tests evaluate the nephron's ability to selectively reabsorb or secrete water and solutes, heavily focusing on the distal segments (like the [[loop of Henle]], [[distal convoluted tubule]], and [[collecting duct]]).

#### 1. Urine Concentration and Dilution Tests
These evaluate the kidney's ability to maintain body fluid osmolality.
*   **Urine concentration test:** Assesses the capacity to excrete hypertonic urine in response to water deprivation or the administration of exogenous antidiuretic hormone (ADH test).
*   **Urine dilution test:** Assesses the capacity to excrete hypotonic urine (free water clearance or osmolal clearance) following a water load.

#### 2. Renal Acidification Tests
Evaluates the kidney's ability to excrete an acid load and maintain acid-base balance. 
*   Assessments involve checking the pH of the urine and tracking the excretion of ammonium and titratable acids. Impairments here point toward conditions like renal tubular acidosis.

#### 3. Handling of Specific Solutes
*   **Fanconi syndrome:** A severe impairment of proximal tubule function where the reabsorption of bicarbonate, amino acids, glucose, and low-molecular-weight proteins is defective, leading to their subsequent loss in the urine.
*   **Exogenous Compounds:** The Phenolsulfonphthalein test (PSP test) evaluates specific tubular secretion capabilities.

Better answer at: [[Renal Function Tests]]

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
