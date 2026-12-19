---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 581
---

# Enlist the two software’s used in epidemiology

### Software Used in Epidemiology

In the field of public health and epidemiology, statistical and mapping software programs are essential tools for data collection, analysis, and interpretation. While the question asks for two, here are the most prominent ones along with other notable mentions for a complete exam answer.

**1. Epi Info**
*   **Primary Use:** Extensively used for developing questionnaires, data entry, and data analysis.
*   **Key Feature:** It is an open-source tool heavily utilized by field epidemiologists for rapid assessment during outbreak investigations.

**2. SPSS (Statistical Package for the Social Sciences)**
*   **Primary Use:** A comprehensive, highly advanced system for analyzing biostatistical data. 
*   **Key Feature:** It takes data from almost any type of file and uses them to generate tabulated reports, charts, plots of distributions and trends, descriptive statistics, and complex analytical tests (e.g., Chi-square, regression analysis).

#### Other Notable Public Health Software
*   **Epi Map:** Used to display epidemiological data on geographic or other maps (Spatial data).
*   **Epi Analyst:** Used specifically for complex epidemiological research.
*   **Health Mapper:** Simplifies the collection, storage, retrieval, and analysis of public health data to support planning and decision-making at both macro and micro levels.
*   **SAS, STATA, and MINITAB:** High-end statistical software packages commonly used for rigorous tabulation and biostatistical analysis of large datasets.

---

**Mnemonic to remember Epidemiology Software:**
***"S.H.E. M.A.P.S."***
*   **S**PSS
*   **H**ealth Mapper / Health Map
*   **E**pi Info
*   **M**INITAB
*   **A**nalyst (*Epi Analyst*)
*   **P**ackages like SAS & STATA
*   **S**patial mapping (*Epi Map*)

---

### Public Health & Clinical Relevance
*   **Outbreak Investigation:** During an active epidemic (e.g., Food poisoning or Cholera), medical officers can use **Epi Info** to rapidly design a survey, enter case histories from the field, and instantly analyze the data to pinpoint the exact source of the outbreak.
*   **Geographical Information Systems (GIS):** Interactive web maps created by software like **Epi Map** and **Health Map** allow health planners to graphically interrogate data, instantly spot disease clustering (much like a digital version of John Snow's famous Cholera spot map), and predict future trends for rapid response.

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
