---
status: Exam2
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 618
---

# Compare Cost effective and cost benefit analysis

### Cost-Benefit Analysis (CBA) vs. Cost-Effective Analysis (CEA)

**Cost-Benefit Analysis (CBA)** is a quantitative health management and economic evaluation technique where both the inputs (costs) and the outputs (benefits) of a health program are measured strictly in **monetary terms**. It determines the net economic gain or loss to society by comparing the financial investment against the financial savings generated (e.g., treatment expenses avoided, invalidity expenses saved, or wages preserved).

**Cost-Effective Analysis (CEA)** is a similar planning tool, but while costs are measured in monetary terms, the outputs (benefits) are measured in **natural, non-monetary, or clinical units**. These units can be human lives saved, cases of disease averted, or reduction in blood pressure. CEA is widely considered the more practical and promising tool in the health sector because it bypasses the ethical and practical dilemmas of assigning a monetary value to human life and suffering.

---

### Comparative Differences: CBA vs. CEA

| Parameter | Cost-Benefit Analysis (CBA) | Cost-Effective Analysis (CEA) |
| :--- | :--- | :--- |
| **Basic Concept** | Compares economic costs against economic benefits. | Compares economic costs against clinical/health outcomes. |
| **Measurement of Benefit** | Strictly monetary terms (e.g., Rupees, Dollars). | Natural or clinical endpoints (e.g., lives saved, disease-free days). |
| **Expressed As** | Cost-Benefit Ratio (Monetary ÷ Monetary). | Cost-Effectiveness Ratio (Monetary ÷ Non-monetary effect). |
| **Examples of Output** | Financial savings from sickness avoided, wages recovered. | Number of immunizations given, Quality-Adjusted Life Years (QALYs) gained, drop in cholesterol. |
| **Primary Utility** | Useful for macro-level budgeting and comparing completely different sectors (e.g., Health vs. Defense vs. Education). | Useful for evaluating alternative health activities to see which yields the highest health gain for a fixed budget. |
| **Key Advantages** | Helps justify a health program's existence to policymakers by showing economic returns to the society. | Highly practical because health administrators do not have to place a controversial "price tag" on human life. |
| **Major Limitations** | Highly subjective; indirect health benefits are frequently missed; difficult to assign money value to human suffering. | Cannot easily compare interventions that have entirely different natural outcomes (e.g., preventing fractures vs. lowering blood pressure). |

---

### 🧠 Mnemonic to Remember

To easily recall the difference between the two techniques on an exam:
*   **CBA** = **C**ounting **B**ucks **A**lways 
    *(Benefits are measured exclusively in "bucks"/money).*
*   **CEA** = **C**ounting **E**very **A**live-person 
    *(Benefits are measured in clinical effects, like keeping people alive).*

---

### 🏥 Clinical and Public Health Relevance

*   **Tuberculosis Treatment Strategy:** When comparing Directly Observed Treatment Short-course (DOTS) with conventional TB treatment, planners use **Cost-Effective Analysis (CEA)**. Studies have shown that DOTS is up to 4.2 times more cost-effective because it yields much higher *cure rates* (the clinical effectiveness metric) at a lower overall cost to the health system and the patient. 
*   **Resource Allocation:** If a public health administrator has a fixed budget of ₹100,000 for child survival, they can use CEA to evaluate whether spending it on an immunization campaign (Alternative A) or a mobile curative clinic (Alternative B) will result in a higher number of lives saved per Rupee spent.
*   **Evaluating Drug Regimens:** If Drug A cures an infection in 95% of children but costs twice as much as Drug B (which cures 90% of children), CEA helps the practitioner decide if the 5% marginal increase in clinical effectiveness justifies double the financial cost.

> [!warning] Diagram Alert
> A flowchart detailing Health Program Inputs (Money/Resources) branching into two separate evaluation pathways: The CBA pathway ending in Financial Savings ($), and the CEA pathway ending in Health Outcomes (Lives Saved/QALYs gained).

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
