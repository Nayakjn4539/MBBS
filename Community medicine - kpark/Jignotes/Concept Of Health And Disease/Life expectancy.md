---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 15.3
---

# Life expectancy

### Definition
**Life Expectancy** (or Expectation of Life) is defined as the *average number of years that will be lived by those born alive into a population if the current age-specific mortality rates persist*. 
#marrow
>[!Think]
>Why is Life Expectancy a mortality indicator while HALE is not?
>QID 273271

### Key Characteristics & Significance
*   **Positive Health Indicator:** Unlike most mortality rates that measure death and disease, life expectancy is a *positive* mortality indicator and a recognized global health indicator.
*   **Measure of Development:** It is widely regarded as one of the best indicators of a country's overall socio-economic development and quality of life.
*   **Calculation Method:** It is worked out using the **Life Table method**, which summarizes the mortality experience at all ages of life.
*   **Independent of Demographics:** It is *not* affected by the age and sex distribution of the population, making it excellent for comparing different countries or time periods.
*   **Data Source:** It is typically obtainable at 10-yearly intervals during census years, measuring health on a long-term basis.

### Types of Life Expectancy
1.  **Life Expectancy at Birth (LE0):** The most frequently used metric. However, it is highly influenced by the Infant Mortality Rate (IMR) in regions where infant deaths are high. 
2.  **Life Expectancy at Age 1 (LE1):** Excludes the influence of infant mortality, giving a clearer picture of survival beyond the vulnerable first year.
3.  **Life Expectancy at Age 5:** Excludes the influence of overall child (under-5) mortality.

### Role in Composite Health Indices
Life expectancy is a core component used to calculate broader international health and development indices.

| Feature | Human Development Index (HDI) | Physical Quality of Life Index (PQLI) |
| :--- | :--- | :--- |
| **Component Used** | Life Expectancy at **Birth** | Life Expectancy at **Age 1** |
| **Other Components** | Income, Knowledge (Schooling) | Infant Mortality Rate, Literacy Rate |
| **Score Range** | 0 to +1 | 0 to 100 |

### Variations: Quality-Adjusted Life Expectancy
Because merely living longer does not guarantee living *well*, epidemiologists use modified indices to measure the quality of those surviving years:
*   <u>**Sullivan's Index (Disability-Free Life Expectancy - DFLE):**</u> Calculated by subtracting the probable duration of bed disability and inability to perform major activities from the total life expectancy.
*   <u>**HALE (Health-Adjusted Life Expectancy):**</u> Represents the equivalent number of years in *full health* that a newborn can expect to live, based on current rates of ill-health and mortality. 

> [!warning] Diagram Alert
> Flowchart showing the calculation of Life Expectancy using the Life Table method, culminating in HALE and Sullivan's Index adjustments

### 🧠 Mnemonic to Remember Life Expectancy Facts
**S M I L E**
*   **S** – **S**ocio-economic development indicator
*   **M** – **M**ortality indicator (but a *Positive* one!)
*   **I** – **I**MR heavily influences it at birth
*   **L** – **L**ife table method is used for calculation
*   **E** – **E**xcludes infant deaths if calculated at Age 1

### 🏥 Clinical & Public Health Relevance
*   **Epidemiological Transition:** As a country's life expectancy increases, its disease burden shifts dramatically. The major causes of morbidity and mortality transition from communicable, maternal, and perinatal infections to chronic, non-communicable diseases (NCDs) like cardiovascular disease, stroke, and cancer.
*   **Geriatric Care Needs:** An increasing life expectancy results in an aging population. This necessitates a shift in health policy to expand geriatric services, manage chronic disabilities, and address degenerative diseases.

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
