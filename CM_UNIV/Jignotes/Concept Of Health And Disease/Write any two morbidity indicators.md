---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 24
---

# Write any two morbidity indicators

### **Morbidity Indicators**

Morbidity indicators are essential metrics used to measure the burden of ill-health and the extent of the disease load in a community. Because mortality data alone can be misleading and tends to overlook the "hidden part of the iceberg" (subclinical or inapparent conditions), morbidity rates are utilized to supplement mortality data for a more accurate health profile.

Here are **two major morbidity indicators** used to assess ill health:

#### **1. Incidence and Prevalence Rates**
This is the most fundamental and widely used metric for measuring disease frequency in a community.
*   ***<u>Incidence</u>***: Measures the rate at which **new cases** of a specific disease occur in a defined population during a specified period of time. It is generally used to track acute conditions and indicates the speed at which a disease is spreading. 
*   ***<u>Prevalence</u>***: Measures the total number of **all current cases (both old and new)** existing at a given point in time (*point prevalence*) or over a period of time (*period prevalence*). It is highly useful for tracking chronic conditions.

#### **2. Notification Rates**
This refers to the rate at which specific "notifiable" diseases are reported to local or national health authorities.
*   It acts as a primary source of morbidity data, providing early warnings about new occurrences or sudden outbreaks (epidemics) of a disease.
*   While historically established for infectious diseases, the concept of notification has now been expanded to include non-communicable conditions like cancer, congenital malformations, and mental illness.

---

#### **Table: Complete List of Morbidity Indicators**
For a complete exam-ready overview, here is the full list of recognized morbidity indicators:

| S.No. | Morbidity Indicator | Public Health Significance |
| :--- | :--- | :--- |
| **1.** | **Incidence and prevalence** | Primary measures of disease frequency and community burden. |
| **2.** | **Notification rates** | Acts as an early warning system for disease outbreaks. |
| **3.** | **Attendance rates** | Measures the footfall at out-patient departments (OPDs) and health centers. |
| **4.** | **Admission, readmission, and discharge rates** | Evaluates the inpatient hospital load and admission policies. |
| **5.** | **Duration of hospital stay** | Serves as an index of disease severity and healthcare system efficiency. |
| **6.** | **Spells of sickness** | Evaluates morbidity based on absence from work or school. |

---

#### **💡 Mnemonic for Morbidity Indicators**
To easily remember the 6 morbidity indicators, use this funny medical student mnemonic:
**"<u>I</u> <u>N</u>ever <u>A</u>ttend <u>A</u>natomy <u>D</u>uring <u>S</u>ummer"**

*   **I** - **I**ncidence and prevalence rates
*   **N** - **N**otification rates
*   **A** - **A**ttendance rates at OPD
*   **A** - **A**dmission, readmission, and discharge rates
*   **D** - **D**uration of stay in hospital
*   **S** - **S**pells of sickness (absence from work/school)

---

#### **🩺 Clinical & Public Health Relevance**
Morbidity data provides much more comprehensive, accurate, and clinically relevant information on patient characteristics than mortality data alone. For a community physician, these indicators serve as the starting point for etiological studies, help establish priorities for resource allocation, and act as a critical tool for monitoring and evaluating the success of disease control activities.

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
