---
status: Exam
tags: []
subject: Community medicine
topic: Screening For Disease
up: 102
---

# What are the different types of screening

### **Types of Screening in Public Health**

Screening is categorized based on the target population, the methodology used, and the primary purpose of the screening program. 

#### **A. Classification Based on Target Population and Methodology**

**1. Mass Screening**
*   **Definition:** Screening of the entire population or a major sub-group (e.g., all adults), irrespective of the individual's particular risk for the disease.
*   **Utility:** Indiscriminate mass screening is generally not a useful preventive measure unless backed by suitable treatment that significantly alters the disease outcome.
*   **Example:** Screening for Phenylketonuria (PKU) among all newborns or mass radiography for Tuberculosis.

**2. High-Risk or Selective Screening**
*   **Definition:** Application of screening tests selectively to high-risk groups defined by epidemiological research. 
*   **Utility:** This is the *most productive and economically viable* form of screening because the yield of detecting new cases is significantly higher. 
*   **Example:** Screening for cervical cancer via Pap smear in lower socioeconomic groups or screening for HIV among truck drivers and commercial sex workers.

**3. Multiphasic Screening**
*   **Definition:** The application of two or more screening tests in combination to a large number of people at one time. Alternatively, it can involve using multiple screening tests in different phases for the diagnosis of a single disease.
*   **Example:** Performing a chemical and hematological blood test, urine specimen analysis, lung function assessment, and visual acuity measurement all at once during a health camp. Another example is doing a Digital Rectal Examination (DRE) followed by a Prostate-Specific Antigen (PSA) test for prostate cancer.

**4. Multipurpose Screening**
*   **Definition:** The application of two or more tests at one time to detect *multiple different diseases*.
*   **Example:** Military recruitment examinations utilizing physical, ocular, audiometric, and laboratory tests together to rule out diabetes, hypertension, and bleeding disorders.

**5. Opportunistic Screening (Case Finding)**
*   **Definition:** Screening a patient who reports to the health system for some entirely different and unrelated purpose.
*   **Example:** A 40-year-old male reporting to a medicine clinic for a sprained ankle gets his random blood sugar checked for Diabetes Mellitus.

**6. Targeted Screening**
*   **Definition:** Screening of specific groups with specific environmental or occupational exposures.
*   **Example:** Coproporphyrin in Urine (CPU) screening in workers employed at a lead battery factory.

**7. Proactive/Systematic Screening**
*   **Definition:** Regular, periodic invitation to members of a high-risk group for screening, largely used in developed countries.
*   **Example:** Coronary Heart Disease (CHD) screening every 2 years in persons aged 40 years and above.

---

#### **B. Classification Based on the Purpose of Screening**

The intent behind *why* the screening is being conducted divides it into two major types: Prescriptive and Prospective.

| Feature | **Prescriptive Screening (Case Detection)** | **Prospective Screening (Disease Control)** |
| :--- | :--- | :--- |
| **Primary Beneficiary** | People are screened for their **own benefit**. | People are screened for the **benefit of others**. |
| **Essential Purpose** | Early Case Detection and prompt treatment. | Disease Control and preventing transmission. |
| **Initiative/Request** | Does not arise from a specific request. | Specific request/mandate from an authority. |
| **Examples** | Neonatal screening for congenital anomalies, Pap smear, Urine for sugar. | HIV screening among sex workers, Screening of immigrants for TB/Syphilis. |

---

### **Mnemonic to Remember Types of Screening**

To easily remember the 7 population/methodology-based types of screening:
> **M**y **H**uge **M**onster **M**akes **O**ur **T**own **P**anic!

*   **M**y = **M**ass screening
*   **H**uge = **H**igh-risk (Selective) screening
*   **M**onster = **M**ultiphasic screening
*   **M**akes = **M**ultipurpose screening
*   **O**ur = **O**pportunistic screening
*   **T**own = **T**argeted screening
*   **P**anic = **P**roactive screening

---

### **Clinical Relevance**
<u>Screening is a secondary level of prevention</u>. Understanding the *type* of screening to employ is crucial for public health economics. Implementing **Mass Screening** for a rare disease wastes resources and leads to overwhelming false positives, burdening the healthcare system. Conversely, utilizing **High-Risk/Selective Screening** ensures a higher positive predictive value (PPV), making it highly cost-effective and clinically significant for early diagnosis and reducing mortality. **Opportunistic screening** allows physicians to catch silent killers like hypertension or diabetes early in patients who rarely visit hospitals.

---

> [!warning] Diagram Alert
> A branching flowchart categorizing "Types of Screening" into two main branches: "Based on Population/Method" (listing Mass, High-risk, Multiphasic, Multipurpose, Opportunistic, Targeted, Proactive) and "Based on Purpose" (listing Prescriptive and Prospective), with a tiny icon illustrating the core concept next to each.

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
