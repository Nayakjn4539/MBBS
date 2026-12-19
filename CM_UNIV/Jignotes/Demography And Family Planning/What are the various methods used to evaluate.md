---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 251
---

# What are the various methods used to evaluate

### Methods for Evaluating Contraceptive Efficacy 

Contraceptive efficacy is assessed by measuring the number of unplanned (accidental) pregnancies that occur during a specified period of exposure and use of a given contraceptive method. 

There are **two primary methods** used to evaluate the effectiveness and safety of contraceptives:

#### 1. Pearl Index (PI) or Pearl Rate
The Pearl Index is the most common technique used in clinical trials to measure the effectiveness of a birth control method. 
*   **Definition:** It is defined as the number of contraceptive failures per 100 woman-years of exposure (HWY). 
*   **Interpretation:** A failure rate of 10 per HWY means that in the lifetime of an average woman (assuming a 25-year fertile period), about 2.5 accidental pregnancies would result. 

**Formulas for Pearl Index:**
There are two accepted formulas to calculate the Pearl Index based on the data available:

1. **Based on Months:** 
   $$\text{Failure rate per HWY} = \frac{\text{Total accidental pregnancies}}{\text{Total months of exposure}} \times 1200$$
   *(1200 represents the number of months in 100 years. Deduct 10 months for a full-term pregnancy and 4 months for an abortion from the total exposure)*.

2. **Based on Menstrual Cycles:** 
   $$\text{Failure rate per HWY} = \frac{\text{Total accidental pregnancies}}{\text{Total no. of menstrual cycles experienced}} \times 1300$$
   *(1300 is used assuming an average menstrual cycle is 28 days, equating to 13 cycles per year)*.

**Disadvantages/Limitations of Pearl Index:**
*   **Constant Rate Assumption:** It falsely assumes a constant failure rate over time, whereas failure rates usually decline with longer duration of use.
*   **Time-Bound:** It is usually based on a specific exposure period (typically one year) and fails to accurately compare methods across various durations.
*   **Ignores Dropouts:** It provides no information on factors like dissatisfaction, side effects, or loss to follow-up. 
*   *Note:* A minimum of 600 months of exposure is required before any firm conclusion can be reached.

#### 2. Life-Table Analysis (LTA)
Life-table analysis is considered the **best method** for assessing contraceptive failure rates.
*   **Definition:** It calculates a failure rate for *each month* of use. 
*   **Mechanism:** It yields a cumulative failure rate that compares methods across any specific length of exposure. Women who leave the study for reasons other than an unintended pregnancy are appropriately removed from the analysis, contributing their exposure only up to the time of their exit.
*   **Advantage over PI:** It overcomes the major limitation of the Pearl Index by accurately comparing methods at various durations of exposure. 

---

### Comparison Table: Pearl Index vs. Life-Table Analysis

| Feature | Pearl Index (PI) | Life-Table Analysis (LTA) |
| :--- | :--- | :--- |
| **Status** | Most Common Method | Best/Superior Method |
| **Unit of Measurement** | Failures per 100 woman-years (HWY) | Failure rate per month of use |
| **Failure Rate Over Time** | Assumes constant failure rate | Tracks cumulative failure rate accurately |
| **Handling of Dropouts** | Poor (Ignores loss to follow-up) | Excellent (Adjusts for dropouts dynamically) |

---

### 🧠 Mnemonic to Remember 
To remember the two methods of contraceptive evaluation, imagine a couple saying:
**"To avoid making new *LIFE*, wear *PEARLS* in bed!"**
*   **LIFE** = **Life**-Table Analysis (The *Best* Method)
*   **PEARLS** = **Pearl** Index (The *Most Common* Method)

---

### 🩺 Clinical Relevance
When a physician uses the **GATHER approach** (Greet, Ask, Tell, Help, Explain, Return) for contraceptive counseling, understanding these efficacy indices is critical. The "E" (Explain) heavily relies on communicating the exact Pearl Index or failure rate of a chosen method so the couple can make a truly informed decision. For example, a couple looking for a highly reliable spacing method must be warned that the Pearl Index of Coitus Interruptus is 18/HWY, whereas an Oral Contraceptive Pill is 0.1-0.5/HWY.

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
