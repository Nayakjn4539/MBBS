---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 564
---

# Sources of health Information

### <u>Sources of Health Information</u>

To effectively manage and evaluate health services, a continuous flow of reliable and up-to-date data is required. Health information systems rely on multiple sources to generate this data. 

**Mnemonic to remember the 12 key sources:** 
> **<u>C</u>**razy **<u>R</u>**abbits **<u>S</u>**ing **<u>N</u>**oisily, **<u>H</u>**opping **<u>D</u>**own **<u>R</u>**oads, **<u>E</u>**ating **<u>P</u>**lenty **<u>E</u>**xtra **<u>M</u>**angoes **<u>N</u>**ow!

1. **C** – **C**ensus
2. **R** – **R**egistration of vital events
3. **S** – **S**ample Registration System (SRS)
4. **N** – **N**otification of diseases
5. **H** – **H**ospital records
6. **D** – **D**isease registers
7. **R** – **R**ecord linkage
8. **E** – **E**pidemiological surveillance
9. **P** – **P**opulation surveys
10. **E** – **E**nvironmental health data
11. **M** – **M**anpower statistics
12. **N** – **N**on-quantifiable information

---

#### 1. Census
*   **Definition & Frequency:** The total process of collecting, compiling, and publishing demographic, economic, and social data of all persons in a defined territory. In India, it is conducted at regular intervals of **10 years**.
*   **Significance:** It is the supreme source of health information, providing the total count of the population and its breakdown by age and sex. It forms the essential baseline (denominator) needed to compute vital statistical rates.
*   **Limitation:** It takes vast preparation, and full results are usually not available quickly.

#### 2. Registration of Vital Events
*   **Concept:** Keeps a continuous check on demographic changes by registering events like live births, deaths, fetal deaths, marriages, and divorces.
*   **Legislation:** Governed by the **Central Births and Deaths Registration Act, 1969**.
*   **Time Limit:** Registration of births and deaths is compulsory within **21 days** all over India.

#### 3. Sample Registration System (SRS)
*   **Purpose:** Initiated in the mid-1960s in India because civil registration was deficient, aiming to provide reliable estimates of birth and death rates at National and State levels.
*   **Methodology:** It is a **dual-record system** consisting of:
    *   Continuous enumeration of births and deaths by a resident enumerator.
    *   An independent retrospective half-yearly survey by an investigator-supervisor.

#### 4. Notification of Diseases
*   **Objective:** The primary purpose is to effect the prompt prevention and control of infectious diseases.
*   **International Health Regulations (IHR):** Diseases statutorily notifiable to the WHO include **Cholera, Plague, and Yellow Fever**. 
*   **Limitations:** It only covers a small part of total sickness due to under-reporting and missed subclinical/atypical cases.

#### 5. Hospital Records
*   **Utility:** Provides valuable information on hospital care activities, geographic sources of patients, age/sex distribution of diseases, and duration of hospital stay.
*   **Limitations (The "Tip of the Iceberg"):** Hospital data only represent those who seek medical care, ignoring mild and subclinical cases in the community. It lacks a defined denominator (population at risk).

#### 6. Disease Registers
*   **Concept:** Goes beyond simple notification; it requires establishing a permanent record, following up with cases, and preparing basic statistical tabulations on frequency and survival.
*   **Application:** Useful for tracking chronic conditions (like stroke, cancer, congenital defects) and endemic diseases (like Tuberculosis and Leprosy).

#### 7. Record Linkage
*   **Definition:** The process of bringing together records relating to one individual (or family) that originate in different times or places (e.g., linking birth, sickness, and death records).
*   **Relevance:** Excellent for studying associations between diseases, though the high volume of data makes it challenging for developing countries to implement widely.

#### 8. Epidemiological Surveillance
*   **Mechanism:** Special surveillance systems set up alongside national disease control programs (e.g., Malaria, Polio, TB) to report the occurrence of new cases and track control efforts.

#### 9. Population Surveys
*   **Purpose:** Since routine statistics do not provide all information about community health, cross-sectional or longitudinal surveys are used to fill the gaps.
*   **Types:** Health interview (face-to-face) surveys, Health examination surveys, Health records surveys, and Mailed questionnaire surveys.

#### 10. Environmental Health Data
*   **Scope:** Includes statistics on air, water, and noise pollution, industrial toxicants, and inadequate waste disposal. 
*   **Significance:** Helps identify and quantify external factors causative of diseases.

#### 11. Health Manpower Statistics
*   **Scope:** Data concerning the number of physicians, dentists, pharmacists, nurses, and technicians. 
*   **Maintenance:** Records are maintained by state medical/nursing councils and the Directorates of Medical Education.

#### 12. Non-Quantifiable Information
*   **Concept:** Health planners also require non-statistical multi-disciplinary inputs, including information on health policies, health legislation, procedures, technology, and public attitudes.

---

### <u>Comparative Table: Key Sources vs. Limitations</u>

| Source of Information | Major Advantage / Use | Key Limitation |
| :--- | :--- | :--- |
| **Census** | Provides the ultimate population denominator. | Results take years to compile and publish. |
| **Registration of Vital Events** | Continuous, legal tracking of births & deaths. | Gross under-reporting in rural/illiterate areas. |
| **Notification of Diseases** | Early warning system for disease outbreaks. | Subclinical/atypical cases are totally missed. |
| **Hospital Records** | Readily available clinical & morbidity data. | Lacks a defined population denominator (Tip of Iceberg). |
| **Record Linkage** | Links past and present health events of an individual. | Overwhelming volume of data to manage. |

---

> [!warning] Diagram Alert
> A flowchart showing the flow of Health Information Data. The central node is "Health Information System", with arrows branching out to "Population-based sources" (Census, Surveys, SRS) and "Institution-based sources" (Hospital records, Notification, Registers, Manpower)

**Clinical & Public Health Relevance:** 
Data collection is not merely an academic exercise; it is the *eyes and ears* of a public health administrator. Without proper health information mapping through these sources, allocating healthcare resources or detecting a sudden epidemic would be like sailing a ship without a compass.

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
