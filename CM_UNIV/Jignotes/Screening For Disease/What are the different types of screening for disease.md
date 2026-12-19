---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 104
---

# What are the different types of screening for disease

### Types of Screening for Diseases

Screening is the active search for unrecognized disease or defect in apparently healthy individuals by means of rapidly applied tests. Based on the approach and purpose, screening is broadly classified into several types.

> [!warning] Diagram Alert
> Flowchart classifying the different types of screening based on population approach and purpose

#### 1. Based on Population Approach
*   **Mass Screening:** 
    *   This involves screening the **whole population** or a large sub-group (e.g., all adults), irrespective of the individual's particular risk of contracting the disease.
    *   *Drawback:* Indiscriminate mass screening is generally not a useful preventive measure unless backed by suitable treatment and resources.
    *   *Example:* Mass screening for Tuberculosis or Phenylketonuria among all newborns.
*   **High-Risk or Selective Screening:**
    *   This is the **most productive and economically viable** form of screening, applied selectively to high-risk groups defined by epidemiological research.
    *   *Example:* Screening for cancer cervix is preferred in lower socioeconomic groups; checking serum cholesterol for coronary heart disease (CHD) in individuals with a strong family history.
*   **Multiphasic Screening:**
    *   The application of **two or more screening tests in combination** to a large number of people at one time.
    *   *Example:* Using a health questionnaire alongside chemical and hematological blood/urine tests, lung function assessment, and audiometry.
*   **Multipurpose Screening:**
    *   Application of two or more tests at one time to detect *multiple different diseases*.
    *   *Example:* Military physicals that use ocular, audiometric, and laboratory tests to simultaneously screen for hypertension, diabetes, and bleeding disorders.
*   **Opportunistic Screening (Case Finding):**
    *   Screening of a patient who reports to the health system for **some other purpose**. 
    *   *Example:* A 40-year-old male visiting the OPD for a minor injury is opportunistically screened for Diabetes Mellitus or Hypertension.
*   **Targeted Screening:**
    *   Screening of groups with specific exposures, heavily utilized in **occupational health**.
    *   *Example:* Coproporphyrin in Urine (CPU) screening in workers of a lead battery factory.
*   **Proactive / Systematic Screening:**
    *   Regular periodic invitation sent to members of a high-risk group for screening.
    *   *Example:* CHD screening every 2 years in persons aged 40 years and above.

#### 2. Based on Preventive Goals and Purpose
Screening can also be divided based on *who* benefits primarily from the procedure:

| Feature | *Prescriptive Screening* | *Prospective Screening* |
| :--- | :--- | :--- |
| **Definition** | People are screened primarily for their **own** benefit. | People are screened for the benefit of **others**. |
| **Essential Purpose** | Case detection. | Disease control and prevention of spread. |
| **Request / Initiative** | Does not usually arise from a specific patient request; initiated by health personnel. | Specific request or mandate from an authority. |
| **Examples** | Neonatal screening, Pap smear for cervical cancer, Urine for sugar. | Screening of immigrants for infectious diseases (TB, Syphilis), HIV screening among sex workers or blood donors. |

---

### Mnemonic to Remember Types of Screening
To easily remember the different types of screening, use this funny mnemonic:
**"M**y **H**uge **M**onkey **M**akes **O**utrageous **T**argets **P**urely **P**roactive"
*   **M**ass Screening
*   **H**igh-risk / Selective Screening
*   **M**ultiphasic Screening
*   **M**ultipurpose Screening
*   **O**pportunistic Screening
*   **T**argeted Screening
*   **P**rescriptive Screening
*   **P**rospective / Proactive Screening

---

### 💡 Clinical Relevance
In a resource-limited setting like India, **mass screening is often discouraged** due to the massive burden it places on the healthcare system and the high number of false positives it generates. Instead, **High-risk (Selective) screening and Opportunistic screening** are the clinically preferred methods for diseases like Diabetes Mellitus, Hypertension, and Breast Cancer. For instance, directly screening all adults for diabetes is less cost-effective than targeting individuals above 40 years of age with a positive family history or obesity.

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
