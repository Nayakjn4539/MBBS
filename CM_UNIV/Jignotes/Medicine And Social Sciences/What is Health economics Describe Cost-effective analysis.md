---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 418
---

# What is Health economics Describe Cost-effective analysis

# Health Economics

### Definition and Scope
**Health economics** is the discipline that determines the price and the quantity of limited financial and non-financial resources devoted to the care of the sick and the promotion of health. 
*   It covers the medical industry as a whole and extends into fields such as the economic analysis of the cost of diseases, the benefits of health programs, and the returns from investment in medical training and research. 
*   **<u>Aim</u>:** To quantify the resources used in health service delivery over time, and to organize, allocate, and manage them so they are utilized with **maximum efficiency** to achieve optimal individual and national productivity.

### Types of Economic Evaluation in Health
There are four main types of economic analysis used to guide resource allocation:
1.  *Cost-minimization:* Compares only inputs; outputs are assumed equal.
2.  *Cost-benefit:* All outputs/benefits are measured purely in *monetary terms*.
3.  *Cost-effectiveness:* Outputs are measured in *clinical or functional units* (e.g., lives saved, blood pressure reduction).
4.  *Cost-utility:* Measures outcomes in quality-adjusted life years (QALYs).

**Mnemonic to remember types of economic analysis:** 
**M**y **B**ig **E**lephant **U**nicycle
*   **M**inimization (Cost-Minimization)
*   **B**enefit (Cost-Benefit)
*   **E**ffectiveness (Cost-Effectiveness)
*   **U**tility (Cost-Utility)

---

# Cost-Effective Analysis (CEA)

### What is it?
**Cost-effectiveness analysis (CEA)** is a formal planning and evaluation technique that incorporates both economic and technical components. It systematically compares the costs of alternative interventions against their effectiveness in meeting a specific objective. 
*   It is considered a **more promising and practical tool** in the health field than Cost-Benefit Analysis (CBA). 
*   Instead of attempting to place a monetary value on a human life, the benefit/output is expressed strictly in **<u>results achieved</u>**—such as the number of human lives saved, sickness avoided, or functional status improved. 

### The Three Distinct Sub-processes of CEA
To successfully perform a Cost-Effective Analysis, a health administrator must go through:
1.  **<u>C</u>ost Calculation:** Developing comprehensive cost stream data and analyzing the cost of each alternative.
2.  **<u>E</u>ffectiveness Estimation:** Analyzing the clinical/health effectiveness of each alternative.
3.  **<u>A</u>nalysis of the Relationship:** Comparing the relationship between the costs and the effectiveness of each alternative to find the superior choice. 
*(Hint: The steps directly spell **CEA**!)*

### The Cost-Effectiveness Ratio
The efficiency of a program is mathematically derived using the **CE Ratio**:
*   **CE Ratio = Cost of the alternative (Monetary Terms) / Effectiveness of the alternative (Non-monetary Terms)**.

> [!warning] Diagram Alert
> A flowchart showing inputs (Money/Resources) going into an Intervention Box, resulting in outputs (Lives Saved/Clinical Endpoints), demonstrating how the CE Ratio is mathematically calculated by dividing Input by Output

### Cost-Effectiveness vs. Cost-Benefit Analysis
Students frequently confuse these two foundational concepts. Here is a clear comparison for your exams:

| Feature | Cost-Effectiveness Analysis (CEA) | Cost-Benefit Analysis (CBA) |
| :--- | :--- | :--- |
| **Output/Benefit Measurement** | Measured in **natural/clinical units** (e.g., lives saved, days free of disease, cure rate). | Measured strictly in **monetary terms** (e.g., dollars/rupees saved). |
| **Denominator in Ratio** | Non-monetary. | Monetary. |
| **Practicality in Health** | Highly practical and widely used. | Less practical (difficult to assign a financial value to a human life or suffering). |
| **Objective** | Identifies the cheapest way to achieve a *specific clinical goal*. | Identifies if a project offers an *overall net economic welfare gain*. |

### Clinical Relevance & Real-World Application
**Tuberculosis Management (DOTS vs. Conventional Therapy):**
A highly practical application of CEA was used to evaluate the implementation of **Directly Observed Treatment, Short-course (DOTS)**. 
*   Researchers calculated patient costs, community costs, and treatment management costs (the *monetary inputs*).
*   They compared these against the **cure rates** (the *clinical effectiveness*) of DOTS versus conventional tuberculosis treatment.
*   *Conclusion:* The CEA revealed that DOTS was **2.4 to 4.2 times more cost-effective** than conventional treatment, providing the economic and clinical justification to replace standard therapy globally. 

**Child Survival Strategies:**
When comparing an immunization campaign (Strategy A) costing ₹25,000 that saves 100 lives, versus a curative treatment approach (Strategy B) costing ₹25,000 that saves 15 lives, CEA easily proves Strategy A is superior. Strategy A costs ₹250 per life saved, whereas Strategy B costs ₹1,677 per life saved.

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
