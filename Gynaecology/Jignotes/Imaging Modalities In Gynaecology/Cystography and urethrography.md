---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 325
---

### **Cystography and Urethrography**

**Cystography** and **Urethrography** are radiographic imaging techniques used to visualize the [[urinary bladder]] and [[urethra]] respectively, typically utilizing contrast media. In gynecology, these modalities are essential for evaluating structural integrity, anatomical relationships, and functional disorders of the lower urinary tract.

### **Types and Techniques**

#### **1. Retrograde Cystography**
*   **Procedure:** The bladder is filled with radiopaque contrast media via a Foley's catheter in a retrograde manner.
*   **Imaging:** Static X-ray films are taken (anteroposterior, oblique, and lateral views).
*   **Primary Uses:**
    *   Detection of bladder rupture or integrity (post-trauma or post-surgery).
    *   Diagnosis of vesicovaginal fistula (VVF).
    *   Evaluation of bladder morphology (diverticula, tumors).

#### **2. Micturating Cystourethrography (MCU) / Voiding Cystourethrography (VCUG)**
*   **Procedure:** Contrast is instilled into the bladder. Fluoroscopic images are obtained while the patient voids (urinates).
*   **Primary Uses:**
    *   **Vesicoureteral Reflux (VUR):** Gold standard for diagnosis.
    *   **Stress Incontinence:** Demonstrates bladder neck descent and funneling during straining.
    *   **Fistulas:** May demonstrate leakage pathways not seen on static filling.

#### **3. Positive Pressure Urethrography**
*   **Indication:** specifically used for the diagnosis of urethral diverticulum.
*   **Technique:** A specialized double-balloon catheter (Davis catheter) is used to isolate the urethral lumen. Contrast is injected under pressure to force it into the diverticular opening, visualizing the outpouching.

#### **4. Chain Cystourethrography (Lateral Cystourethrography)**
*   *Note: Largely historical, replaced by urodynamics and ultrasound, but relevant for anatomical concepts.*
*   **Technique:** A radiopaque beaded metal chain is placed in the urethra and contrast is placed in the bladder. A lateral X-ray is taken at rest and during straining.
*   **Purpose:** To measure anatomical angles relevant to stress urinary incontinence (SUI).
    *   **Posterior Urethrovesical Angle (PUVA):** Angle between the posterior bladder wall and the urethra. Normal is 90°–100°. Loss of this angle (>100°) is associated with SUI (Green’s Type I).
    *   **Angle of Inclination:** Angle of the urethra with the vertical axis. Normal is <30°. Increased angle (>30°) indicates urethral hypermobility (Green’s Type II).

#### **5. Video-Urodynamics**
*   **Technique:** Combines multichannel urodynamics (pressure measurement) with simultaneous fluoroscopic imaging (cystourethrography).
*   **Utility:** Considered the gold standard for complex incontinence evaluation. It correlates anatomical changes (e.g., bladder neck opening) with physiological events (e.g., detrusor contraction vs. abdominal pressure rise).

---

### **Indications in Gynecology**

| **Indication** | **Role of Imaging** |
| :--- | :--- |
| **Post-operative Evaluation** | Used to confirm bladder integrity following the repair of accidental bladder injury (e.g., during hysterectomy) before the urinary catheter is removed. |
| **Genitourinary Fistula** | **Cystography:** Demonstrates extravasation of contrast from the bladder into the vagina in vesicovaginal fistula. <br> **Urethrography:** Useful for urethrovaginal fistulas. |
| **Urethral Diverticulum** | **Positive Pressure Urethrography:** Identifies the diverticular sac filling with contrast. (MRI is now often preferred). |
| **Stress Urinary Incontinence** | Evaluation of bladder neck hypermobility and funnelling of the bladder neck during coughing or straining (Valsalva). |
| **Congenital Anomalies** | Evaluation of ectopic ureters or bladder anomalies. |

---

### **Specific Clinical Findings**

*   **Flat Tire Sign (Cystoscopy/Imaging):** Though typically a cystoscopic finding where the bladder collapses due to a large fistula, contrast studies (cystography) will show massive leakage into the vagina.
*   **Extravasation:** Contrast seen outside the bladder confines indicates a leak (fistula or traumatic rupture).
*   **Reflux:** Contrast moving up the ureters towards the kidneys indicates vesicoureteral reflux.
*   **Filling Defect:** Space-occupying lesions like tumors, stones, or foreign bodies (e.g., eroded mesh or suture material) appear as defects in the contrast column.

### **Limitations**
*   **Radiation Exposure:** Involves ionizing radiation (unlike ultrasound or MRI).
*   **Invasiveness:** Requires catheterization, which carries a risk of urinary tract infection (UTI).
*   **Contrast Allergy:** Risk of reaction to radiopaque dye.
*   **Sensitivity:** Small fistulas may be missed if the tract is edematous or blocked by debris.

> [!warning] Diagram Alert
> Lateral Chain Cystourethrogram showing PUVA and Angle of Inclination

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
