---
status: Exam2
tags:
  - "#shifttomain"
subject: Community medicine
topic: Health Planning And Management
up: 619
---
# Network analysis

### **Network Analysis in Health Planning and Management**

Network analysis is a quantitative management technique used to meticulously plan and monitor complex health programs. It provides a **graphic plan** of all events and activities that must be completed in order to reach a specific end objective, thereby bringing greater discipline into health planning. 

> [!warning] Diagram Alert
> Arrow diagram depicting a network analysis pathway (PERT/CPM) showing nodes of events, sequential activities, parallel activities, and the critical path leading to a terminal event

There are two primary types of network techniques used in public health management: **PERT** and **CPM**.

#### **1. PERT (Programme Evaluation and Review Technique)**
PERT makes possible more detailed planning and comprehensive supervision by mapping out tasks in a logical sequence. 

*   **Structure:** The essence of PERT is the construction of an *arrow diagram*. This diagram represents the logical sequence in which events must take place to reach the goal.
*   **Time Estimation:** It uses three time estimates for each activity to calculate the duration: the *best case*, *expected case*, and *worst case* scenarios.
*   **Advantages of PERT:**
    *   Aids in planning, scheduling, and monitoring a project.
    *   Fosters better communication between various levels of management.
    *   Identifies potential problems early on.
    *   Furnishes continuous and timely progress reports.

#### **2. CPM (Critical Path Method)**
CPM focuses on identifying the most crucial sequence of activities that determine the overall project duration.

*   **The Critical Path:** The **longest path** of the network is known as the "critical path". 
*   **Core Principle:** If *any* activity along this critical path is delayed, the **entire project will be delayed**.
*   **Time Estimation:** Unlike PERT, CPM simply takes the *expected (usually average) time* to calculate duration.
*   **Activity Types:** 
    *   *Sequential Activities:* Dependent tasks that must be completed in order (e.g., you must design a health center before you build it).
    *   *Parallel Activities:* Non-dependent tasks that can be carried out simultaneously alongside other tasks.
*   **Advantages of CPM:** It provides an effective basis for scheduling and helps assess task priorities, resource allocation, and the *shortest time* in which a project can realistically be completed.

---

### **Key Differences: PERT vs. CPM**

| Feature | PERT (Programme Evaluation & Review Technique) | CPM (Critical Path Method) |
| :--- | :--- | :--- |
| **Time Estimates** | Uses 3 estimates: Best case, Expected case, Worst case. | Uses 1 estimate: Expected (Average) time. |
| **Primary Focus** | Managing uncertainties and time variations in new projects. | Identifying the longest sequence of tasks (critical path). |
| **Project Delay** | Focuses on progress reporting and overcoming unexpected bottlenecks. | Any delay on the critical path delays the entire project. |

---

### **Mnemonic to Remember PERT vs CPM**

**"PERT has 3 letters in the end (ERT) for 3 Estimates, CPM has 1 M for Mean time"**
*   **P-E-R-T**: **P**robable **E**stimates **R**equire **T**hree (Best, Expected, Worst).
*   **C-P-M**: **C**rucial **P**ath relies on **M**ean (Average) time.

---

### **Clinical & Public Health Relevance**
In public health administration, network analysis is indispensable when launching large-scale, multi-step health interventions. For example, if a District Medical Officer is setting up a new **Primary Health Centre (PHC)** or rolling out an **Immunization Campaign**:
*   *Parallel activities* like ordering medical equipment and recruiting staff can happen at the same time to save time.
*   *Sequential activities* dictate that staff *must* be trained only *after* they are recruited, and the clinic can only open after equipment is installed.
By using CPM, the health manager finds the longest sequence of these tasks (the critical path) to ensure the PHC opens exactly on the target deadline without wasting government funds.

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
