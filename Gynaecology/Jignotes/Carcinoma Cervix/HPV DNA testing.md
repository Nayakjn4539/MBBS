---
status: pending
tags: []
subject: Gynaecology
topic: Carcinoma Cervix
up: 278
---


# HPV DNA Testing in Cervical Cancer Screening

### Introduction and Rationale
[[Human Papilloma Virus|Human Papillomavirus]] (HPV) infection is recognized as the necessary cause of cervical cancer and its precursors, [[Cervical Intraepithelial Neoplasia]] (CIN). The integration of transcriptionally active HPV DNA into the host cell genome is essential for malignant transformation, driven by the expression of E6 and E7 oncoproteins. 

**HPV DNA testing** identifies the presence of high-risk (oncogenic) viral types on the cervix, offering higher sensitivity than conventional Pap Smear cytology for detecting high-grade lesions ([[Cervical Dysplasias|CIN 2]], CIN 3).

### High-Risk HPV Types
While there are many HPV types, testing focuses on the **High-Risk (Oncogenic)** types associated with invasive cancer.
*   **Most Common:** HPV 16 (highest carcinogenic potential, associated with squamous cell carcinoma) and HPV 18 (associated with adenocarcinoma).
*   **Other High-Risk Types:** 31, 33, 35, 45, 51, 52, 56, 58, 59, 68.
*   **Note:** HPV 16 and 18 account for approximately 70% of all cervical cancers.

### Indications for HPV DNA Testing
Current guidelines (ASCCP, ACOG, ACS) recommend HPV DNA testing in three specific clinical scenarios:

1.  **Triage of ASC-US (Reflex Testing):**
    *   Used to manage women with a cytologic diagnosis of Atypical Squamous Cells of Undetermined Significance (ASC-US).
    *   **Rationale:** To determine which women with equivocal cytology need Colposcopy.
2.  **Co-testing (Adjunct Screening):**
    *   Used in conjunction with cytology (Pap test) for primary screening in women aged **30 years and older**.
    *   **Rationale:** Increases sensitivity and allows for extended screening intervals (every 5 years).
3.  **Primary HPV Screening:**
    *   Use of HPV testing alone as the primary screening test (FDA approved for specific assays like Cobas).
4.  **Test of Cure:**
    *   Follow-up after treatment of high-grade CIN to ensure eradication of the virus.

### Techniques and Methods
Samples can be collected using a broom-like device or brush and placed into a liquid-based cytology medium (e.g., PreservCyt, SurePath), allowing both cytology and HPV testing from the same vial.

| Method | Description |
| :--- | :--- |
| **Hybrid Capture 2 (HC2)** | • Most widely used and validated assay.<br>• Detects 13 high-risk types in aggregate (does not specify which type).<br>• Uses RNA probes to hybridize with DNA; detected by chemiluminescence. |
| **Polymerase Chain Reaction (PCR)** | • Highly sensitive.<br>• Uses primers (e.g., MY09/11, GP5+/6+) to amplify viral DNA.<br>• Can identify specific genotypes. |
| **Cervista HPV HR** | • Detects 14 high-risk types using signal amplification (Invader technology). |
| **Cobas HPV Test** | • FDA approved for primary screening.<br>• Provides specific genotyping for HPV 16 and 18 while pooling other high-risk types. |
| **CareHPV** | • Point-of-care testing designed for low-resource settings. Requires minimal infrastructure. |

### Screening Guidelines and Algorithms

> [!warning] Diagram Alert
> Flowchart showing the algorithm for Cervical Cancer Screening based on Age groups (21-29 vs 30-65) and management of Co-testing results

#### 1. Women Age < 21 Years
*   **Recommendation:** No screening (cytology or HPV).
*   **Reason:** HPV infection is highly prevalent but transient; the immune system typically clears it. Testing leads to unnecessary anxiety and overtreatment.

#### 2. Women Age 21–29 Years
*   **Recommendation:** Cytology (Pap smear) alone every 3 years.
*   **HPV Role:** **Do NOT** use for routine screening. Use **ONLY** for **Reflex Triage** of ASC-US.
    *   If Pap = ASC-US $\rightarrow$ Perform HPV DNA test.
    *   **HPV Negative:** Repeat co-testing in 3 years (risk of CIN 3 is low, <2%).
    *   **HPV Positive:** Perform Colposcopy.

#### 3. Women Age 30–65 Years
*   **Preferred Strategy:** **Co-testing** (Pap + HPV) every **5 years**.
*   **Alternative:** Cytology alone every 3 years.
*   **Rationale:** In this age group, new HPV infections are less common, and persistent HPV positivity is a strong predictor of Cervical Intraepithelial Neoplasia or cancer.

### Management of Discordant Co-testing Results (Age $\ge$ 30)

**Scenario: Pap Negative (Normal) but HPV Positive**
This indicates a latent or active infection without current cytologic changes. Management options include:

*   **Option A (Repeat Testing):**
    *   Repeat both Pap and HPV testing in **12 months**.
    *   If still HPV (+) or cytology abnormal $\rightarrow$ Colposcopy.
    *   If both negative $\rightarrow$ Return to routine screening.
*   **Option B (Genotyping):**
    *   Test specifically for **HPV 16 or HPV 18**.
    *   **Positive (16/18):** Immediate Colposcopy.
    *   **Negative (for 16/18):** Repeat co-testing in 12 months.

### Advantages and Disadvantages

| Advantages | Disadvantages |
| :--- | :--- |
| **High Sensitivity:** >90% sensitivity for detecting CIN 2/CIN 3 (superior to cytology). | **Low Specificity:** Detects transient infections that would regress spontaneously, leading to overtreatment (especially in young women). |
| **Objective:** Less dependent on operator skill compared to cytology interpretation. | **Cost:** More expensive than conventional cytology. |
| **Negative Predictive Value:** A negative HPV test provides greater reassurance against cancer development than a negative Pap, allowing safe extension of screening intervals. | **Psychological Impact:** Positive status causes anxiety regarding sexually transmitted nature. |
| **Automation:** High-volume throughput is possible. | |

### Special Clinical Situations

**1. Pregnancy**
*   HPV testing is **not** routinely indicated unless evaluating ASC-US.
*   Colposcopy is performed for high-grade lesions, but biopsies and treatments are conservative to avoid bleeding or pregnancy complications.

**2. Post-Hysterectomy**
*   If hysterectomy was for benign disease (no history of CIN 2/3): No screening needed.
*   If history of CIN 2 or CIN 3: Continue screening (Pap + HPV) for at least 20 years post-treatment.

**3. Post-Menopausal Women**
*   Since the transformation zone recedes and atrophy makes cytology difficult, HPV testing is highly valuable as a triage tool for ASC-US.

---
**Mnemonic for High-Risk HPV:**
**"16 and 18 are the Mean Teens"** (Most carcinogenic)
**"30s, 40s, 50s are risky ages"** (Types 31, 33, 45, 52, 58 are other high-risk types).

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
