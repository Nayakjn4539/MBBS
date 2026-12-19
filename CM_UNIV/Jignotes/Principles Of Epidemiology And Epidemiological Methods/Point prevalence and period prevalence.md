---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 51
---

# Point prevalence and period prevalence

### Prevalence
Prevalence refers specifically to **all current cases** (*both old and new*) of a specified disease existing in a given population. It is a **proportion**, meaning the numerator is a part of the denominator, and it is usually expressed as a percentage. Prevalence is typically determined by conducting cross-sectional studies. 

Prevalence is broadly divided into two types: **Point Prevalence** and **Period Prevalence**.

#### 1. Point Prevalence
*   **Definition:** It measures the number of all current cases (old and new) of a disease existing at _one specific point in time_ in relation to a defined population. 
*   The "point" can be a single day, several days, or even a few weeks, depending on how long it takes to examine the population sample. 
*   *Note:* When the term "prevalence rate" is used without any further qualification, it is universally taken to mean _point prevalence_.
*   **Formula:**
    *(Number of all current cases of a specified disease existing at a given point in time / Estimated population at the same point in time) × 100*

#### 2. Period Prevalence
*   **Definition:** It measures the frequency of all current cases (old and new) existing _during a defined period of time_ (e.g., annual prevalence) expressed in relation to a defined population. 
*   It includes cases that started _before_ the specified period but extended into it, as well as new cases that arose _during_ the period.
*   **Formula:**
    *(Number of existing cases of a specified disease during a given period of time / Estimated mid-interval population at risk) × 100*

> [!warning] Diagram Alert
> A timeline graph showing several disease cases starting and ending at different times. A single vertical line cuts through the timeline to represent "Point Prevalence", while a bracketed time-span over the timeline represents "Period Prevalence" covering all overlapping cases

### Differences Between Point and Period Prevalence

| Feature | Point Prevalence | Period Prevalence |
| :--- | :--- | :--- |
| **Timeframe** | A specific point in time. | A defined period of time (e.g., a year). |
| **Numerator** | Old + new cases existing at that exact point. | Old + new cases existing anytime during that period. |
| **Denominator** | Estimated population at that same point in time. | Estimated mid-interval population at risk. |
| **Analogy** | A photograph (an instantaneous record). | A continuous video recording over a set time. |
| **Application** | Useful for assessing the immediate disease burden. | Useful for understanding the total disease burden over a season or year. |

### Relationship Between Prevalence and Incidence
Given that a population is stable and the incidence and duration are unchanging, the relationship is expressed mathematically as:

<u>**P = I × D**</u>
*(Prevalence = Incidence × Mean duration of the disease)*

*   **Incidence (I)** reflects the causal factors of the disease.
*   **Duration (D)** reflects the prognostic factors (how long the disease lasts until recovery or death). 

### Mnemonic
To remember the core concepts of prevalence, remember **"POP-CORN"**:
*   **P**roportion (It is a proportion, not a true rate)
*   **O**ld + New cases
*   **P**oint or **P**eriod (The two main types)
*   **C**ross-sectional (Measured using cross-sectional studies)
*   **O**verall burden of disease (Estimates magnitude in the community)
*   **R**esource allocation (Primary use for administrative planning)
*   **N**ot for acute short-lived diseases (Like food poisoning, which has no real prevalence because the duration is too short)

### Clinical Relevance
*   **Healthcare Planning & Administration:** Prevalence data dictates the administrative and planning needs of a community. For instance, if the period prevalence of diabetes or blindness in a district is high, the local government must allocate more funds for hospital beds, insulin, clinics, and rehabilitation facilities.
*   **Evaluating Treatments:** If a new drug prevents death but does not cure the disease (e.g., Anti-hypertensive drugs or Anti-retroviral therapy for HIV), the duration (D) of the illness increases. Because $P = I \times D$, the prevalence of the disease will _increase_ in the community, even though the clinical outcomes and survival rates are improving. Conversely, if a disease is highly fatal or rapidly curable, the duration is short, keeping the prevalence low compared to the incidence.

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
