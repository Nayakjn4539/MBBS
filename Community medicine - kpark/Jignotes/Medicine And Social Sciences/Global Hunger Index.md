---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 140.01
Date: 2026-05-12
Time: 15:14
video link:
---
The **Global Hunger Index (GHI)** is a comprehensive tool designed to measure and track hunger at the global, regional, and national levels. Calculated annually by the International Food Policy Research Institute, the index is used to highlight both successes and failures in worldwide hunger reduction. 

**Indicators and Methodology**
The GHI score is calculated by combining multiple equally weighted indicators into a single index. Originally, the index was calculated using three main indicators:
1. **Undernourishment:** The proportion of the population that is undernourished, reflecting insufficient calorie intake.
2. **Child Underweight:** The proportion of children under the age of five who have a low weight for their age (which reflects wasting, stunted growth, or both).
3. **Child Mortality:** The mortality rate of children under the age of five, which partially reflects the fatal synergy of inadequate food intake and unhealthy environments. 

In its newer editions (such as the 16th edition), the "Child undernutrition" component is further divided to provide a more precise picture, making it a composite of **four indicators** with specific weightages:
*   **Inadequate food supply (Undernourishment):** Carries a **1/3 weight**.
*   **Child Wasting:** The percentage of children under five who have a low weight for their height, carrying a **1/6 weight**.
*   **Child Stunting:** The percentage of children under five who have a low height for their age, carrying a **1/6 weight**.
*   **Under-5 Mortality Rate:** Carries a **1/3 weight**.

**The Scoring Scale**
The GHI places countries on a **100-point scale**, where **0 is the best possible score (indicating absolutely no hunger) and 100 is the worst**. While neither of these extremes is usually reached in practice, they provide a strict mathematical boundary:
*   A score of **0** would mean that absolutely no one in the country is undernourished, no children under five are wasted or stunted, and no children die before their fifth birthday.
*   A score of **100** would mean the entire population is undernourished, every child under five suffers from wasting and stunting, and no child survives past their fifth birthday.

Based on their scores, countries are categorized into different severity levels to help policymakers assess the urgency of the problem:
*   **< 10.0:** Low
*   **10.0 - 19.9:** Moderate
*   **20.0 - 34.9:** Serious
*   **35.0 - 49.9:** Alarming
*   **$\ge$ 50.0:** Extremely alarming

**GHI in the Context of India**
India's performance on the Global Hunger Index has been closely monitored over the years. Using the older three-indicator formula, India's GHI for the year 2014 was calculated as **17.8**, based on 17.0% undernourishment, 30.7% child underweight, and 5.6% child mortality.

More recently, in the **2024 Global Hunger Index, India received a score of 27.3**, which places the country in the **"serious"** category of hunger. This 2024 score is derived from the following values:
*   **13.7%** of the population is undernourished.
*   **35.5%** of children under five are stunted.
*   **18.7%** of children under five are wasted.
*   **2.9%** of children die before their fifth birthday.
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
