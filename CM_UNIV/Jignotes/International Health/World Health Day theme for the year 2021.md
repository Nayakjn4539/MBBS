---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 641
---

# World Health Day theme for the year 2021

### World Health Day (WHD)

**Date of Observance:** Celebrated globally on **<u>April 7th</u>** every year.
**Historical Significance:** It marks the anniversary of the formal establishment of the **World Health Organization (WHO)**, whose constitution came into force on *April 7, 1948*.
**Core Objective:** Each year, the WHO selects a specific health topic of profound global concern as the theme to draw worldwide attention, mobilize resources, and initiate preventive campaigns.

> [!warning] Diagram Alert
> Flowchart illustrating the establishment of the WHO in 1948 leading to the annual celebration of World Health Day, and the systematic selection of yearly themes based on the global burden of diseases

### World Health Day Theme for 2021

*(Please note: The specific theme for the year 2021 is drawn from external medical knowledge as it is not explicitly provided in the source text, and you may want to independently verify this information.)*

*   **2021 Theme:** **"Building a fairer, healthier world"** 

### Other Important WHD Themes for Exams 
To help you prepare comprehensively, here is a consolidated list of highly tested World Health Day themes from past years:

| Year | World Health Day Theme |
| :--- | :--- |
| **2004** | Road safety is no accident |
| **2005** | Make every mother and child count |
| **2006** | Working together for health |
| **2007** | International health security: Invest in health, build a safer future |
| **2008** | Protecting health from climate change |
| **2009** | Health facilities in emergencies *(Make hospitals safe in emergencies)* |
| **2010** | Urbanization and health *(1000 cities – 1000 lives)* |
| **2011** | Antimicrobial resistance *(No action today, no cure tomorrow)* |
| **2012** | Ageing and health *(Good health adds life to years)* |
| **2013** | High blood pressure |
| **2014** | Vector-borne diseases |
| **2015** | Food Safety |
| **2016** | Diabetes |

### Useful Mnemonic for Recent Themes (2012–2016)
To easily remember the sequential flow of WHD themes from 2012 to 2016, use the simple alphabet progression **A-B-C-D-E**:

*   **<u>A</u>**geing (2012)
*   **<u>B</u>**lood Pressure (2013)
*   **<u>C</u>**ritters / Mosquitoes *(Vector-borne diseases)* (2014)
*   **<u>D</u>**iet *(Food Safety)* (2015)
*   **<u>E</u>**ndocrinology *(Diabetes)* (2016)

### Public Health & Clinical Relevance
Themes selected by the WHO often dictate the shift in global health funding, research, and policy-making for that year. For instance, the 2016 theme on **Diabetes** catalyzed the integration of early screening, lifestyle modification tracking, and treatment access directly into primary health care infrastructures. This aligns perfectly with the Sustainable Development Goals (SDG 3.4) to systematically reduce premature mortality from non-communicable diseases by one-third by 2030.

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
