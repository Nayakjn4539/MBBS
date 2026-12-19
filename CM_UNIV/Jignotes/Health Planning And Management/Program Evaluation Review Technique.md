---
status: pending
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 625
---

# Program Evaluation Review Technique

### Program Evaluation and Review Technique (PERT)

**Classification:** PERT is a highly effective **quantitative health management technique** that falls under the broader category of **Network Analysis**. 

**Definition:** It is a graphic plan of all events and activities required to reach an end objective, allowing for detailed planning, scheduling, and comprehensive supervision of a project. 

**Classic Analogy:** A housewife who plans a multi-course meal so that every single dish is prepared and completed at the exact same time is practically using the basic principles of PERT. 

#### Core Methodology: The Arrow Diagram
The essence of the PERT method is the construction of an **Arrow Diagram**. 
*   **Logical Sequence:** The diagram maps out the logical, step-by-step sequence in which events must occur.
*   **Time Calculation:** It makes it possible to calculate the exact time by which each specific activity must be completed. 
*   **Triple Time Estimates:** Unlike simpler scheduling tools, PERT handles uncertainty by using three different time estimates to calculate an activity's duration: the **best case**, the **expected case**, and the **worst case**.

> [!warning] Diagram Alert
> An Arrow Diagram/Network Analysis chart showing sequential and parallel activities (e.g., staff recruitment, equipment procurement) with time durations, converging towards a terminal event 

#### Advantages & Uses in Health Management
PERT provides a basic discipline that lets everyone involved in a project know what is expected of them, thereby minimizing crises and delays. 

**Mnemonic to remember the uses of PERT:** 
***P**lease **C**all **M**y **R**esident **I**mmediately!*
*   **P**lanning and scheduling of the project.
*   **C**ommunication improvement across various levels of management.
*   **M**onitoring foundation (builds a solid base for checking and evaluation).
*   **R**eports (furnishes continuous, timely progress reports).
*   **I**dentifies potential problems and bottlenecks in advance.

#### PERT vs. Critical Path Method (CPM)
PERT is almost always discussed alongside its sister technique, CPM. Both are network analysis tools, but they have key differences.

| Feature | PERT (Program Evaluation & Review Technique) | CPM (Critical Path Method) |
| :--- | :--- | :--- |
| **Core Concept** | Manages uncertain activity times using best, worst, and expected estimates. | Represents the **longest path** in the network. |
| **Time Estimates** | Three time estimates (Probabilistic approach). | Single expected/average time (Deterministic approach). |
| **Impact of Delay** | Helps identify where delays *might* happen based on worst-case scenarios. | If any activity along the critical path is delayed, the **entire project is delayed**. |

#### Public Health & Clinical Relevance
In Community Medicine, PERT is vital for launching large-scale public health interventions where multiple tasks must happen simultaneously (parallel activities) and sequentially. For example, when setting up a new **Primary Health Centre (PHC)** or rolling out a **Mass Immunization Campaign**, PERT ensures that the recruitment of staff, procurement of vaccines, establishment of the cold chain, and community IEC (Information, Education, and Communication) campaigns all sync up perfectly, preventing idle time and resource wastage.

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
