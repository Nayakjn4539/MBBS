---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Health Planning And Management
up: 182
---

# Management Techniques

### Management Techniques in Health Planning

Management techniques are methods based on behavioral sciences and quantitative methods designed to help managers achieve stated goals efficiently. In the health sector, where resources are often limited, quantitative methods derived from economics and operational research are crucial for decision-making.

#### 1. Cost-Benefit Analysis (CBA)
This technique compares the economic benefits of a program with the cost of that program.

*   **Principle:** Both **Input** (Cost) and **Output** (Benefit) are expressed in **monetary terms** (money value).
*   **Method:**
    *   The total cost of the project is calculated.
    *   The benefits (e.g., wages saved due to prevention of death, cost of treatment saved) are converted into money value.
    *   If benefits exceed costs, the program is considered economically sound.
*   **Approaches used:**
    1.  **Human Capital Approach:** Valuing life based on productive potential.
    2.  **Willingness to Pay Approach:** How much individuals are willing to pay to reduce risk.
*   **Limitation:** It is the main drawback of this technique. The benefits in the health field (e.g., relief from pain, saving a life, satisfaction) cannot always be accurately expressed in monetary terms.
*   **Application:** Primarily used to justify a particular health service program to policymakers using economic logic.

#### 2. Cost-Effectiveness Analysis (CEA)
This is a more promising and widely used tool in the health field than CBA.

*   **Principle:** **Input** is expressed in monetary terms (Cost), but **Output** (Effectiveness) is expressed in **natural units** or results achieved.
*   **Output Units:** Number of lives saved, number of days free from disease, number of cases prevented, or years of life gained.
*   **Method:** It compares different interventions to see which one achieves the desired objective (e.g., reducing IMR) at the lowest cost.
*   **Advantage:** It bypasses the ethical and practical difficulty of putting a price tag on human life.
*   **Metric:** The results are often expressed as a **Cost-Effectiveness Ratio (CE Ratio)** = Cost of alternative / Effectiveness (non-monetary).

> **Clinical Relevance:** A study comparing [[DOTS]] (Directly Observed Treatment Short-course) vs. conventional treatment for Tuberculosis showed that DOTS was **2.4 to 4.2 times more cost-effective** based on cure rates and costs involved. This evidence supported the global shift to DOTS.

#### 3. Cost-Utility Analysis (CUA)
A specialized form of CEA where the quality of the health outcome is also measured.

*   **Metric:** Outcomes are expressed in Quality Adjusted Life Years (QALYs) or Disability Adjusted Life Years ([[Indicators of Health|DALY]]s).
*   **Application:** Useful when comparing interventions that affect both the **quantity** (length) and **quality** of life.

#### 4. Cost-Minimization Analysis (CMA)
*   Used when two interventions have **identical** outcomes/benefits.
*   The focus is strictly on finding the least expensive option.

#### 5. Other Quantitative Techniques
*   **Cost Accounting:** Provides basic data on the cost structure of a program (e.g., unit cost per patient). It is essential for cost control and planning.
*   **Input-Output Analysis:** Shows how much input (money/material) is needed to produce a unit of output (inoculations performed). Helps calculate the effects of changing inputs.
*   **[[Network Analysis]]:** Graphic plan of events to reach an objective. Includes PERT (Program Evaluation and Review Technique) and CPM (Critical Path Method) to identify the longest path (critical path) of a project to prevent delays.

---

#### Comparison: Cost-Benefit vs. Cost-Effectiveness

| Feature | Cost-Benefit Analysis (CBA) | Cost-Effectiveness Analysis (CEA) |
| :--- | :--- | :--- |
| **Measurement of Benefit** | Monetary terms (Money) | Natural units (Lives saved, cases cured) |
| **Focus** | Economic gain/Profitability | Technical efficiency/Health Impact |
| **Utility** | Long-term investment planning, Budgeting | Evaluation of specific health activities, Identifying weak points |
| **Demerits** | Indirect benefits often missed; Ethical issues in valuing life | Cannot compare interventions with totally different natural effects (e.g., blindness vs. death) |
| **Example** | Money saved by malaria control vs. Cost of DDT spray | Cost per case of TB cured; Cost per immunization |

---

### Mnemonic
To remember the difference between **CBA** and **CEA**:

*   **B** for **Benefit** = **B** for **Bucks** (Money/Monetary terms).
*   **E** for **Effectiveness** = **E** for **Effects** (Health effects/Natural units like lives saved).

---

> [!warning] Diagram Alert
> Flowchart showing the decision making process: Problem -> Alternative Solutions -> Cost Analysis -> Selection of Best Intervention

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
