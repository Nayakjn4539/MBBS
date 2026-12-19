---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 28
---

# Indicators of Human Development Index

### **Human Development Index (HDI) and its Indicators**

The **Human Development Index (HDI)** is a composite index that evaluates a country's average achievements in three basic dimensions of human development. It moves beyond just economic growth (per capita income) to provide a more comprehensive picture of human life and societal well-being.

HDI values range between **0 to 1**. 

#### **The Three Core Dimensions and their Indicators**

To calculate the HDI, three primary dimensions are measured using specific indicators:

**1. Longevity (Health Dimension)**
*   **Indicator:** _<u>Life expectancy at birth</u>_.
*   **Significance:** Reflects the ability to lead a long and healthy life. It is heavily influenced by infant and child mortality rates, nutrition, and healthcare access.

**2. Knowledge (Education Dimension)**
*   **Indicators:** 
    *   _<u>Mean years of schooling</u>_ (for adults aged 25 years and older).
    *   _<u>Expected years of schooling</u>_ (for children of school-entering age).
*   **Significance:** Reflects the ability to acquire knowledge, access to education, and literacy. 

**3. Standard of Living (Income Dimension)**
*   **Indicator:** _<u>Gross National Income (GNI) per capita</u>_ in purchasing power parity (PPP) in US Dollars.
*   **Significance:** Measures the ability to achieve a decent standard of living and purchasing power. Income is treated as a proxy for the resources needed for a decent life.

---

**Mnemonic to remember HDI Dimensions:** 
Just remember the word **KIL**ler HDI!
*   **K** – **K**nowledge (Schooling)
*   **I** – **I**ncome (GNI per capita)
*   **L** – **L**ongevity (Life Expectancy)

---

> [!warning] Diagram Alert
> Flowchart showing the three pillars: Longevity (Life Expectancy), Knowledge (Mean & Expected Schooling), and Standard of Living (GNI per capita) converging into the final Human Development Index (HDI) score

#### **Goalposts for HDI Calculation**

To transform the raw indicators into indices (scaled between 0 and 1), minimum and maximum values (goalposts) are established. 

| **Dimension** | **Indicator** | **Minimum Value** | **Maximum Value** |
| :--- | :--- | :--- | :--- |
| **Longevity** | Life expectancy at birth | 20 years | 85 years |
| **Knowledge** | Mean years of schooling | 0 years | 15 years |
| | Expected years of schooling | 0 years | 18 years |
| **Income** | GNI per capita (PPP US$) | $100 | $75,000 |

*Data based on standard UNDP goalposts.*

#### **Calculation of HDI**
The HDI is the **geometric mean** of the three normalized dimension indices. 
*   **Formula:** $HDI = \sqrt{Life Expectancy Index \times Education Index \times Income Index}$

#### **Interpretation and HDI Categories**

Countries are ranked into four tiers based on their HDI score:
1.  **Very High Human Development:** $\ge 0.800$ (e.g., Norway, Switzerland)
2.  **High Human Development:** $0.700 - 0.799$
3.  **Medium Human Development:** $0.550 - 0.699$ *(India falls into this category, e.g., HDI = 0.640 or 0.645 in recent indices)*
4.  **Low Human Development:** $< 0.550$ (e.g., Niger)

#### **Public Health & Clinical Relevance**
*   **Beyond Economics:** The HDI proves that economic prosperity does not automatically translate to better health or education. Two countries with the exact same per capita income can have drastically different HDI values based on how they invest in healthcare and schools.
*   **Targeting Interventions:** By breaking down the HDI into its three indices, health administrators can identify whether a country’s specific lag is due to poor health outcomes (requiring medical and public health interventions) or poor educational/economic systems.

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
