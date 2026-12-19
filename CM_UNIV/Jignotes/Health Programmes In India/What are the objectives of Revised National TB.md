---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 246
---

# What are the objectives of Revised National TB

### Objectives of the Revised National Tuberculosis Control Programme (RNTCP)

The Revised National Tuberculosis Control Programme (RNTCP) was implemented with a paradigm shift in strategy, focusing heavily on the DOTS (Directly Observed Treatment, Short-course) framework to overcome the low treatment completion rates of the previous National Tuberculosis Programme (NTP). 

#### Primary Program Goals
*   To **reduce mortality and morbidity** caused by tuberculosis.
*   To **interrupt the chain of transmission** in the community until TB ceases to be a major public health problem.

#### Core Operational Objectives (The Classic 85/70 Rule)
To achieve its overarching goals, the RNTCP established two highly specific and quantifiable operational objectives:

1.  **Cure Rate Target:** To achieve and maintain a cure rate of **at least 85%** among newly detected infectious cases (new sputum smear-positive patients). This is driven by the administration of supervised short-course chemotherapy (SCC) involving peripheral health functionaries.
2.  **Case Detection Target:** To augment case-finding activities primarily through quality sputum smear microscopy to detect **at least 70%** of the estimated cases in the population.

> **_Crucial Implementation Rule:_** The target for case detection (70%) must *only* be attempted **after the cure rate of 85% has been successfully achieved** and maintained among the new sputum smear-positive patients who are already detected. 

#### Newer Evolved Objectives (The 90/90 Targets)
With the evolution of the program towards the "End TB" strategy, newer operational targets have shifted to higher benchmarks known as the 90/90 objectives:

| Target Parameter | Classic RNTCP Objectives | Newer RNTCP (90/90) Objectives |
| :--- | :--- | :--- |
| **Treatment / Cure** | **≥ 85%** cure rate in newly detected infectious cases. | **> 90%** success in new smear-positive cases; **> 85%** in previously treated cases. |
| **Case Detection** | **≥ 70%** detection of estimated cases via quality sputum microscopy. | **> 90%** detection of all incident cases (including DR-TB & HIV-TB co-infections). |

---

### Mnemonic
To easily remember the classic RNTCP objectives and their sequence of priority, use:
**"85 Cures Catch 70 Detectives"**
*   **85 Cures**: **85%** **Cure** rate.
*   **70 Detectives**: **70%** Case **Detection** rate.
*(Rule: You must successfully cure the 85 before you send out the 70 detectives to find more!)*

---

### Clinical Relevance
Why does the RNTCP strictly prioritize an 85% cure rate *before* pushing for a 70% detection rate? 
If a healthcare system aggressively detects a massive number of TB cases but lacks the robust infrastructure, drug supply, and observation mechanisms to actually cure them, it is a recipe for disaster. Treating patients inadequately leads to poor compliance, high default rates, and ultimately acts as a man-made catalyst for the emergence of highly lethal **Multi-Drug Resistant TB (MDR-TB)**. A well-treated patient rapidly becomes non-infectious, which is the most effective way to break the transmission chain at the community level. 

> [!warning] Diagram Alert
> A flowchart illustrating the strategic priority of RNTCP objectives, visually depicting the achievement of the 85% cure rate threshold acting as a necessary "gate" or "checkpoint" before expanding resources to achieve the 70% case detection rate.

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
