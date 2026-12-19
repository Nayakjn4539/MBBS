---
status: pending
tags: []
subject:
topic:
up: 190
Date: 2026-04-23
Time: 09:11
video link:
---
# Data Collection Methods

In biostatistics and public health, data collection methods are the systematic tools and sources used to gather information regarding health, diseases, and demographics. The data obtained generally falls into two categories:

- **Primary Data:** Data that is obtained directly from an individual or population. Examples include carrying out a population census or collecting fresh data about the health and sickness of a community.
- **Secondary Data:** Data that is obtained from an outside or pre-existing source. For example, utilizing previously collected census data to analyze hospital records makes the census data "secondary" for that specific study.

The main sources and methods for collecting medical statistics are broadly divided into **Experiments**, **Surveys**, and **Records**.

### 1. Experiments

Experiments are controlled methods of data collection specifically designed to generate data for targeted research questions.

- **How they function:** They are performed in the laboratories of physiology, biochemistry, pharmacology, clinical pathology, or in hospital wards. Data is collected with a specific objective by one or more researchers and is then compiled and analyzed.
- **What they are used for:** They are used for fundamental research and clinical investigations. The results are primarily used in the preparation of dissertations, theses, and scientific papers for publication in scientific journals and books.

### 2. Surveys

Surveys are systematic data collection efforts applied to generate data needed for specific epidemiological or operational purposes.

- **How they function:** They are carried out in the field by trained teams to assess health or disease situations in a community. Surveys can be cross-sectional (at a single point in time) or longitudinal (following a group over time).
- **What they are used for:** Surveys are used to find the incidence or prevalence of conditions (like malaria or leprosy), assess changing trends in health status, morbidity, or nutritional status, and provide feedback to modify health policies. They also provide timely warnings of public health hazards.

To collect data during surveys, specific **Data Collection Instruments** are used:

- **Observation:** This involves recording events as they naturally unfold, which has the advantage of not depending on the subject's memory recall. It can be _unstructured_ (the observer participates in the group) or _structured_ (systematic observation with clear rules).
- **Interviews:** A face-to-face method to secure information and gain a broad portrait of the subject. Interviews can be _structured_ (predetermined questions), _unstructured_ (free discussion), _focused_ (directed at specific reactions), or _repetitive_ (to note gradual changes over time).
- **Questionnaires and Schedules:** The most commonly used survey instruments. Questionnaires are documents with set questions filled in by the respondent (often used for literate populations or mailed). Schedules are similar but are filled in by the interrogator (useful for illiterate audiences).
- **Focus Group Discussions (FGDs):** A form of group interview (usually 6 to 8 people) that capitalizes on the interactions and spontaneous responses among group members.
- **Delphi Technique:** A consensus method where a panel of geographically dispersed experts is surveyed through a series of questionnaires in multiple rounds to reach an agreement on a particular topic.
- **Projective Methods:** Primarily used in psychiatry, this method uses stimuli (like an inkblot or picture) to elicit complex emotional responses and reveal personality traits.

### 3. Records and Registries

Records provide ready-made, continuous data that is collected as a routine part of administration and health services.

- **How they function:** Data is maintained routinely in registers or books over a long period. Regular administrative machinery is established to ensure events are recorded systematically.
- **What they are used for:** They are the foundation of demography (population studies) and public health practice, acting as the "eyes and ears" of health administrators.

The primary types of records used in data collection include:

- **Population Census:** A massive, intermittent undertaking (usually every 10 years) that involves the total process of collecting, compiling, and publishing demographic, economic, and social data of all persons in a country.
- **Registration of Vital Events:** A continuous tracking system for life events like live births, deaths, fetal deaths, marriages, and divorces. It serves as a highly reliable source of health information if completed accurately.
- **Sample Registration System (SRS):** In countries like India where civil registration may be deficient, the SRS is used. It is a dual-record system utilizing continuous enumeration by a resident enumerator and independent half-yearly retrospective surveys by a supervisor to provide reliable estimates of birth and death rates.
- **Notification of Diseases:** The reporting of specific infectious or non-communicable diseases (e.g., cholera, plague, cancer). Its primary purpose is the early detection of disease outbreaks to trigger immediate prevention and control measures.
- **Hospital and Health Service Records:** Data from hospitals, primary health centers, and clinics. While they provide a basic picture of diseases prevalent in the community, they often only represent the "tip of the iceberg" because they only include patients who seek medical care.
- **Disease Registers:** Continuous accounts of specific diseases (like cancer or morbidity registers), allowing for patient follow-up and tracking the natural course of the disease.
- **Record Linkage:** The process of bringing together medical and vital records relating to a single individual or family from different times or places to study disease associations.
- **Epidemiological Surveillance:** Systematic collection of pertinent morbidity and mortality data for specific endemic diseases (like malaria or tuberculosis) to monitor the occurrence of new cases and the effectiveness of control efforts.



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
