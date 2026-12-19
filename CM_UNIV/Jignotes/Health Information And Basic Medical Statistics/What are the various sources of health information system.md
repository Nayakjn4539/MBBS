---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 578
---

# What are the various sources of health information system

### **Sources of Health Information System**

The health information system requires comprehensive, reliable, and timely data to organize, operate, and evaluate health services. The lifeblood of this system comprises various routine and specialized data sources. 

**Mnemonic to remember the 14 Sources of Health Information:**
> 💡 *Funny Mnemonic:* "**C**razy **R**ats **S**uddenly **N**oticed **H**uge **D**ogs **R**unning **E**verywhere, **O**ften **E**ating **H**ealthy **P**eople's **O**ld **N**oodles!"

1. **C**ensus 
2. **R**egistration of vital events
3. **S**ample Registration System (SRS)
4. **N**otification of diseases
5. **H**uge: **H**ospital records
6. **D**ogs: **D**isease registers
7. **R**unning: **R**ecord linkage
8. **E**verywhere: **E**pidemiological surveillance
9. **O**ften: **O**ther health service records
10. **E**ating: **E**nvironmental health data
11. **H**ealthy: **H**ealth manpower statistics
12. **P**eople's: **P**opulation surveys
13. **O**ld: **O**ther routine statistics related to health
14. **N**oodles: **N**on-quantifiable information

---

### **Detailed Description of the Sources**

**1. Census**
*   It is an intermittent counting of the population conducted at regular intervals (usually every 10 years).
*   It provides the **denominator** needed to calculate vital health indices like birth, death, and morbidity rates.
*   *Limitation:* A massive undertaking; full results are usually not available quickly.

**2. Registration of Vital Events**
*   Maintains a continuous check on demographic changes by recording live births, deaths, fetal deaths, marriages, etc.
*   In India, under the *Registration of Births and Deaths Act, 1969*, events must be registered within **21 days**. 

**3. Sample Registration System (SRS)**
*   A dual-record system introduced to provide reliable estimates of birth and death rates at national and state levels.
*   It is widely used in India as a major substitute when the civil registration system is defective.

**4. Notification of Diseases**
*   Reporting of specific infectious diseases (like cholera, plague, yellow fever) to health authorities to effect immediate prevention and control.
*   *Limitation:* Represents only the "tip of the iceberg" due to subclinical cases and heavy under-reporting.

**5. Hospital Records**
*   Constitutes a basic and primary source of information about the prevalent diseases in the community, reflecting geographic sources of patients, age/sex distribution, and cost of care.
*   *Limitation:* Highly selective (admission policies vary) and lacks a defined population base (denominator).

**6. Disease Registers**
*   Permanent records established for specific morbidities (e.g., cancer, stroke, myocardial infarction, tuberculosis, leprosy).
*   Allows follow-up of patients and provides continuous accounts of disease frequency, case fatality, and survival rates.

**7. Record Linkage**
*   The process of bringing together records relating to one individual (or family) originating in different times or places (e.g., birth, marriage, sickness absence, death).
*   *Limitation:* Accumulation of a massive volume of data makes it difficult to execute on a large scale.

**8. Epidemiological Surveillance**
*   Data generated from special control/eradication programs (e.g., Malaria, TB, Polio). 
*   Yields considerable morbidity and mortality data while monitoring the occurrence of new cases.

**9. Other Health Service Records**
*   Data extracted from OPDs, primary health centers (PHCs), sub-centers, MCH centers, and school health records.
*   Helpful in extracting parameters like birth weight, immunization status, and growth charts.

**10. Environmental Health Data**
*   Statistics detailing air, water, and noise pollution, industrial toxicants, and inadequate waste disposal.
*   Helpful in identifying and quantifying disease-causative environmental factors.

**11. Health Manpower Statistics**
*   Maintained by medical/nursing/dental councils to track the number of active physicians, nurses, dentists, pharmacists, and technicians by age, sex, and place of work.

**12. Population Surveys**
*   Used to supplement routinely collected statistics. These include health interview surveys, health examination surveys, and mailed questionnaires.
*   Evaluates the health status, distribution of disease, and utilization of medical care.

**13. Other Routine Statistics Related to Health**
*   **Demographic:** Population density and educational levels.
*   **Economic:** Sales of drugs, consumption of tobacco, and dietary fats.
*   **Social Security:** Sickness and disability benefit rates under medical insurance schemes.

**14. Non-Quantifiable Information**
*   Crucial for decision-makers, this includes data on health policies, health legislation, public attitudes, and evolving technology.

---

### **Summary of Key Sources**

| Source | Primary Utility | Major Limitations |
| :--- | :--- | :--- |
| **Census** | Provides population denominator | Data becomes outdated; takes years to process. |
| **Vital Registration** | Continuous tracking of births & deaths | Under-reporting in developing nations. |
| **Hospital Records** | Diagnosis, hospital stay, cost of care | "Tip of the iceberg", lacks population denominator. |
| **Disease Registers** | Follow-up, survival, and case fatality rates | Expensive to maintain; limited to specific diseases. |
| **Population Surveys** | Identifies hidden morbidity (Iceberg phenomenon) | High cost, requires trained personnel. |

---

> [!warning] Diagram Alert
> A flowchart depicting the flow of Health Information Data. Starting from "Peripheral Generation" (Sub-centers, PHCs, Hospitals, Surveys) flowing upwards with arrows into "Data Compilation & Processing" (State/District Bureaus), then flowing into "Data Analysis & Transformation into Intelligence", and finally branching out into "Health Planners, Decision Makers, and Researchers" for action.

### **Clinical Relevance**
For a practicing physician or a medical officer at a Primary Health Center (PHC), **Hospital Records**, **Notification of Diseases**, and **Epidemiological Surveillance** are daily tools. If an unusual cluster of fever cases appears in the OPD (Hospital Record), the physician notifies the local authorities (Notification) and triggers contact tracing and epidemic control measures (Epidemiological Surveillance). Recognizing the limitations of these sources—such as realizing that OPD cases only represent the *tip of the iceberg*—prompts the clinician to initiate *Population Surveys* or *Active Surveillance* to find hidden cases within the community.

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
