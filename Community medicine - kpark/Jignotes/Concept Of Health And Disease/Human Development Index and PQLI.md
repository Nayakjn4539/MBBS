---
status: pending
tags: []
subject: Community medicine - kpark
topic: Concept Of Health And Disease
up: 8
---
# Human Development Index and PQLI

### Physical Quality of Life Index (PQLI)

The **Physical Quality of Life Index (PQLI)** is a composite index used to measure the quality of life or well-being of a country. It consolidates three indicators to measure the results of social, economic, and political policies rather than just economic growth.

**Components of PQLI**
1.  **[[Indicators of Health\|Infant Mortality Rate (IMR)]]**: The number of infant deaths per 1,000 live births.
2.  **Life Expectancy at age one**: The average number of years a one-year-old child is expected to live.
3.  **Literacy**: Basic literacy in the population above 15 years of age.

**Calculation and Scale**
*   **Scale:** For each component, the performance of individual countries is placed on a scale of **0 to 100**.
    *   **0** represents the absolute worst performance.
    *   **100** represents the absolute best performance.
*   **Formula:** The composite index is calculated by **averaging** the three indicators, giving equal weight to each.
    *   $$PQLI = \frac{(Literacy Index + IMR Index + Life Expectancy Index)}{3}$$
*   **Result:** The final PQLI is also scaled from 0 to 100. The ultimate objective is to attain a PQLI of 100.

**Significance**
*   **Money is not everything:** PQLI does *not* measure economic growth (GNP/GDP). It demonstrates that high income does not always equate to high quality of life.
    *   *Example:* Oil-rich countries in the Middle East may have high per capita incomes but relatively lower PQLIs, whereas places like Kerala (India) or Sri Lanka have low per capita incomes but high PQLIs.
*   It measures the results of social, economic, and political policies.

> **Mnemonic for PQLI:** **L I L**
> *   **L** - **L**iteracy
> *   **I** - **I**nfant Mortality Rate
> *   **L** - **L**ife expectancy at age **1**

***

# Human Development Index (HDI)

**Definition**
The Human Development Index (HDI) is a composite index measuring average achievement in three basic dimensions of human development: a long and healthy life, knowledge, and a decent standard of living. It reflects achievements in the most basic human capabilities and is a more comprehensive measure of socio-economic development than per capita income alone.

---

### Dimensions and Indicators

The HDI combines three dimensions using specific indicators:

1.  **Longevity (Health):** Measured by [[Human Development Index and PQLI\|Life Expectancy at Birth]].
2.  **Knowledge (Education):** Measured by:
    *   **Mean years of schooling** (for adults aged 25 years and older).
    *   **Expected years of schooling** (for children of school-entering age).
3.  **Standard of Living (Income):** Measured by Gross National Income (GNI) per capita in Purchasing Power Parity (PPP) US dollars.

> **Mnemonic for Components:** **KIL**
> *   **K** - **K**nowledge (Education)
> *   **I** - **I**ncome (Standard of Living/GNI)
> *   **L** - **L**ongevity (Life Expectancy)

---

### Calculation Methodology

The HDI is the **geometric mean** of the normalized indices for each of the three dimensions.

**Step 1: Creating Dimension Indices**
Indices are calculated using minimum and maximum values (goalposts) to transform indicators into a value between 0 and 1.
**Formula:**
$$ \text{Dimension Index} = \frac{\text{Actual Value} - \text{Minimum Value}}{\text{Maximum Value} - \text{Minimum Value}} $$

**Goalposts for Calculation (2011/2019 series)**:

| Dimension              | Indicator                        | Minimum Value | Maximum Value |
| :--------------------- | :------------------------------- | :------------ | :------------ |
| **Health**             | Life Expectancy (years) at birth | 20            | 85            |
| **Education**          | Mean years of schooling          | 0             | 15            |
|                        | Expected years of schooling      | 0             | 18            |
| **Standard of Living** | Per capita Income (PPP $)        | 100 $         | 75,000 $      |

**Step 2: Aggregating the Sub-indices**
$$ \text{HDI} = (\text{I}_{\text{Life}} \times \text{I}_{\text{Education}} \times \text{I}_{\text{Income}})^{1/3} $$
*(Note: Income index uses the natural logarithm of values)*.

> [!warning] Diagram Alert
> Flowchart showing the three pillars (Health, Education, Living Standards) feeding into three indices, which then combine via geometric mean to form the HDI

---
### Interpretation of HDI Values

*   **Range:** The HDI value ranges from **0 to +1**.
*   **Significance:**
    *   **0** represents the worst possible performance.
    *   **+1** represents the best possible performance.
*   **Comparison:** It allows for comparison between countries. India currently falls into the **Medium Human Development** category.

**Classification of Countries**:
*   **Low HDI:** < 0.550
*   **Medium HDI:** 0.550 – 0.699
*   **High HDI:** 0.700 – 0.799
*   **Very High HDI:** ≥ 0.800

---

### **Comparison: HDI vs PQLI**

This is a favorite exam topic. Remember the differences clearly:

| Feature | **Human Development Index (HDI)** | **Physical Quality of Life Index (PQLI)** |
| :--- | :--- | :--- |
| **Components** | 1. Life Expectancy at **Birth**<br>2. **Income** (GNI per capita)<br>3. **Knowledge** (Schooling years) | 1. Life Expectancy at **Age 1**<br>2. **Infant Mortality Rate (IMR)**<br>3. **Literacy** Rate |
| **Range** | **0 to 1** | **0 to 100** |
| **Does it include Income?** | **Yes** (Money matters here) | **No** ("Money isn't everything") |
| **Calculation** | Geometric Mean | Average (Arithmetic Mean) |,,

---
### **Public Health Relevance**

*   **Holistic View:** HDI shifts the focus from simple economic growth (GDP) to human well-being. It recognizes that income is a *means* to development, not the *end*.
*   **Policy Tool:** It helps governments and international bodies (like UNDP) identify disparities and allocate resources to health and education sectors, not just industrial growth.
*   **Complementary Index:** The Human Poverty Index (HPI) is complementary to HDI; while HDI measures progress/development, HPI measures deprivation.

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
