---
status: pending
tags: []
subject: Community medicine - kpark
topic: Principles Of Epidemiology And Epidemiologic Methods
up: 21.1
Date: 2026-05-28
Time: 21:21
video link:
---
# Classify epidemiological study designs.
Epidemiological studies are broadly classified into two main categories based on whether the investigator actively intervenes or simply observes nature taking its course.

> [!warning] Diagram Alert
> Flowchart classifying epidemiological study designs

| **Broad Category**           | **Sub-type**               | **Specific Study Design**                              | **Unit of Study**       |
| :--------------------------- | :------------------------- | :----------------------------------------------------- | :---------------------- |
| **I. Observational Studies** | **A. Descriptive Studies** | Descriptive Cross-sectional, Case reports, Case series | Individuals/Populations |
|                              | **B. Analytical Studies**  | 1. **Ecological (Correlational) Study**                | Populations             |
|                              |                            | 2. **Cross-sectional (Prevalence) Study**              | Individuals             |
|                              |                            | 3. **Case-control (Retrospective) Study**              | Individuals             |
|                              |                            | 4. **Cohort (Prospective/Follow-up) Study**            | Individuals             |
| **II. Experimental Studies** | **A. Randomized**          | Randomized Controlled Trials (Clinical trials)         | Patients                |
|                              |                            | Field Trials                                           | Healthy people          |
|                              |                            | Community Trials                                       | Communities             |
|                              | **B. Non-Randomized**      | Uncontrolled trials, Natural experiments               | Varies                  |
### 1. Observational Studies
In observational studies, nature is allowed to take its own course; the investigator measures and observes variables but does not intervene or manipulate the suspected causal factors. These studies are further subdivided into descriptive and analytical studies.

#### A. Descriptive Studies
Descriptive studies are usually the first phase of an epidemiological investigation. Their main objective is to **formulate etiological hypotheses** by describing the **occurrence, magnitude, and distribution** of diseases in human populations in relation to **time, place, and person**.

- **Case Reports and Case Series:** These are the most basic types of observational studies. They describe the experience of a single patient (case report) or a group of patients (case series) with a specific disease or condition. They are particularly ==useful for recognizing new diseases or unusual variants of known diseases and generating initial hypotheses.==
- **Cross-Sectional Studies (Prevalence Studies):** These studies involve a single examination of a cross-section of a population at one point in time. Because both exposure and outcome are measured simultaneously, there is <font color="#ff0000">no follow-up time, making it difficult to establish a temporal cause-and-effect sequence</font>. They are highly useful for ==determining the prevalence of a disease and the distribution of health problems in a community.==
- **Ecological (Correlational) Studies:** In these studies, the unit of observation is an aggregate or population (such as a village, town, or country) rather than individuals. While ==useful for comparing disease frequencies across groups== using available data, they are subject to "ecological fallacy"—an error where group-level characteristics are incorrectly ascribed to individuals.

#### B. Analytical Studies

Analytical studies go beyond simple description to **test hypotheses** regarding disease etiology. While they survey groups, the subject of interest and unit of analysis is the individual.

- **Case-Control Studies (Retrospective Studies):** These studies proceed backward from **effect to cause**. The investigator identifies a group of people with a specific disease ("cases") and a comparison group without the disease ("controls"). The study then works backward to determine the proportion of individuals in each group who were exposed to a suspected risk factor in the past. Case-control studies are relatively quick, inexpensive, and uniquely suitable for studying **rare diseases**. They yield an **Odds Ratio** to estimate the strength of the association.
- **Cohort Studies (Prospective Studies/Follow-up Studies):** These studies proceed forward from **cause to effect**. A defined group of people (a cohort) is identified prior to the appearance of the disease and is divided into those exposed to a suspected risk factor and those not exposed. The groups are followed over a period of time to compare the incidence of new disease development among them. Cohort studies can directly determine **Incidence rates**, **Relative Risk**, and **Attributable Risk**. They are categorized into:
    - _Prospective Cohort Studies:_ The outcome has not yet occurred when the study begins; cohorts are followed into the future.
    - _Retrospective (Historical) Cohort Studies:_ Both exposure and outcome have already occurred by the time the study starts, and researchers use historical records to trace the cohort forward from a past date.
    - _Combined (Mixed) Cohort Studies:_ A combination of retrospective data collection for past exposures with prospective follow-up for future outcomes.

### 2. Experimental (Interventional) Studies

In experimental studies, the conditions are under the direct control of the investigator. These studies involve deliberate action, intervention, or manipulation—such as the administration or withdrawal of a suspected causal factor or treatment—to test a cause-and-effect hypothesis and observe the outcome.

- **Randomized Controlled Trials (RCTs / Clinical Trials):** The unit of study is the **patient**. Participants are randomly assigned to either receive the intervention (experimental group) or a control procedure/placebo (reference group). Randomization ensures that participant characteristics are balanced across groups, thereby removing selection bias and confounding. RCT designs include:
    - _Concurrent parallel design:_ Two randomly assigned groups are compared simultaneously over time.
    - _Crossover design:_ Participants receive one treatment, are observed, and then cross over to receive the alternate treatment, acting as their own controls.
    - _Factorial design:_ Tests multiple treatments or combinations of treatments within the same trial.
- **Field Trials:** The unit of study consists of **healthy people** rather than sick patients. These are typically preventive trials aimed at preventing disease onset, such as testing the efficacy of a new vaccine or chemoprophylactic drug in a healthy population.
- **Community Trials:** The unit of study is an entire **community**. Interventions are applied on a community-wide basis, such as testing water fluoridation to prevent tooth decay or introducing deworming programs across specific villages.
- **Non-Randomized (Non-Experimental) Trials:** When strict randomization is impossible due to ethical, logistical, or financial constraints, researchers use non-randomized approaches. These include:
    - _Uncontrolled trials:_ Evaluating a specific therapy without a formal comparison group, often relying on historical controls (the experience of earlier untreated patients).
    - _Natural experiments:_ Observing naturally occurring circumstances that mimic an experiment (e.g., John Snow comparing cholera deaths between neighborhoods with naturally different water supplies).
    - _Before and after comparison studies:_ Comparing the incidence of a disease in a community before and after the introduction of a preventive measure, either with or without an external control group.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
