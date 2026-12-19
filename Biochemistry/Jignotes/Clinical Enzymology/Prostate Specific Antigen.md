---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 142
---

# Prostate Specific Antigen

### Biochemistry and Characteristics of Prostate Specific Antigen
Prostate Specific Antigen (PSA) is a highly significant enzyme used extensively in clinical diagnostics. 

*   **Alternate Names:** Also known as Seminogelase or Kallikrein related peptidase 3 (KLK3).
*   **Chemical Nature:** It is a 32 kD glycoprotein that functions enzymatically as a serine protease.
*   **Origin:** It is produced almost exclusively by the secretory epithelium of the [[prostate gland]].
*   **Physiological Function:** It is normally secreted directly into the [[seminal fluid]]. Its primary physiological role is the liquefaction of the seminal coagulum that is formed immediately after ejaculation, aiding in sperm motility.

### Forms of PSA in Circulation
While the majority of PSA is expelled in seminal fluid, a minute fraction leaks into the systemic circulation. In the blood, PSA exists in two primary forms:

1.  **Bound PSA:** The majority of PSA in the bloodstream is complexed with plasma protease inhibitors, specifically alpha-2-macroglobulin and alpha-1-antitrypsin.
2.  **Free PSA:** A very small fraction circulates in an unbound state. 

*Clinical Pearl:* The ratio of free PSA to total PSA is a critical diagnostic tool. In patients with borderline total PSA levels, a low proportion of free PSA correlates with a significantly higher risk of prostate cancer.

### Clinical Significance and Interpretation
PSA is an excellent **organ-specific marker** (specific to prostatic tissue) but it is **not cancer-specific**. 

| PSA Level (ng/mL) | Diagnostic Interpretation |
| :--- | :--- |
| **< 4.0** (Often < 2.0 in some labs) | Normal reference range for healthy adult males. Undetectable in women. |
| **4.0 - 10.0** | Borderline zone. Can indicate [[benign prostatic hyperplasia]] (BPH), prostatitis, or early malignancy. Requires evaluating the free PSA ratio. |
| **> 10.0** | Highly indicative of prostate cancer. |

**Important Limitations and Considerations:**
*   **Benign Elevations:** Mild to moderate increases are commonly seen in non-malignant conditions like benign prostatic hyperplasia and prostate inflammation.
*   **No Absolute Zero-Risk Cutoff:** There is no specific PSA level below which the risk of prostate cancer is absolutely zero.
*   **Confirmatory Testing:** Because of its lack of absolute specificity for malignancy, abnormal PSA findings must always be accompanied by a prostate biopsy for a definitive diagnosis.

> [!warning] Diagram Alert
> flowchart showing the clinical interpretation of elevated PSA levels leading to free PSA ratio analysis and eventual prostate biopsy

### Utility as a Tumor Marker
PSA has revolutionized the management of prostate cancer, largely replacing the historically used Prostatic Acid Phosphatase (PAP) due to its superior sensitivity.

*   **Screening:** Used for the early detection of prostate malignancies in asymptomatic males.
*   **Monitoring Treatment:** Highly effective in assessing the response to therapy (e.g., radical prostatectomy or androgen ablation). 
*   **Detecting Relapse:** Clinical recurrence of the disease is associated with rising serum PSA levels in 90% to 100% of patients, making it incredibly sensitive for detecting post-treatment metastasis or relapse long before clinical symptoms reappear.

### Mnemonic
To easily remember the core concepts of PSA, use the acronym **P-S-A**:
*   **P** - Protease (specifically a serine protease)
*   **S** - **S**eminal fluid (liquefies the seminal coagulum)
*   **A** - **A**lpha-globulin bound (binds to alpha-1-antitrypsin and alpha-2-macroglobulin in blood)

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
