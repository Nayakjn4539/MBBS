---
status: pending
tags: []
subject: Community medicine - kpark
topic: Medicine And Social Sciences
up: 140.05
Date: 2026-05-13
Time: 02:40
video link:
---
# Poverty
**Poverty and Poverty Line** The **Poverty Line** refers to the cut-off point of income below which people are unable to purchase food sufficient to meet their basic daily nutritional requirements.

**Criteria for Below Poverty Line (BPL):**

- **Based on Caloric Intake:**
    - **Rural areas:** Per capita daily caloric intake < _2400 Kcal_.
    - **Urban areas:** Per capita daily caloric intake < _2100 Kcal_.
- **Based on Income (World Bank Criteria):**
    - **Extreme poverty:** Living on < _$1.25_ (or $1.90 in newer guidelines) per person per day.
    - **Moderate poverty:** Living on < _$2.00_ per person per day.

**Types of Poverty**

1. **Absolute Poverty:** A set standard which is consistent over time and between countries (e.g., severe deprivation of basic human needs).
2. **Relative Poverty:** Being defined as living below some relative poverty threshold compared to the rest of the society.

**Measurement of Poverty**

- **Multidimensional Poverty Index (MDPI):** This index has replaced the older Human Poverty Index (HPI). It is an international measure of acute poverty based on three dimensions, which are measured using 10 indicators:
    1. _Health:_ Child mortality, Nutrition.
    2. _Education:_ Years of schooling, School attendance.
    3. _Standard of Living:_ Cooking fuel, toilet, water, electricity, floor, assets.
- **Human Poverty Index (HPI):** Measures deprivation in the three essential elements of human life:
    - _Longevity:_ Probability at birth of not surviving to age 40.
    - _Knowledge:_ Adult illiteracy rate.
    - _Decent standard of living:_ Un-weighted average of the percentage of the population without access to safe water and the percentage of underweight children.

**Clinical & Social Relevance: Impact of Poverty on Health** Poverty is the single biggest cause of death, disease, and suffering globally.

- **Diseases of Poverty:** These are diseases that are more prevalent among the poor than among wealthier populations.
    - _Primary diseases:_ HIV/AIDS, Malaria, and Tuberculosis.
    - _Additional diseases:_ Measles, Pneumonia, and Diarrheal diseases.
- **The Vicious Cycle:** Poverty means less access to food, clean water supply, sanitation, vaccination, and medical care. This results in physical weakness, malnutrition, and disease, which in turn reduces economic productivity and earning capacity, ultimately driving the individual further into poverty.

**Poverty Alleviation Programs in India** The government has launched multiple interventions to increase purchasing power, provide basic services, and devise a social security system:

- **Food Security Programs:**
    - _Antyodaya Anna Yojana:_ Provides 35 kg of wheat and rice at highly subsidized rates to the poorest among BPL families.
    - _Public Distribution System (PDS):_ Ensures equitable food distribution of essential articles.
- **Wage Employment Programs:**
    - _National Rural Employment Guarantee Act (NREGA):_ Guarantees 100 days of wage employment in a year to a rural household whose adults volunteer to do unskilled manual work.
    - _Jawahar Rozgar Yojana (JRY)_.
- **Self-Employment Programs:**
    - _Integrated Rural Development Program (IRDP):_ Targets agricultural laborers, small cultivators, and artisans to provide resources, bank loans, and subsidies.
- **Social Security Programs:**
    - _National Old Age Pension Scheme (NOAPS):_ Pension to people aged 60 years and above.
    - _National Family Benefit Scheme (NFBS):_ Financial assistance to a family if the primary breadwinner dies.

**Global Targets**

- **Millennium Development Goal (MDG) 1:** Eradicate extreme poverty and hunger by 2015.
- **Sustainable Development Goal (SDG) 1:** End poverty in all its forms everywhere.

_Mnemonic for MDPI Dimensions:_ Remember: **H.E.S.** poor! **H**ealth **E**ducation **S**tandard of living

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
