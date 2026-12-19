---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 8
---

# Classify the indicators of health. Enumerate the mortality

### Classification of Indicators of Health

Health is multidimensional, and its measurement cannot be done using a single parameter. Our understanding of community health requires a comprehensive profile employing various indicators. The indicators of health are broadly classified into the following **12 distinct categories**:

*Mnemonic to remember the classification:* **<u>M</u>**y **<u>M</u>**om **<u>D</u>**oesn't **<u>N</u>**eed **<u>H</u>**eavy **<u>U</u>**mbrellas **<u>I</u>**n **<u>E</u>**xtremely **<u>S</u>**unny **<u>H</u>**ot **<u>I</u>**ndian **<u>O</u>**utdoors.

1. **M**ortality indicators
2. **M**orbidity indicators
3. **D**isability rates
4. **N**utritional status indicators
5. **H**ealth care delivery indicators
6. **U**tilization rates
7. **I**ndicators of quality of life
8. **E**nvironmental indicators
9. **S**ocio-economic indicators
10. **H**ealth policy indicators
11. **I**ndicators of social and mental health
12. **O**ther indicators

> [!warning] Diagram Alert
> Flowchart classifying the 12 indicators of health branching out from a central "Health Indicators" box

---

### Mortality Indicators

Mortality indicators represent the traditional measures of health status. Even though infectious diseases have been controlled, these rates remain the starting point for evaluating the overall health improvement in a population. 

*Mnemonic for commonly asked mortality indicators:* **<u>C</u>**rude **<u>E</u>**xperts **<u>I</u>**n **<u>C</u>**hild **<u>M</u>**edicine **<u>P</u>**refer **<u>S</u>**urvival **<u>C</u>**ases.
(*Crude death rate, Expectation of life, Infant mortality, Child mortality, Maternal mortality, Proportional mortality, Survival rate, Case fatality rate*).

| S.No. | Mortality Indicator | Description |
| :--- | :--- | :--- |
| **1.** | **Crude Death Rate (CDR)** | Defined as the number of deaths (from all causes) per 1000 estimated mid-year population in one year. |
| **2.** | **Expectation of Life** | The average number of years a person is expected to live if current age-specific mortality rates persist. It is a *positive* health indicator. |
| **3.** | **Infant Mortality Rate (IMR)** | The ratio of deaths under 1 year of age in a given year to the total number of live births in the same year, expressed per 1000 live births. |
| **4.** | **Child Death Rate** | The number of deaths at ages 1-4 years in a given year, per 1000 children in that age group. It specifically excludes infant mortality. |
| **5.** | **Under-5 Proportionate Mortality Rate** | The proportion of total deaths occurring in the under-5 age group. A high rate reflects high birth rates and shorter life expectancy. |
| **6.** | **Maternal (Puerperal) Mortality Rate/Ratio** | Accounts for deaths among women of reproductive age from puerperal causes (complications of pregnancy, childbirth, or postpartum). |
| **7.** | **Disease-Specific Mortality Rate** | Mortality rates computed for specific diseases, such as tuberculosis, cancer, or cardiovascular diseases. |
| **8.** | **Proportional Mortality Rate** | The proportion of all deaths currently attributed to a specific cause, typically expressed per 100 or 1000 total deaths. |
| **9.** | **Case Fatality Rate (CFR)** | The total number of deaths from a specific disease divided by the total number of cases of that disease. It is a proportion usually expressed as a percentage. |
| **10.** | **Adult Mortality Rate** | The probability of dying between the ages of 15 and 60 years per 1000 population. |
| **11.** | **Years of Potential Life Lost (YPLL)** | Based on the years of life lost through premature death. For instance, a 30-year-old dying in an accident loses 45 potential years if the life expectancy is 75. |
| **12.** | **Survival Rate** | The proportion of survivors in a group (e.g., patients) followed over a period (e.g., 5 years). |
| **13.** | **Age-Specific Death Rates** | The total number of deaths occurring in a specific age group per 1000 estimated total population of that exact age group. |
| **14.** | **Adjusted or Standardized Rates** | Age-adjustment removes the confounding effect of different age structures, yielding a single adjusted rate so direct mortality comparisons can be made between two different populations. |

---

### Clinical Relevance

*   **Infant Mortality Rate (IMR):** Clinically and epidemiologically, it is one of the most universally accepted and sensitive indicators of the overall socio-economic condition, health status, and the effectiveness of perinatal care and MCH services in a country.
*   **Case Fatality Rate (CFR):** Used by clinicians to measure the *killing power*, *virulence*, and *pathogenicity* of a specific disease. It is most useful for acute infectious diseases (like food poisoning or cholera) and is the direct complement of the survival rate.
*   **Survival Rate:** Forms the fundamental yardstick for assessing the prognosis and standard of therapy for chronic conditions like cancer.
*   **Expectation of Life:** Highlights the overall level of socio-economic development. An increase in this metric is inferentially regarded as a direct improvement in community health status.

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
