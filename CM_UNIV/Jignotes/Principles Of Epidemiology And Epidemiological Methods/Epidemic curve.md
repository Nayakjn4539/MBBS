---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 71
---

### Epidemic Curve

An **epidemic curve** is a graphical representation that depicts the <u>time distribution of cases</u> during an epidemic or disease outbreak. It is one of the most fundamental tools used in descriptive epidemiology to analyze the progression of an outbreak over time.

*   **X-axis (Horizontal):** Represents the *Time* (day, week, month, or hour of onset of illness).
*   **Y-axis (Vertical):** Represents the *Number of cases*.

> [!warning] Diagram Alert
> A graph showing three different types of epidemic curves (Point Source, Continuous Source, and Propagated) with 'Number of cases' on the Y-axis and 'Time' on the X-axis.

#### Uses and Significance of an Epidemic Curve
Analyzing an epidemic curve provides vital epidemiological clues:
1.  **Determines the Type of Epidemic:** Differentiates whether the outbreak is a common-source or a propagated epidemic.
2.  **Identifies the Probable Time of Exposure:** Suggests a time relationship with exposure to a suspected source.
3.  **Estimates the Incubation Period:** Helps calculate the <u>Median Incubation Period</u> (the time required for 50% of the cases to occur following exposure), which is especially useful in point-source epidemics.
4.  **Reveals Disease Patterns:** Indicates whether the disease follows a seasonal or cyclic pattern suggestive of a particular infection.
5.  **Identifies Time Clustering:** Shows if cases are clustered within a narrow interval of time, pointing toward a specific environmental or food-borne exposure.

**Mnemonic to remember the uses:** 
**TIME**
*   **T** - <u>T</u>ype of epidemic (Common vs. Propagated)
*   **I** - <u>I</u>ncubation period estimation (Median)
*   **M** - <u>M</u>ode of spread & clustering of cases
*   **E** - <u>E</u>xposure time and seasonal trends

#### Types of Epidemics Based on the Epidemic Curve

**1. Common-Source, Single Exposure (Point-Source) Epidemic**
*   **Characteristics:** The curve features a <u>rapid rise and a sharp fall</u>.
*   **Key Feature:** All cases develop within *one incubation period* of the disease, and there are NO secondary waves.
*   **Examples:** Food poisoning outbreaks, Bhopal Gas Tragedy, Cholera from a single contaminated feast.

**2. Common-Source, Continuous or Repeated Exposure Epidemic**
*   **Characteristics:** The curve has a sharp initial rise, but the fall is delayed and interrupted by *secondary waves or peaks*. 
*   **Key Feature:** The epidemic continues over <u>more than one incubation period</u> due to prolonged, intermittent, or repeated exposure to the source.
*   **Examples:** A contaminated community well, Legionnaire’s disease outbreak in Philadelphia.

**3. Propagated (Person-to-Person) Epidemic**
*   **Characteristics:** The curve shows a <u>gradual rise and a gradual fall</u> (it tails off slowly over a much longer period).
*   **Key Feature:** Driven by person-to-person transmission. The speed of spread and the shape of the curve depend on *herd immunity, secondary attack rate, and opportunities for contact*.
*   **Examples:** COVID-19, Measles, Tuberculosis, Hepatitis A, Polio.

#### Comparison of Epidemic Curves

| Feature | Point-Source Epidemic | Continuous Source Epidemic | Propagated Epidemic |
| :--- | :--- | :--- | :--- |
| **Exposure** | Single, brief, simultaneous | Prolonged or repeated | Person-to-person |
| **Rise in Cases** | Explosive / Very rapid | Sharp | Gradual |
| **Fall in Cases** | Rapid / Sharp | Slower, with a plateau | Gradual (tails off) |
| **Duration** | Within *one* incubation period | Extends beyond one incubation period | Spans multiple incubation periods |
| **Secondary Waves** | Absent | Present (interrupted fall) | Present (multiple waves) |

#### Clinical and Public Health Relevance
During an active outbreak, public health administrators use the epidemic curve to monitor the effectiveness of intervention strategies. A declining curve indicates that containment measures (like quarantine, isolation, or water chlorination) are working, whereas a sustained peak or new secondary waves prompt an immediate re-evaluation of the control protocols to find missed carriers or ongoing environmental contamination.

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
