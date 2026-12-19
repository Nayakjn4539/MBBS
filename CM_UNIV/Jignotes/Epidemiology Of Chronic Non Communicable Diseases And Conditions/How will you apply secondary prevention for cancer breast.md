---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 201
---

# How will you apply secondary prevention for cancer breast

Secondary prevention is defined as actions which halt the progress of a disease at its incipient stage and prevent complications. The specific interventions applied in secondary prevention are **early diagnosis** (screening) and **adequate treatment**. 

Applying secondary prevention to breast cancer involves implementing early detection strategies to identify the tumor at a pre-invasive or early stage, followed by prompt, multi-modality treatment to prevent progression, metastasis, and mortality.

> [!warning] Diagram Alert
> Steps of Breast Self-Examination (BSE) demonstrating inspection in the mirror, raising arms, and palpation techniques lying down and standing

### 1. Early Detection & Screening
Early diagnosis aims to detect breast cancer when it is small and localized, affording a higher rate of cure. The basic techniques for the early detection of breast cancer include:

*   **<u>B</u>reast Self-Examination (BSE):** All women should be encouraged to perform BSE regularly. Breast cancers are more frequently found by women themselves than by a physician during routine examinations. It is the most feasible approach for wide population coverage in developing countries.
*   **<u>P</u>alpation by a Physician:** Routine clinical breast examinations help detect masses, though it can be unreliable for large fatty breasts. 
*   **<u>T</u>hermography:** Detects heat patterns in the breast. Its main advantage is that the patient is *not exposed to radiation*; however, it is unfortunately not a sensitive tool.
*   **<u>M</u>ammography:** The most sensitive and specific screening tool for detecting small tumors that might be missed on palpation. 

**Mnemonic to remember Screening Methods:**
> **"M.P. T.B."** (My Physician Teaches Breast-exam)
> **M** - **M**ammography
> **P** - **P**alpation (Clinical)
> **T** - **T**hermography
> **B** - **B**reast Self-Examination (BSE)

#### ⚠️ Drawbacks & Limitations of Mammography
While mammography is highly sensitive, it has notable public health and clinical drawbacks:
| Limitation | Description |
| :--- | :--- |
| **Radiation Exposure** | Delivers 500 milliroentgens (compared to 30-40 in a chest X-ray), raising concerns about radiation-induced cancer from repeated screening. |
| **Technical Demand** | Requires highly sophisticated technical equipment and experienced radiologists, making mass population screening difficult. |
| **False Positives** | Suspicious lesions may end up being false-positives in as many as 5 to 10 cases for every true cancer detected, leading to unnecessary invasive biopsies. |
| **Age Restriction** | Medical consensus advises **against** routine mammography for women under 35 years of age unless they are symptomatic or have a strong family history of early-onset breast cancer. |

### 2. Prompt Treatment & Management
Once a breast mass is identified through screening, definitive treatment must be initiated to prevent recurrence and spread. Modern breast cancer management is based on the biological subtyping of the cancer and relies on a multi-modality approach:

*   **Surgical Intervention:** 
    *   *Lumpectomy (Partial Mastectomy):* Removal of only the tumor, generally followed by radiation to minimize local recurrence.
    *   *Mastectomy:* Complete removal of the breast for larger cancers.
    *   *Sentinel Node Biopsy:* Instead of a complete axillary dissection, a smaller procedure uses dye/radioactive tracer to identify and remove the first few lymph nodes the cancer could spread to, reducing complications.
*   **Endocrine (Hormone) Therapy:** For tumors expressing Estrogen (ER) or Progesterone (PR) receptors, oral medications like *tamoxifen* or *aromatase inhibitors* are given for 5–10 years. This reduces recurrence of "hormone-positive" cancers by nearly half.
*   **Targeted Biological Therapy:** Tumors overexpressing the HER2/neu oncogene are treated with targeted antibodies like *trastuzumab*, combined with chemotherapy. 
*   **Chemotherapy:** Generally given as an outpatient therapy for hormone-receptor-negative or larger cancers to prevent metastasis.
*   **Radiotherapy:** Important for preventing mastectomies in early-stage cancers and reducing recurrence risks even after mastectomies.

### 3. Cancer Registration
Establishing *Hospital-based* and *Population-based* cancer registries is a crucial secondary prevention measure. Registries collect uniform data that helps evaluate the success of diagnostic and treatment programs, monitor survival trends, and plan necessary cancer infrastructure starting from primary health care to tertiary centers.

***

**💡 Clinical Relevance:** 
Women finding an abnormal breast lump should consult a health practitioner without delaying more than 1 to 2 months, even if the lump is painless. Reassuringly, as many as **90% of breast masses are non-cancerous** (benign conditions like fibroadenomas, cysts, or infections). However, persistent abnormalities lasting more than one month require imaging and biopsy to rule out malignancy. Advanced cancers may erode through the skin causing ulceration, and wounds that fail to heal require immediate biopsy.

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
