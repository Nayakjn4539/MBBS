---
status: Exam2
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 363
---

# Explain the elements of evaluation of health services

### <u>**Elements of Evaluation of Health Services**</u>

Evaluation is the most difficult task in the whole area of health services, aimed at assessing whether health programs are accomplishing their objectives. The process of evaluating health services consists of seven core elements.

**Mnemonic to remember the 7 elements:** 
*<u>**R**am **A**nd **A**mar **A**re **E**ating **E**xtra **I**dli</u>*
1. **R**elevance
2. **A**dequacy
3. **A**ccessibility
4. **A**cceptability
5. **E**ffectiveness
6. **E**fficiency
7. **I**mpact

---

#### **1. Relevance (Requisiteness)**
*   **Definition:** Relates to the appropriateness of the service and whether it is *actually needed* at all.
*   **Concept:** If there is no underlying need, the service holds no value.
*   *Example:* Routine vaccination against smallpox is completely irrelevant today because the disease has been globally eradicated.

#### **2. Adequacy**
*   **Definition:** Implies that sufficient attention has been paid to previously determined courses of action.
*   **Concept:** Assesses if the allocated resources match the magnitude of the problem.
*   *Example:* Describing staff allocation for a program as "inadequate" if the administration failed to consider the massive workload and the targets to be achieved.

#### **3. Accessibility**
*   **Definition:** The proportion of a given population that can realistically be expected to use a specified facility or service.
*   **Barriers to Accessibility:** 
    *   **Physical:** Distance, travel time, and poor transport.
    *   **Economic:** Travel costs and out-of-pocket fees charged for the service.
    *   **Socio-cultural:** Language barriers or caste-based discrimination.

#### **4. Acceptability**
*   **Definition:** A service may be highly accessible but fail because it is culturally or socially unacceptable to the target population. 
*   *Example:* Programs promoting male sterilization or screening tests involving rectal examinations often face high resistance due to poor social acceptability.

#### **5. Effectiveness**
*   **Definition:** The extent to which the underlying health problem is prevented or alleviated.
*   **Concept:** It measures the actual degree of attainment of the predetermined objectives and targets.
*   *Outcome Measure:* The ultimate measure of effectiveness is the tangible reduction in morbidity and mortality rates in the community.

#### **6. Efficiency**
*   **Definition:** A strict measure of how well resources (*Men, Money, Material, and Time*) are utilized to achieve a given level of effectiveness.
*   **Concept:** It is essentially the ratio of Output to Input. 
*   *Example:* Assessing the percentage of bed occupancy, calculating the cost per day in a hospital, or the cost per patient treated.

#### **7. Impact**
*   **Definition:** An expression of the overall, long-term effect of a program, service, or institution on both health status and socio-economic development.
*   *Example 1:* As a result of malaria control in India, not only did the incidence of malaria drop, but agricultural, industrial, and social life also showed massive improvement.
*   *Example 2:* Reaching a 100% immunization target must directly translate into the elimination or drastic reduction of vaccine-preventable diseases.

---

### <u>**Summary Table: Elements of Evaluation**</u>

| Element | Core Question Addressed | Key Focus Area |
| :--- | :--- | :--- |
| **Relevance** | *Is the service needed at all?* | Appropriateness of intervention. |
| **Adequacy** | *Is the effort sufficient?* | Matching resources to workload/targets. |
| **Accessibility** | *Can people reach it?* | Removing physical, economic, and cultural barriers. |
| **Acceptability** | *Do people want it?* | Cultural and social compliance. |
| **Effectiveness** | *Did it work?* | Attainment of objectives and morbidity reduction. |
| **Efficiency** | *Was it cost-effective?* | Optimal utilization of Men, Money, Material, and Time. |
| **Impact** | *What changed overall?* | Long-term health and socio-economic development. |

---

> [!warning] Diagram Alert
> A circular flowchart showing the continuous interactive process of evaluation, cycling through Relevance $\rightarrow$ Adequacy $\rightarrow$ Accessibility $\rightarrow$ Acceptability $\rightarrow$ Effectiveness $\rightarrow$ Efficiency $\rightarrow$ Impact, and feeding back into "Program Modification and Re-evaluation"

---

### <u>**Public Health & Clinical Relevance**</u>
Evaluation must be viewed as a **continuous, interactive process**, not merely a retrospective one. Effective evaluation leads to the continual modification and refinement of both objectives and plans. A truly successful evaluation is only possible if the means and criteria for evaluation are built directly into the design of the health program *before* it is implemented.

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
