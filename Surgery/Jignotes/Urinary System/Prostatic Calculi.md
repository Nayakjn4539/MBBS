---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 422
---

# Prostatic Calculi

### Definition and Overview
Prostatic calculi are stones found within the tissues of the [[prostate gland]]. They are a relatively common finding, particularly in men over the age of 50. While often asymptomatic and discovered incidentally, they can be associated with inflammation and constitute a source of chronic infection.

### Etiology and Pathogenesis
The formation of prostatic calculi is closely linked to the aging process and chronic inflammation.

*   **Precursor Lesion:** The Corpora amylacea serves as the precursor. These are lamellated, eosinophilic, glycoprotein-rich bodies found within the prostatic alveoli.
*   **Calcification:** Over time, these bodies undergo calcification (deposition of calcium salts like calcium phosphate) to form true stones.
*   **Location:** They are typically located at the boundary between the surgical capsule and the adenoma (in cases of [[Benign Prostatic Hyperplasia]]) or within the prostatic ducts.

### Classification
Prostatic calculi are broadly classified into two types based on their origin:

| Feature | **Endogenous (Primary) Calculi** | **Exogenous (Secondary) Calculi** |
| :--- | :--- | :--- |
| **Origin** | Formed *de novo* within the prostate gland tissue. | Formed in the upper urinary tract ([[kidney]]/[[urinary bladder]]) and lodged in the prostatic urethra. |
| **Incidence** | More common (approx. 80%). | Less common. |
| **Composition** | Predominantly Calcium Phosphate. | Varies (e.g., Calcium Oxalate, Uric acid) based on urine composition. |
| **Pathology** | Associated with corpora amylacea, obstruction of prostatic ducts, and chronic infection. | Associated with a wide prostatic urethra or urethral diverticulum. |
| **Management** | Usually incidental; no specific treatment unless symptomatic. | Usually require removal. |

### Clinical Features
The clinical presentation varies significantly based on the size, number, and presence of associated infection.

*   **Asymptomatic:** The vast majority of endogenous stones are silent and discovered during investigation for Benign Prostatic Hyperplasia (BPH) or Prostate Cancer.
*   **Chronic Prostatitis Symptoms:**
    *   Deep, dull perineal or low back pain.
    *   Dysuria and frequency.
*   **Lower Urinary Tract Symptoms (LUTS):** Often due to co-existing BPH rather than the stones themselves.
*   **Abscess Formation:** Rarely, stones block drainage ducts, leading to a prostatic abscess.

### Physical Examination
**Digital Rectal Examination (DRE):**
*   **Consistency:** The prostate may feel firm or indurated.
*   **Crepitus:** Multiple stones moving against each other may produce a palpable friction or "bag of stones" sensation (Prostatic Crepitus).
*   **Simulation of Cancer:** A fixed, hard, calculous area may mimic a hard nodule of prostatic carcinoma, making diagnosis difficult.

> [!warning] Diagram Alert
> Cross-section of the male pelvis showing Digital Rectal Examination palpating a prostate with multiple calculi giving a nodular feel

### Investigations
Diagnosis is often confirmed radiologically or during ultrasound examination.

1.  **Transrectal Ultrasound (TRUS):**
    *   Appears as hyperechoic (bright) spots within the prostate.
    *   Usually seen at the interface between the transition zone and peripheral zone.
    *   Posterior acoustic shadowing is characteristic.
2.  **Plain X-ray (KUB):**
    *   Seen as multiple, small, clustered radio-opaque shadows located behind the symphysis pubis.
3.  **CT Scan:**
    *   Highly sensitive for detecting calcifications.
    *   Often described as a "starry sky" appearance within the pelvis.

### Differential Diagnosis
*   **Prostatic Carcinoma:** Both present with a hard, nodular prostate on DRE. PSA and Biopsy are needed for differentiation.
*   **Tuberculous Prostatitis:** The prostate feels firm and irregular; seminal vesicles may feel "craggy."
*   **Bladder Calculus:** Specifically, a stone originating in the bladder that engages the bladder neck.

### Management
Treatment depends on symptoms and etiology.

*   **Asymptomatic (Incidental):**
    *   **No treatment** is required.
    *   Reassurance is sufficient.
*   **Symptomatic (Chronic Prostatitis):**
    *   Long-term antibiotics (e.g., fluoroquinolones) to treat associated chronic bacterial infection.
    *   Prostatic massage (caution advised).
*   **Surgical Intervention:**
    *   **Transurethral Resection of the Prostate (TURP):** If the patient requires surgery for BPH, the stones are often encountered between the adenoma and the false capsule. They can be unroofed and washed out during the procedure.
    *   **Endoscopic Removal:** For large exogenous stones impacted in the prostatic urethra, they may be pushed back into the bladder and crushed (litholapaxy).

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
