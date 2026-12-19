---
status: pending
tags: []
subject: Community medicine
topic: Sustainable Developmental Goals
up: 436
---

# Mention four health - related millennium development goals

### <u>**Health-Related Millennium Development Goals (MDGs)**</u>

The Millennium Development Goals (MDGs) were a set of 8 global goals adopted in 2000 with a baseline year of 1990 and a target deadline of 2015. While three of the eight goals were *directly* related to health, others contained crucial health-specific indicators. 

The four major health-related MDGs for India are outlined below:

**1. Goal 4: Reduce Child Mortality**
*   **Target:** Reduce the under-five mortality rate (U5MR) by **two-thirds** between 1990 and 2015.
*   **Key Health Indicators:**
    *   Under-five mortality rate (U5MR).
    *   Infant mortality rate (IMR).
    *   Proportion of 1-year-old children immunized against measles.

**2. Goal 5: Improve Maternal Health**
*   **Target:** Reduce the Maternal Mortality Ratio (MMR) by **three-quarters** between 1990 and 2015.
*   **Key Health Indicators:**
    *   Maternal Mortality Ratio (MMR).
    *   Proportion of births attended by skilled health personnel.

**3. Goal 6: Combat HIV/AIDS, Malaria, and Other Diseases**
*   **Target:** Have halted by 2015 and begun to reverse the spread of HIV/AIDS, the incidence of malaria, tuberculosis (TB), and other major diseases.
*   **Key Health Indicators:**
    *   HIV prevalence among young people (15-24 years).
    *   Condom use rate and contraceptive prevalence.
    *   Prevalence and death rates associated with malaria and tuberculosis.
    *   Proportion of TB cases detected and cured under Directly Observed Treatment, Short-course (DOTS).

**4. Goal 1: Eradicate Extreme Poverty and Hunger** *(Indirect but features vital health indicators)*
*   **Target:** Halve the proportion of people who suffer from hunger by 2015.
*   **Key Health Indicators:**
    *   Prevalence of **underweight children** under five years of age.
    *   Proportion of the population below the minimum level of dietary energy consumption.

*(Note: **Goal 7: Ensure Environmental Sustainability** is also frequently cited as a health-related goal because it targets sustainable access to safe drinking water and basic sanitation, which directly impact the communicability of water-borne diseases).*

---

### <u>**Summary Table: Targets at a Glance**</u>

| MDG | Core Objective | Key Health Target (1990–2015) |
| :--- | :--- | :--- |
| **Goal 1** | Eradicate Poverty & Hunger | Halve the proportion of hungry/underweight populations |
| **Goal 4** | Reduce Child Mortality | Reduce Under-5 Mortality Rate (U5MR) by **2/3rd** |
| **Goal 5** | Improve Maternal Health | Reduce Maternal Mortality Ratio (MMR) by **3/4th** |
| **Goal 6** | Combat Major Diseases | Halt and reverse the spread of HIV, Malaria & TB |

---

### <u>**Mnemonic to Remember Health-Related MDGs**</u>

**"<u>C</u>razy <u>M</u>onkeys <u>H</u>ate <u>P</u>eas"**
*   **C**razy = **C**hild mortality reduction (Goal 4)
*   **M**onkeys = **M**aternal health improvement (Goal 5)
*   **H**ate = **H**IV, Malaria, TB (Goal 6)
*   **P**eas = **P**overty & Hunger eradication (Goal 1)

---

### <u>**Clinical & Public Health Relevance**</u>

*   **Integration of Care:** The MDGs heavily shaped India's national health trajectory, driving the shift from isolated vertical health interventions to integrated holistic approaches like the **Reproductive and Child Health (RCH)** program and the **National Rural Health Mission (NRHM)**.
*   **The Paradigm Shift:** The MDGs expired in 2015 and successfully paved the way for the broader **Sustainable Development Goals (SDGs)** (2016–2030). Instead of fragmented health goals, the SDGs consolidated all health targets under a single, overarching umbrella: **SDG 3 (Ensure healthy lives and promote well-being for all at all ages)**. 

> [!warning] Diagram Alert
> Flowchart showing the timeline and transition of the 8 Millennium Development Goals (focusing on maternal and child health indicators) to the 17 Sustainable Development Goals (consolidated under SDG 3) within the Indian Public Health System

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
