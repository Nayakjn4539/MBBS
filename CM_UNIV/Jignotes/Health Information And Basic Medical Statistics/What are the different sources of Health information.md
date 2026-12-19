---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 557
---

# What are the different sources of Health information

### **Sources of Health Information**

Health information forms the backbone of public health administration, providing the necessary data for planning, management, and evaluation of health services. A comprehensive health information system gathers data from multiple related subsystems.

**Mnemonic to remember the 12 major sources of health information:** 
*<u>**C**razy **R**esidents **S**ometimes **N**otice **H**uge **D**iseases, **R**eally **E**njoying **O**ther **E**nvironmental **H**ealth **P**roblems</u>*

1. **<u>C</u>**ensus
2. **<u>R</u>**egistration of vital events
3. **<u>S</u>**ample Registration System (SRS)
4. **<u>N</u>**otification of diseases
5. **<u>H</u>**ospital records
6. **<u>D</u>**isease registers
7. **<u>R</u>**ecord linkage
8. **<u>E</u>**pidemiological surveillance
9. **<u>O</u>**ther health service records
10. **<u>E</u>**nvironmental health data
11. **<u>H</u>**ealth manpower statistics
12. **<u>P</u>**opulation surveys

---

#### **1. Census**
*   It is a massive undertaking to contact every member of the population to collect demographic, economic, and social data.
*   It is taken at regular intervals, usually every 10 years, and provides the essential *denominator* needed to calculate various health rates.
*   *Limitation:* Requires vast preparation, and full results are usually not available quickly.

#### **2. Registration of Vital Events**
*   Keeps a continuous check on demographic changes by recording live births, deaths, fetal deaths, marriages, divorces, and adoptions.
*   **The Central Births and Deaths Registration Act, 1969:** Makes it compulsory to register births and deaths within **21 days** uniformly all over India. 
*   *Limitation:* Data is often deficient regarding accuracy and completeness due to illiteracy and ignorance.

#### **3. Sample Registration System (SRS)**
*   Initiated in India in the mid-1960s to overcome the deficiencies of civil registration and provide reliable estimates of birth and death rates.
*   It is a **dual-record system** consisting of:
    1.  *Continuous enumeration* of births and deaths by a resident part-time enumerator.
    2.  *Independent six-monthly retrospective survey* by a full-time investigator-supervisor.

#### **4. Notification of Diseases**
*   Historically the first health information subsystem, its primary purpose is to effect early prevention and control of disease outbreaks.
*   Under the International Health Regulations (IHR), **cholera, plague, and yellow fever** are statutorily notifiable to the WHO in Geneva.
*   *Limitation:* Suffers from massive under-reporting and atypical/subclinical cases constantly escape notification.

#### **5. Hospital Records**
*   Provides highly relevant clinical information such as geographic sources of patients, age/sex distribution, and the cost of hospital care.
*   *Limitation:* Represents only the **"tip of the iceberg"** because it completely misses subclinical cases and only includes individuals who actively seek medical care.

#### **6. Disease Registers**
*   A register requires that a permanent record be established and patients be actively followed up.
*   Used primarily for chronic diseases like cancer, stroke, myocardial infarction, blindness, and congenital defects. 

#### **7. Record Linkage**
*   The process of bringing together records relating to one individual (or family) originating from different times or places (e.g., birth, marriage, sickness absence, hospital admission).
*   Highly suitable for studying associations between diseases, though practically difficult due to the sheer volume of data.

#### **8. Epidemiological Surveillance**
*   Yields considerable morbidity and mortality data through active control programs.
*   Examples include national disease control programs against malaria, tuberculosis, and leprosy.

#### **9. Other Health Service Records**
*   Records from outpatient departments, Primary Health Centres (PHCs), MCH centers, and school health records.
*   Useful for obtaining specific subgroup data like birth weight, child growth, and immunization status.

#### **10. Environmental Health Data**
*   Provides data on environmental hazards such as air, water, and noise pollution, harmful food additives, and industrial toxicants.
*   Helps quantify factors that are causative of disease.

#### **11. Health Manpower Statistics**
*   Maintained by state medical, dental, and nursing councils.
*   Tracks the number of physicians, dentists, pharmacists, and nurses by age, sex, specialty, and place of work.

#### **12. Population Surveys**
*   Because routine statistics do not provide all information about health and disease, surveys are required for "community diagnosis".
*   Includes health interview (face-to-face) surveys, health examination surveys, and mailed questionnaires.

---

### **Summary of Key Data Sources**

| Source | Primary Output / Use | Major Limitation |
| :--- | :--- | :--- |
| **Census** | Demographic data, denominator for health rates | Slow to compile, done only every 10 years |
| **Vital Registration** | Birth and death tracking | Incomplete/under-reporting in rural areas |
| **SRS** | Highly reliable birth, death, and infant mortality rates | Sample-based, not a complete count |
| **Hospital Records** | Clinical profiles, bed occupancy rates | Selective data (only tip of the iceberg) |
| **Notification** | Early detection of epidemics | Subclinical and atypical cases missed |

> [!warning] Diagram Alert
> Flowchart showing the integration of various sources of health information (Census, SRS, Hospital Records, Surveillance) feeding into a central National Health Information System for policy decision-making.

### **Clinical Relevance**
For a medical officer placed at a Primary Health Centre (PHC), extracting local health information through **epidemiological surveillance** and **notification** is critical. If a sudden spike in fever cases is noticed in hospital records, matching this with environmental health data (e.g., recent water logging) and notifying the district authorities allows for rapid public health intervention before the outbreak turns into a full-scale epidemic.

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
