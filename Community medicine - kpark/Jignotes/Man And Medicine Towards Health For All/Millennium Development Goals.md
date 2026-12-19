---
status: pending
tags: []
subject: Community medicine - kpark
topic: Man And Medicine Towards Health For All
up: 2
---

# Man And Medicine: Towards Health For All > Millennium Development Goals

### Millennium Development Goals (MDGs)

The Millennium Development Goals (MDGs) were a set of 8 goals adopted by **189 countries** at the **United Nations Millennium Summit** in September 2000. They placed health at the heart of development and represented a commitment to reduce poverty and hunger, and tackle ill-health, gender inequality, lack of education, lack of access to clean water, and environmental degradation.

### **Key Framework**
*   **Adoption:** September 2000 by the United Nations.
*   **Baseline Year:** 1990.
*   **Deadline Year:** 2015.
*   **Composition:** 8 Goals, 18 Targets, and 48 Indicators.
*   **Health Relevance:** **3 out of 8 goals**, 8 out of 18 targets, and 18 out of 48 indicators are **directly health-related**.

---

### **The 8 Millennium Development Goals**

| Goal No. | Description |
| :--- | :--- |
| **Goal 1** | **Eradicate extreme poverty and hunger** |
| **Goal 2** | Achieve universal primary education |
| **Goal 3** | Promote gender equality and empower women |
| **Goal 4** | **Reduce child mortality** |
| **Goal 5** | **Improve maternal health** |
| **Goal 6** | **Combat HIV/AIDS, malaria and other diseases** |
| **Goal 7** | Ensure environmental sustainability |
| **Goal 8** | Develop a global partnership for development |

*Goals 4, 5, and 6 are directly health-related.*

---

### **Detailed Health-Related Targets**

**1. Goal 4: Reduce [[Measurement of Mortality|Child Mortality]]**
*   **Target:** Reduce by **two-thirds (2/3)** the Under-Five Mortality Rate (U5MR) between 1990 and 2015.
*   **Indicators:** Under-five mortality rate, Infant mortality rate, Proportion of 1-year-old children immunized against measles.

**2. Goal 5: Improve Maternal Health**
*   **Target:** Reduce by **three-quarters (3/4)** the [[Indicators of Health|Maternal Mortality Ratio]] (MMR) between 1990 and 2015.
*   **Indicators:** Maternal mortality ratio, Proportion of births attended by skilled health personnel.

**3. Goal 6: Combat [[HIV  AIDS|HIV/AIDS]], [[Malaria]] and Other Diseases**
*   **Target:** Have halted by 2015 and begun to reverse the spread of HIV/AIDS.
*   **Target:** Have halted by 2015 and begun to reverse the incidence of malaria and other major diseases (specifically [[Tuberculosis]]).
*   **Indicators:** HIV prevalence among young people, condom use rate, prevalence/death rates associated with malaria and TB, proportion of TB cases detected and cured under [[DOTS]].

**4. Goal 1: Eradicate Extreme Poverty and Hunger** (Indirectly Health Related)
*   **Target:** Halve the proportion of people who suffer from hunger.
*   **Indicators:** Prevalence of underweight children under five years of age; proportion of population below minimum level of dietary energy consumption.

**5. Goal 7: Ensure Environmental Sustainability** (Indirectly Health Related)
*   **Target:** Halve by 2015 the proportion of people without sustainable access to safe drinking water and basic sanitation.
*   **Target:** Achieve a significant improvement in the lives of at least **100 million slum dwellers** by **2020** (Note: This is the only target with a 2020 deadline).

**6. Goal 8: Global Partnership** (Indirectly Health Related)
*   **Target:** In cooperation with pharmaceutical companies, provide access to affordable essential drugs in developing countries.

---

### **Mnemonic to Remember the 8 Goals**

**"PEGC-MHEP"** (Imagine a medical peg)

1.  **P** - **P**overty (Eradicate extreme poverty/hunger)
2.  **E** - **E**ducation (Universal primary education)
3.  **G** - **G**ender (Gender equality)
4.  **C** - **C**hild (Reduce Child Mortality)
5.  **M** - **M**aternal (Improve Maternal Health)
6.  **H** - **H**IV/Diseases (Combat HIV, Malaria, etc.)
7.  **E** - **E**nvironment (Environmental Sustainability)
8.  **P** - **P**artnership (Global Partnership)

---

### **Transition to Sustainable Development Goals (SDGs)**

*   The time frame for MDGs ended in **December 2015**.
*   While significant progress was made (e.g., reduction in child mortality and poverty), many targets were not fully met.
*   They were succeeded by the **[[Sustainable Development Goals]] (SDGs)**, also known as **Agenda 2030**, adopted by the UN General Assembly in September 2015.
*   Unlike MDGs which focused on developing countries, SDGs are universally applicable to all countries.
*   There are **17 SDGs** compared to 8 MDGs.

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
