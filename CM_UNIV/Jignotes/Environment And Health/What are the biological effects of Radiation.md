---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 444
---

# What are the biological effects of Radiation

### **Classification of Biological Effects of Radiation**

The biological effects of radiation are broadly divided into two main categories based on who is affected: **Somatic effects** and **Genetic (Hereditary) effects**. 

> [!warning] Diagram Alert
> A hierarchical flowchart classifying the Biological Effects of Radiation into Somatic Effects (subdivided into Immediate and Delayed) and Genetic Effects (subdivided into Chromosome mutations and Point mutations)

#### **1. Somatic Effects**
These effects become manifest directly within the lifespan of the exposed individual. They are further sub-classified into immediate and delayed effects.

*   **Immediate (Acute) Effects:** 
    *   Radiation sickness.
    *   Acute radiation syndrome.
    *   Acute burns, dermatitis, and blood dyscrasias.
*   **Delayed (Chronic) Effects:** 
    *   *Leukaemia*.
    *   *Carcinogenesis* (Malignant disease is the most important delayed somatic effect).
    *   *Foetal developmental abnormalities*.
    *   *Shortening of life*.

> **💡 Mnemonic to remember Delayed Somatic Effects:**
> **L**ittle **C**ats **F**ear **S**nakes
> **L**eukaemia, **C**arcinogenesis, **F**oetal abnormalities, **S**hortening of life.

#### **2. Genetic (Hereditary) Effects**
These effects do not manifest in the exposed individual but affect their remote offspring/descendants. Genetic effects result from injury to chromosomes.
*   **Chromosome mutations:** Associated with sterility.
*   **Point mutations:** Direct alterations affecting the genes.

---

### **Stochastic vs. Non-Stochastic Effects**

Radiological effects can also be categorized based on the probability and severity of the dose received:

| **Feature** | **Stochastic Effects** | **Non-Stochastic (Deterministic) Effects** |
| :--- | :--- | :--- |
| *Definition* | The *probability* of an effect occurring is a function of the dose. | The *severity* of the effect varies directly with the dose. |
| *Threshold* | Occurs without a threshold dose (any dose carries a risk). | A threshold dose usually exists. |
| *Example* | Carcinogenesis, Genetic mutations. | Acute radiation sickness, skin burns, cataracts. |

---

### **Biological Response to High Doses of Radiation**

Exposure to high doses of radiation over a short period produces acute effects, often leading to **Acute Radiation Syndrome**, which destroys specific organ systems based on the dose received:

1.  **< 5 rad:** No immediate observable effects.
2.  **5 to 50 rad:** Slight blood changes can be detected by medical evaluations. 
3.  **50 to 150 rad:** Slight blood changes noted; symptoms like nausea, fatigue, and vomiting are likely.
4.  **150 to 1,100 rad:** Severe blood changes and immediate symptoms. At **300-500 rad**, approximately 50% of exposed individuals will die within 60 days without intensive medical care due to the *destruction of blood-forming organs (bone marrow)*, making them highly susceptible to infection.
5.  **1,100 to 2,000 rad:** The probability of death increases to 100% within one to two weeks. The *gastrointestinal (GI) system is destroyed*. 
6.  **> 2,000 rad:** Death is an absolute certainty. The *central nervous system* (brain and muscles) fails. Medical care is for comfort only.

---

### **Clinical & Public Health Relevance**

*   **Occupational Hazards:** Workers in mining, welding, or radiography are at high risk. For instance, uranium miners are highly susceptible to developing lung cancer due to the chronic inhalation of radioactive dust. 
*   **Medical Exposure:** The greatest man-made source of radiation exposure to the general population is medical and dental X-rays. Radiologists show a significantly higher rate of leukaemia due to repeated chronic exposure.
*   **Foetal Vulnerability:** The nervous system is highly sensitive to radiation during neural development. Pregnant women and children are extremely prone to radiation hazards; exposure to intrauterine X-rays significantly increases mortality rates from leukaemia, neoplasms, and microcephaly in the offspring. Elective X-rays should be strictly avoided in pregnant women.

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
