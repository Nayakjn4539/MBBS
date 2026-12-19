---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 412
---

# Global hunger index

### **Global Hunger Index (GHI)**

**Definition**
The *Global Hunger Index (GHI)* is a composite tool designed to comprehensively measure and track hunger globally, regionally, and by country. It highlights the successes and failures in hunger reduction efforts and serves as a vital marker for public health and socio-economic development.

**Publishing Agency**
It is calculated and published annually by the **International Food Policy Research Institute (IFPRI)** (in collaboration with Welthungerhilfe and Concern Worldwide). 

**Dimensions and Component Indicators**
Historically based on three parameters, the updated GHI score is calculated using **four component indicators** across three broad dimensions:

1. **Undernourishment:** The proportion of the population whose caloric intake is insufficient (reflects *inadequate food supply*).
2. **Child Stunting:** The proportion of children under five years of age who have a low height for their age (reflects *chronic* undernutrition).
3. **Child Wasting:** The proportion of children under five years of age who have a low weight for their height (reflects *acute* undernutrition).
4. **Child Mortality:** The mortality rate of children under the age of five (partially reflecting the fatal synergy of inadequate food intake and unhealthy environments).

> **💡 Mnemonic to remember GHI Indicators!**
> **<u>U</u>**ncles **<u>S</u>**top **<u>W</u>**asting **<u>M</u>**acaroni!
> *   **<u>U</u>** = **U**ndernourishment
> *   **<u>S</u>** = **S**tunting (Child)
> *   **<u>W</u>** = **W**asting (Child)
> *   **<u>M</u>** = **M**ortality (Child Under-5)

> [!warning] Diagram Alert
> A flowchart showing the three dimensions (Inadequate Food Supply, Child Undernutrition, Child Mortality) branching out into the four indicators (Undernourishment, Wasting, Stunting, U5MR) and their respective weightages combining into the final GHI score

**Scoring and Weightage**
The indicators are combined into a single index on a **100-point scale**. 
*   **0** = The *best* possible score (zero hunger).
*   **100** = The *worst* possible score (extreme hunger across the entire population).

*Weightage distribution:*
*   Undernourishment: **1/3**
*   Child Mortality: **1/3**
*   Child Wasting: **1/6**
*   Child Stunting: **1/6**

**Severity Scale of GHI**
Based on the final score, the severity of hunger in a country is classified into five distinct categories:

| GHI Score Range | Severity Level |
| :--- | :--- |
| **≤ 9.9** | Low |
| **10.0 - 19.9** | Moderate |
| **20.0 - 34.9** | Serious |
| **35.0 - 49.9** | Alarming |
| **≥ 50.0** | Extremely Alarming |

**Indian Context and Current Statistics**
*   According to recent data (GHI 2024), **India has a GHI score of 27.3**, placing the country in the **<u>Serious</u>** category.
*   The breakdown of India's parameters contributing to this score reveals the following:
    *   *Child stunting:* ~35.5%
    *   *Child wasting:* ~18.7%
    *   *Undernourishment:* ~13.7%
    *   *Under-five mortality:* ~2.9%

**Clinical & Public Health Relevance**
*   **Resource Allocation & Policy Making:** The index acts as an early warning system. By identifying whether the primary issue is acute (wasting) or chronic (stunting), governments can tailor interventions like the *Integrated Child Development Services (ICDS)* or *Mid-Day Meal Schemes*.
*   **Tracking Hidden Hunger:** GHI draws attention not just to caloric deficits but to *hidden hunger* (micronutrient deficiencies). High wasting and stunting rates are closely linked to poor diet quality, maternal malnutrition, and recurrent infections within the first 1,000 days of life.
*   **Intersectoral Coordination:** The inclusion of under-5 mortality highlights that tackling hunger goes beyond the agricultural sector's food production. It requires strong integration with health, water, sanitation, and hygiene (WASH) services to break the fatal *malnutrition-infection cycle*.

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
