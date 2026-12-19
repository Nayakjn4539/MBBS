---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 428
---

# Define Cost effective and Cost benefit analysis

### **Cost-Benefit Analysis (CBA) and Cost-Effective Analysis (CEA)**

#### **1. Cost-Benefit Analysis (CBA)**
**Definition:**
Cost-Benefit Analysis is a quantitative economic technique that compares the economic advantages (benefits) of a health program with the disadvantages (costs) of undertaking it. 

*   **Unit of Measurement:** Both inputs (costs) and outputs (benefits) are measured purely in **_<u>monetary terms</u>_** (e.g., Dollars, Rupees).
*   **Purpose:** It determines whether a program is economically sound and helps administrators select the best option among several alternative programs based on the highest financial returns.
*   **Example of Outcome:** Calculating the financial savings from prevented disease treatments, avoided invalidity expenses, and prevented wage losses against the monetary cost of implementing a new control program.
*   **Major Limitation:** It is highly controversial and practically difficult to assign a precise monetary value to human life, suffering, or a prevented disability (e.g., calculating the exact "price" of curing a leprosy case or averting an infant death).

#### **2. Cost-Effective Analysis (CEA)**
**Definition:**
Cost-Effective Analysis evaluates and compares interventions by organizing information so that the financial costs of alternatives and their effectiveness in meeting a given objective can be compared systematically. 

*   **Unit of Measurement:** Inputs (costs) are measured in **_<u>monetary terms</u>_**, but outputs (benefits) are measured in **_<u>natural or clinical units</u>_** (e.g., number of lives saved, disease cases prevented, days free of illness, reduction in blood pressure).
*   **Purpose:** It helps decision-makers choose the alternative that provides the highest health gain for a given investment of limited funds.
*   **Cost-Effectiveness (CE) Ratio:** This is calculated by dividing the cost of the alternative (in money) by the effectiveness of that alternative (in non-monetary health units).
*   **Preference:** CEA has largely superseded CBA in the healthcare sector because it bypasses the ethical and technical problems of allocating a monetary value to human life and suffering.

---

### **Key Differences Between CBA and CEA**

| Feature | Cost-Benefit Analysis (CBA) | Cost-Effective Analysis (CEA) |
| :--- | :--- | :--- |
| **Primary Focus** | Financial return on investment | Health outcomes per unit of cost |
| **Measurement of Benefits** | Evaluated purely in **monetary terms** | Evaluated in **natural/health units** |
| **Example of Outcome** | *Cost saved* by a health program | *Lives saved* by a health program |
| **Applicability in Health** | Limited (hard to value human life) | Highly applicable and widely preferred |
| **Final Output Metric** | Benefit-to-Cost Ratio | Cost-Effectiveness Ratio (e.g., Cost per life saved) |

---

### **Mnemonic to Remember**
To easily recall the difference between the two evaluation methods, just remember the acronyms:
*   **CBA** = **<u>C</u>**ounting **<u>B</u>**ucks **<u>A</u>**ccurately! (*Both cost and benefit are measured in money/bucks*).
*   **CEA** = **<u>C</u>**ounting **<u>E</u>**ffects **<u>A</u>**ccurately! (*Cost is in money, but effectiveness is measured in actual health effects/events*).

---

### **Clinical & Public Health Relevance**
In public health planning, administrators face a constant *scarcity of resources* and must make difficult choices regarding where to allocate funds. When deciding whether to fund a new vaccination campaign or expand a hospital ward, **Cost-Effective Analysis (CEA)** allows planners to evaluate which intervention saves more lives (or yields more Quality-Adjusted Life Years - QALYs) per $100,000 spent. For instance, the Directly Observed Treatment Short-course (DOTS) for tuberculosis was widely adopted globally after cost-effectiveness analysis proved it to be significantly cheaper for the health system and vastly more effective in curing patients compared to conventional treatments.

> [!warning] Diagram Alert
> Flowchart illustrating Health Economics Evaluation: showing "Inputs (Money)" leading to "Outputs", branching into "Monetary Units = Cost-Benefit Analysis (CBA)" and "Natural Health Units = Cost-Effective Analysis (CEA)"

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
