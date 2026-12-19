---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 31.3
Date: 2026-04-02
Time: 17:41
video link:
---
# Investigation of an Epidemic

**Definition of an Epidemic**
An epidemic is defined as the occurrence in a community or region of cases of an illness, specific health-related behaviour, or other health-related events **clearly in excess of normal expectancy**. 
*   The community or region, and the period in which the cases occur, must be specified precisely.
*   *Statistically*, an epidemic is said to exist when the number of cases exceeds the mean plus two standard deviations (Mean + 2SD) compared to the endemic occurrence or previous 3-5 years' data.
*   Even a single case of a newly emerging disease or an eradicated disease (e.g., Polio) constitutes an epidemic.

**Objectives of Epidemic Investigation**
*   To define the magnitude of the epidemic in terms of time, place, and person.
*   To determine the particular conditions and factors responsible for its occurrence.
*   To identify the cause, source(s) of infection, and modes of transmission.
*   To make recommendations to prevent recurrence.

>[!Warning] Diagram alert: 
>Flowchart demonstrating the 10 sequential steps of an epidemic investigation, starting from verification of diagnosis down to writing the final report

### 10 Steps of Epidemic/Outbreak Investigation
> **Mnemonic for the 10 Steps of Epidemic Investigation:**
> **V**ery **C**lever **D**octors **R**apidly **D**iscover **F**acts **T**o **E**nsure **F**ull **R**ecovery
> 1. **V**erification of diagnosis
> 2. **C**onfirmation of epidemic
> 3. **D**efining population at risk
> 4. **R**apid search for cases
> 5. **D**ata analysis
> 6. **F**ormulation of hypothesis
> 7. **T**esting of hypothesis
> 8. **E**valuation of ecological factors
> 9. **F**urther investigation
> 10. **R**eport writing

---

### 1. Verification of Diagnosis
*   This is the *first step* in investigating an epidemic.
*   It is **not necessary to examine all cases**; clinical examination of a sample of cases is generally sufficient.
*   While laboratory investigations are vital to confirm the diagnosis, epidemiological investigations and control measures **should never be delayed** while awaiting laboratory results.

### 2. Confirmation of the Existence of an Epidemic
*   An epidemic is confirmed by comparing the observed disease frequencies with the expected frequency from the same period in previous years.
*   An epidemic exists when the number of cases is **clearly in excess of normal expectancy**. 
*   **Epidemic Threshold:** Statistically, an<font color="#ff0000"> epidemic is declared when the number of cases exceeds the mean plus two standard deviations (or two standard errors) from the endemic occurrence.</font>
$$
\text{Number of cases} > \text{Mean} + 2\text{SD}
$$

### 3. Defining the Population At-Risk
*   **Obtaining a map:** You must have a detailed and current map of the area showing natural landmarks, roads, and dwelling units to plan the investigation.
*   **Counting the population:** A complete census by house-to-house visits is required to find the exact size of the population. This population size acts as the crucial denominator for calculating the [[Attack Rate]].
* This will also include people who have access to the same resources as the individuals affected. for e.g. water body in cases of diarrhea/cholera

### 4. Rapid Search for All Cases and Their Characteristics
*   **Medical survey:** Organize health workers (ASHA/ANM) to conduct a house-to-house survey to identify all cases, including mild or missed cases who have not sought medical care.
*   **Epidemiological case sheet:** Use a standardized Epidemiological case sheet or questionnaire to gather uniform data (e.g., name, age, occupation, travel history, food/water exposure, Chief complaints, History of presenting illness and exact residence location).
*   **Searching for more cases:** New cases (secondary cases) should be actively searched for every day. The search is continued until the area is officially declared free of the epidemic. This timeframe is usually taken as **twice the [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]]** of the disease since the occurrence of the last case.

### 5. Data Analysis
The collected data is analyzed continuously using classical epidemiological parameters,:
*   **Time:** Construct an _Epidemic curve_ to look for time clustering of cases. This differentiates whether it is a common-source (point source/continuous) or propagated epidemic.
*   **Place:** Prepare a **spot map** showing the geographic distribution of cases to pinpoint common sources of infection (e.g., a contaminated well or restaurant).
*   **Person:** Analyze disease distribution by age, sex, occupation, and host factors. Calculate attack rates and case fatality rates for exposed and non-exposed groups.

### 6. Formulation of Hypothesis
*   Based on the Time, Place, and Person analysis, formulate a tentative hypothesis.
*   The hypothesis must attempt to explain the causative agent, the possible source of infection, the modes of spread, and the environmental factors that allowed the epidemic to occur.

### 7. Testing of Hypothesis
*   All reasonable hypotheses are tested by comparing the attack rates in various groups (exposed versus non-exposed).
*   This helps the epidemiologist ascertain which hypothesis is most consistent with all known scientific facts.

### 8. Evaluation of Ecological Factors
*   Perform an ecological survey to investigate the circumstances that permitted the disease transmission.
*   Evaluate physical, biological, and socioeconomic factors, such as the sanitary status of water and milk supplies, breakdown in waste disposal, temperature/humidity variations, and the population dynamics of vectors or animal reservoirs.

### 9. Further Investigation of Population at Risk
*   Study the population at risk to obtain additional data through medical examinations, screening tests, biochemical studies, or examination of suspected food/water samples.
*   Serological studies can help reveal clinically inapparent cases and provide insight into the precise pathogenesis and immunity status of the population.

### 10. Writing the Report
*   The investigation concludes with a complete and convincing report.

| Section | Contents |
| :--- | :--- |
| **Background & Historical Data** | Geographical location, climatic conditions, demographic status <br></br> Previous occurrences of epidemics locally or elsewhere, |
| **Methodology** | Case definition, survey teams, retrospective/prospective surveillance <br></br> Laboratory techniques and collection of specimens |
| **Analysis of Data** | Clinical data (signs/symptoms, differential diagnosis) <br></br> Epidemiological data (Time, Place, Person) <br></br> Modes of transmission, interpretation of laboratory data, and formulation/testing of hypotheses |
| **Control Measures** | Definition of strategies, constraints, evaluation of cost/effectiveness <br></br> Preventive measures |

**Clinical Relevance:**
When managing a suspected outbreak at the primary care level, *never wait for laboratory confirmation before initiating control measures*. Quick isolation of symptomatic individuals, active surveillance, and immediate environmental interventions (like shutting down a suspected contaminated water source) are paramount to abort the transmission chain and prevent mass casualties. 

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
