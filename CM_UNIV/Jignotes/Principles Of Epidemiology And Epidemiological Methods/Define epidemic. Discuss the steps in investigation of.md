---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 35
---

# Define epidemic. Discuss the steps in investigation of

### **Definition of an Epidemic**

An **<u>Epidemic</u>** is defined as the occurrence in a community or region of cases of an illness, specific health-related behavior, or other health-related events **clearly in excess of normal expectancy**. 

*   **Relative Nature:** Epidemicity is relative to the usual frequency of the disease in the same area, among the specified population, and at the same season of the year.
*   **The "Single Case" Exception:** A single case of a communicable disease that was long absent from a population, or the first invasion by a disease not previously recognized in that area, is sufficient evidence to be considered an epidemic and requires immediate reporting and full field investigation.
*   **Statistical Threshold:** An epidemic is said to exist when the number of cases (observed frequency) is greater than the expected frequency, generally crossing an arbitrary limit of **Mean + 2 Standard Deviations (2 SD)** from the endemic occurrence.

---

### **Steps in Investigation of an Epidemic**

The primary objective of investigating an epidemic is to define its magnitude, determine the responsible factors, identify the source/mode of transmission, and make recommendations to prevent further spread and recurrence.

**Mnemonic to remember the 10 Steps:**
> 💡 **<u>V</u>ery <u>C</u>razy <u>D</u>ogs <u>R</u>un <u>D</u>own <u>F</u>orests <u>T</u>o <u>E</u>at <u>F</u>resh <u>W</u>atermelons**

1.  **<u>V</u>**erification of diagnosis
2.  **<u>C</u>**onfirmation of the existence of an epidemic
3.  **<u>D</u>**efining the population at risk
4.  **<u>R</u>**apid search for all cases and their characteristics
5.  **<u>D</u>**ata analysis
6.  **<u>F</u>**ormulation of hypothesis
7.  **<u>T</u>**esting of hypothesis
8.  **<u>E</u>**valuation of ecological factors
9.  **<u>F</u>**urther investigation of population at risk
10. **<u>W</u>**riting the report

> [!warning] Diagram Alert
> A sequential top-down flowchart outlining the 10 steps of epidemic investigation, starting from "Verification of Diagnosis" and ending with "Writing the Report"

#### **1. Verification of Diagnosis**
*   This is the first step because reports may be spurious and arise from misinterpretation of signs and symptoms by the public.
*   It is not necessary to examine all cases; clinical examination of a *sample* of cases is sufficient.
*   Confirm with laboratory investigations, but **do not delay epidemiological investigations** or control measures while waiting for lab results.

#### **2. Confirmation of the Existence of an Epidemic**
*   Compare current disease frequencies with the same period in previous years.
*   Confirm if the observed frequency exceeds the normal expected frequency.

#### **3. Defining the Population At-Risk**
*   **Obtaining a map:** Get a detailed, current map of the area containing natural landmarks, roads, and dwellings.
*   **Counting the population:** Conduct a complete census by age and sex to establish the size of the population. This is crucial for obtaining the **denominator** to calculate *Attack Rates* later on.

#### **4. Rapid Search for All Cases and Their Characteristics**
*   **Medical Survey:** Screen the population for the presence of the disease to identify all cases.
*   **Epidemiological Case Sheet:** Collect standardized data from cases and unaffected contacts (name, age, occupation, travel history, exposure to common vehicles, etc.).
*   **Searching for more cases:** The search for secondary cases continues every day until the area is declared free of the epidemic. An area is generally declared free when no new cases occur for **twice the incubation period** of the disease since the last case.

#### **5. Data Analysis**
Analyze the collected data using classical epidemiological parameters: Time, Place, and Person.

| Parameter | Epidemiological Tool | Key Observations |
| :--- | :--- | :--- |
| **Time** | **Epidemic Curve** | Look for time clustering. Determines if it is a point-source, continuous, or propagated epidemic. |
| **Place** | **Spot Map** | Identifies geographic clustering of cases in relation to water supplies, food sources, or occupational hazards. |
| **Person** | **Attack Rates / Case Fatality Rates** | Analyzed by age, sex, and occupation to identify the highest-risk groups. |

#### **6. Formulation of Hypothesis**
*   Based on the Time, Place, and Person distribution, formulate a tentative hypothesis to explain the epidemic.
*   It should address the possible source, causative agent, modes of spread, and environmental factors.

#### **7. Testing of Hypothesis**
*   Compare the attack rates in various groups (those exposed vs. those not exposed to the suspected factor) to see which hypothesis is consistent with all known facts.

#### **8. Evaluation of Ecological Factors**
*   Investigate the environmental and ecological circumstances that made the epidemic possible.
*   Check the sanitary status of eating establishments, water/milk supplies, population movements, and vector dynamics.

#### **9. Further Investigation of Population at Risk**
*   Study a sample of the population to obtain additional clinical or serological information.
*   This can reveal clinically inapparent cases/carriers and shed light on the pathogenesis of the condition.

#### **10. Writing the Report**
*   The final report should be complete, convincing, and actionable. 
*   It must include background data, historical context, methodology, data analysis, interpretation, implemented control measures, and recommendations for the future.

---

### **Clinical Relevance**
Investigating an epidemic is not merely an academic exercise. Rapid identification of the "Index Case" and mapping the spread allows health authorities to immediately break the chain of transmission through targeted interventions (like isolation of cases, quarantine of contacts, mass vaccination, or closing a contaminated water source). Proper investigation also prevents future outbreaks by identifying critical systemic weaknesses in environmental sanitation or herd immunity.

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
