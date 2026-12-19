---
status: Exam
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 14
---

# Human development Index

### Human Development Index (HDI)

The **Human Development Index (HDI)** is a composite index that measures the overall achievements in a country based on three basic dimensions of human development. It provides a more comprehensive picture of human life and societal development than simply looking at economic growth or income alone. 

#### Core Dimensions and Indicators
The HDI focuses on three primary dimensions, which are evaluated using specific indicators:

1.  <u>**Longevity (Health):**</u> Measured by **Life expectancy at birth**.
2.  <u>**Knowledge (Education):**</u> Measured by a combination of:
    *   **Mean years of schooling** (for adults aged 25 years and above).
    *   **Expected years of schooling** (for children of school-entering age).
3.  <u>**Decent Standard of Living (Income):**</u> Measured by **Gross National Income (GNI) per capita** at Purchasing Power Parity (PPP) in US Dollars.

**Mnemonic to remember HDI Dimensions:** 
Just remember that HDI is ready to **"KIL"** underdevelopment!
*   **K** - **K**nowledge (Schooling)
*   **I** - **I**ncome (GNI per capita)
*   **L** - **L**ongevity (Life expectancy at birth)

#### HDI Goalposts (Maximum and Minimum Values)
To calculate the dimension indices, specific maximum and minimum values (goalposts) are set to transform the indicators into indices between 0 and 1.

| **Dimension / Indicator** | **Maximum Value** | **Minimum Value** |
| :--- | :--- | :--- |
| **Life Expectancy at Birth** | 85.0 years | 20.0 years |
| **Mean Years of Schooling** | 15.0 years | 0 years |
| **Expected Years of Schooling** | 18.0 years | 0 years |
| **GNI per Capita (PPP US$)** | $75,000 | $100 |

*(Note: Maximum values reflect the highest observed values in time series, while minimum values represent subsistence levels).*

#### Calculation of HDI
The calculation of the HDI involves two main steps:

**Step 1: Creating the Dimension Indices**
Each dimension index is calculated using the following formula:
$$Dimension\ Index = \frac{Actual\ Value - Minimum\ Value}{Maximum\ Value - Minimum\ Value}$$
*(For education, this formula is applied to both sub-components, and their geometric mean is taken to form the Education Index).*

**Step 2: Aggregating the Sub-indices**
The final HDI is the **geometric mean** of the three dimension indices:
$$HDI = \sqrt{Life\ Expectancy\ Index \times Education\ Index \times Income\ Index}$$

> [!warning] Diagram Alert
> Flowchart illustrating the three dimensions (Knowledge, Income, Longevity) and their respective indicators feeding into the mathematical geometric mean formula to produce the final Human Development Index score.

#### Interpretation and Categories
The HDI values range strictly between **0 and 1**. Countries are classified into four tiers of human development based on their score:
*   **Very High Human Development:** $\ge 0.800$
*   **High Human Development:** $0.700 - 0.799$
*   **Medium Human Development:** $0.550 - 0.699$
*   **Low Human Development:** $< 0.550$

**India's Status:** India falls in the **Medium** human development category, with HDI scores historically hovering around **0.609 to 0.647** (ranking around 129-134 out of 188+ countries depending on the survey year).

#### HDI vs. Physical Quality of Life Index (PQLI)
It is highly crucial for exams to differentiate between HDI and PQLI, as both are composite health and development indices:

| **Feature** | **Human Development Index (HDI)** | **Physical Quality of Life Index (PQLI)** |
| :--- | :--- | :--- |
| **Longevity Indicator** | Life expectancy *at birth* | Life expectancy *at age 1* |
| **Education Indicator** | Expected & Mean years of schooling | Adult Literacy rate |
| **Economic Indicator** | GNI per capita (Income included) | Infant Mortality Rate (Income *excluded*) |
| **Scale/Range** | 0 to 1 | 0 to 100 |

#### Public Health Relevance
*   **Resource Allocation:** HDI helps policymakers identify regions lagging in health, education, or economy, guiding equitable fund distribution and targeted public health interventions.
*   **True Reflection of Welfare:** By focusing on areas *beyond income* and treating income merely as a proxy for a decent standard of living, HDI gives a much more comprehensive picture of human life and societal health than purely economic metrics like GDP.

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
