---
status: pending
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 614
---

# Discuss the steps in planning cycle

### The Health Planning Cycle

Planning is an organized, conscious, and continuous process of defining a problem, analyzing a system, establishing goals, and selecting the best available alternatives to achieve those goals. The planning cycle forms the bedrock of any successful public health administration. 

> [!warning] Diagram Alert
> A circular flowchart illustrating the 8 continuous steps of the health planning cycle, connected with sequential arrows representing a continuous feedback loop.

Before embarking on the actual planning cycle, there is a crucial preliminary stage:

#### Pre-Planning (Preparation for Planning)
Pre-planning involves preparing the optimal environment and groundwork before the actual planning process begins. The essential preconditions include:
*   **Government Interest:** A strong political will and clear policy directives from the political authority.
*   **Legislation:** Translating social and health policies into legally binding acts (e.g., the Medical Termination of Pregnancy Act).
*   **Organization for Planning:** Establishing a dedicated structure or body comprising planners, technical experts, and political leaders (e.g., NITI Aayog/Planning Commission).
*   **Administrative Capacity:** Ensuring the ability to coordinate activities and implement the plan effectively across all levels.

---

#### The 8 Steps of the Planning Cycle

> **💡 Mnemonic to remember the 8 steps:**
> _**A**ngry **E**lephants **A**lways **F**orget **W**here **P**eanuts **M**ight **E**xist!_
> *   **A** – **A**nalysis of the health situation
> *   **E** – **E**stablishment of objectives and goals
> *   **A** – **A**ssessment of resources
> *   **F** – **F**ixing priorities
> *   **W** – **W**rite-up of formulated plan
> *   **P** – **P**rogramming and implementation
> *   **M** – **M**onitoring
> *   **E** – **E**valuation

**1. Analysis of the Health Situation**
This is the foundational step. It involves the systemic collection, assessment, and interpretation of baseline data to provide a clear picture of the community's health needs and demands. 
*   _Key data collected:_ Age and sex structure of the population, morbidity and mortality statistics, epidemiology and geographic distribution of diseases, existing medical care facilities, training facilities, and the cultural beliefs and attitudes of the population towards health.

**2. Establishment of Objectives and Goals**
Once the situation is analyzed, clear endpoints must be set to prevent haphazard activity and uneconomical use of funds. 
*   **Goals:** The ultimate, broad desired state (e.g., "Health for All").
*   **Objectives:** Precise, measurable planned endpoints.
*   **Targets:** Discrete activities indicating the degree of achievement.
*   _Note:_ Modern management techniques like *cost-benefit analysis* and *input-output studies* are frequently used at this stage.

**3. Assessment of Resources**
Resources imply the essential inputs required to carry out the planned activities. A careful balance must be struck between what is *required* and what is actually *available*.
*   _Core Resources Evaluated:_ Manpower (medical and paramedical), Money (budget), Materials (equipment/infrastructure), Skills, Knowledge, and Time.

**4. Fixing Priorities**
Because resources are invariably limited and fall short of total requirements, problems must be ranked in order of their magnitude and importance.
*   _Criteria for Prioritization:_ Financial constraints, mortality and morbidity data, political and community pressures, and identifying diseases that can be prevented at a low cost. 
*   _Alternative Plans:_ Alternative strategies are formulated and weighed to select the most cost-effective, practicable, and feasible plan.

**5. Write-up of Formulated Plan**
The blueprint is drafted into a detailed, comprehensive document. 
*   _Components:_ The plan must define every stage, match the resources (inputs) to expected results (outputs), allocate a cost, and set a specific timeframe for execution. Crucially, the plan must contain a "built-in" evaluation system. 

**6. Programming and Implementation**
Once approved by policymakers, the plan is translated into action. Successful execution relies heavily on an effective organizational structure.
*   _Core considerations:_ Clear definition of roles and tasks, proper selection, training, motivation, and supervision of the manpower, coupled with efficient communication channels.

**7. Monitoring**
This is the _day-to-day_ follow-up of ongoing activities to ensure the project is proceeding precisely as planned and within the stipulated schedule. 
*   _Purpose:_ To keep track of activities, identify any deviations early, and take immediate corrective actions.

**8. Evaluation**
While monitoring is continuous and episodic, evaluation measures the final outcome and factors associated with it. 
*   _Purpose:_ To assess the degree to which stated objectives and targets were fulfilled, determine the productivity of resources, and check consumer acceptance. 
*   _Feedback Loop:_ The results of the evaluation provide feedback to correct deficiencies and reallocate priorities based on changing health needs, seamlessly linking back to step 1 of the cycle.

---

#### Summary of the Health Planning Cycle

| Step | Phase | Core Action / Purpose |
| :--- | :--- | :--- |
| **0** | **Pre-planning** | Securing political will, legal backing, and administrative readiness. |
| **1** | **Situational Analysis** | Community diagnosis via collection of epidemiological, demographic, and morbidity data. |
| **2** | **Setting Objectives** | Defining clear, measurable, and time-bound goals and targets. |
| **3** | **Resource Assessment** | Auditing available manpower, money, materials, skills, and time. |
| **4** | **Prioritization** | Ranking health problems based on severity, cost-effectiveness, and community needs. |
| **5** | **Plan Write-up** | Drafting the blueprint with defined inputs, outputs, schedules, and built-in evaluation. |
| **6** | **Implementation** | Training staff, assigning roles, and executing the drafted plan. |
| **7** | **Monitoring** | Day-to-day tracking to identify deviations and apply immediate course correction. |
| **8** | **Evaluation** | Assessing final outcomes against initial objectives to guide future planning. |

---

**🩺 Clinical & Public Health Relevance:**
The planning cycle is not just a theoretical framework; it forms the backbone of all major National Health Programmes in India. For instance, in the **National Tuberculosis Elimination Programme (NTEP)**, *situational analysis* identifies high-burden TB zones; *objectives* are set (e.g., >90% case detection rate); *resources* are allocated (CBNAAT machines, DOTS providers); *implementation* occurs at the PHC level; *monitoring* is continuously done via the Ni-kshay portal; and *evaluation* determines if prevalence/incidence metrics are decreasing over time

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
