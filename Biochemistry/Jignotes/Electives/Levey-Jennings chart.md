---
status: pending
tags: []
subject: Biochemistry
topic: Electives
up: 787
Date: 2026-06-29
Time: 11:59
video link:
---
# Levey-Jennings Chart

A **Levey-Jennings (LJ) chart** is a graphical tool used extensively in clinical laboratories to record and monitor internal quality control results during daily operations. It plots control values for a specific laboratory test over an extended period to ensure the ongoing *precision* (reproducibility) and *accuracy* of the analytical process before patient samples are evaluated.

### Structure of the Chart
*   **X-axis:** Represents time, typically plotted as consecutive days or consecutive control runs over the course of a month.
*   **Y-axis:** Represents the measured values of the control sample.
*   **Reference Lines:** 
    *   A central horizontal line represents the **calculated mean** of the control values.
    *   Parallel lines are drawn above and below the mean to represent the standard deviations (SD), specifically at +1SD, -1SD, +2SD, -2SD, +3SD, and -3SD.
*   **Normal Pattern:** Under optimal functioning, control results should randomly fluctuate above and below the central mean line, staying strictly within the acceptable limits of ±2SD.

```chartsview
type: Line
options:
  xField: Day
  yField: Value
  seriesField: Series
  smooth: false
data:
  # Day 1
  - { Day: "D1", Series: "Control Values", Value: 102 }
  - { Day: "D1", Series: "+3 SD", Value: 115 }
  - { Day: "D1", Series: "+2 SD", Value: 110 }
  - { Day: "D1", Series: "+1 SD", Value: 105 }
  - { Day: "D1", Series: "Mean", Value: 100 }
  - { Day: "D1", Series: "-1 SD", Value: 95 }
  - { Day: "D1", Series: "-2 SD", Value: 90 }
  - { Day: "D1", Series: "-3 SD", Value: 85 }
  # Day 2
  - { Day: "D2", Series: "Control Values", Value: 98 }
  - { Day: "D2", Series: "+3 SD", Value: 115 }
  - { Day: "D2", Series: "+2 SD", Value: 110 }
  - { Day: "D2", Series: "+1 SD", Value: 105 }
  - { Day: "D2", Series: "Mean", Value: 100 }
  - { Day: "D2", Series: "-1 SD", Value: 95 }
  - { Day: "D2", Series: "-2 SD", Value: 90 }
  - { Day: "D2", Series: "-3 SD", Value: 85 }
  # Day 3
  - { Day: "D3", Series: "Control Values", Value: 101 }
  - { Day: "D3", Series: "+3 SD", Value: 115 }
  - { Day: "D3", Series: "+2 SD", Value: 110 }
  - { Day: "D3", Series: "+1 SD", Value: 105 }
  - { Day: "D3", Series: "Mean", Value: 100 }
  - { Day: "D3", Series: "-1 SD", Value: 95 }
  - { Day: "D3", Series: "-2 SD", Value: 90 }
  - { Day: "D3", Series: "-3 SD", Value: 85 }
  # Day 4
  - { Day: "D4", Series: "Control Values", Value: 99 }
  - { Day: "D4", Series: "+3 SD", Value: 115 }
  - { Day: "D4", Series: "+2 SD", Value: 110 }
  - { Day: "D4", Series: "+1 SD", Value: 105 }
  - { Day: "D4", Series: "Mean", Value: 100 }
  - { Day: "D4", Series: "-1 SD", Value: 95 }
  - { Day: "D4", Series: "-2 SD", Value: 90 }
  - { Day: "D4", Series: "-3 SD", Value: 85 }
  # Day 5
  - { Day: "D5", Series: "Control Values", Value: 100 }
  - { Day: "D5", Series: "+3 SD", Value: 115 }
  - { Day: "D5", Series: "+2 SD", Value: 110 }
  - { Day: "D5", Series: "+1 SD", Value: 105 }
  - { Day: "D5", Series: "Mean", Value: 100 }
  - { Day: "D5", Series: "-1 SD", Value: 95 }
  - { Day: "D5", Series: "-2 SD", Value: 90 }
  - { Day: "D5", Series: "-3 SD", Value: 85 }
  # Day 6
  - { Day: "D6", Series: "Control Values", Value: 106 }
  - { Day: "D6", Series: "+3 SD", Value: 115 }
  - { Day: "D6", Series: "+2 SD", Value: 110 }
  - { Day: "D6", Series: "+1 SD", Value: 105 }
  - { Day: "D6", Series: "Mean", Value: 100 }
  - { Day: "D6", Series: "-1 SD", Value: 95 }
  - { Day: "D6", Series: "-2 SD", Value: 90 }
  - { Day: "D6", Series: "-3 SD", Value: 85 }
  # Day 7
  - { Day: "D7", Series: "Control Values", Value: 108 }
  - { Day: "D7", Series: "+3 SD", Value: 115 }
  - { Day: "D7", Series: "+2 SD", Value: 110 }
  - { Day: "D7", Series: "+1 SD", Value: 105 }
  - { Day: "D7", Series: "Mean", Value: 100 }
  - { Day: "D7", Series: "-1 SD", Value: 95 }
  - { Day: "D7", Series: "-2 SD", Value: 90 }
  - { Day: "D7", Series: "-3 SD", Value: 85 }
  # Day 8
  - { Day: "D8", Series: "Control Values", Value: 107 }
  - { Day: "D8", Series: "+3 SD", Value: 115 }
  - { Day: "D8", Series: "+2 SD", Value: 110 }
  - { Day: "D8", Series: "+1 SD", Value: 105 }
  - { Day: "D8", Series: "Mean", Value: 100 }
  - { Day: "D8", Series: "-1 SD", Value: 95 }
  - { Day: "D8", Series: "-2 SD", Value: 90 }
  - { Day: "D8", Series: "-3 SD", Value: 85 }
  # Day 9
  - { Day: "D9", Series: "Control Values", Value: 106 }
  - { Day: "D9", Series: "+3 SD", Value: 115 }
  - { Day: "D9", Series: "+2 SD", Value: 110 }
  - { Day: "D9", Series: "+1 SD", Value: 105 }
  - { Day: "D9", Series: "Mean", Value: 100 }
  - { Day: "D9", Series: "-1 SD", Value: 95 }
  - { Day: "D9", Series: "-2 SD", Value: 90 }
  - { Day: "D9", Series: "-3 SD", Value: 85 }
  # Day 10
  - { Day: "D10", Series: "Control Values", Value: 109 }
  - { Day: "D10", Series: "+3 SD", Value: 115 }
  - { Day: "D10", Series: "+2 SD", Value: 110 }
  - { Day: "D10", Series: "+1 SD", Value: 105 }
  - { Day: "D10", Series: "Mean", Value: 100 }
  - { Day: "D10", Series: "-1 SD", Value: 95 }
  - { Day: "D10", Series: "-2 SD", Value: 90 }
  - { Day: "D10", Series: "-3 SD", Value: 85 }
  # Day 11
  - { Day: "D11", Series: "Control Values", Value: 101 }
  - { Day: "D11", Series: "+3 SD", Value: 115 }
  - { Day: "D11", Series: "+2 SD", Value: 110 }
  - { Day: "D11", Series: "+1 SD", Value: 105 }
  - { Day: "D11", Series: "Mean", Value: 100 }
  - { Day: "D11", Series: "-1 SD", Value: 95 }
  - { Day: "D11", Series: "-2 SD", Value: 90 }
  - { Day: "D11", Series: "-3 SD", Value: 85 }
  # Day 12
  - { Day: "D12", Series: "Control Values", Value: 99 }
  - { Day: "D12", Series: "+3 SD", Value: 115 }
  - { Day: "D12", Series: "+2 SD", Value: 110 }
  - { Day: "D12", Series: "+1 SD", Value: 105 }
  - { Day: "D12", Series: "Mean", Value: 100 }
  - { Day: "D12", Series: "-1 SD", Value: 95 }
  - { Day: "D12", Series: "-2 SD", Value: 90 }
  - { Day: "D12", Series: "-3 SD", Value: 85 }
  # Day 13
  - { Day: "D13", Series: "Control Values", Value: 94 }
  - { Day: "D13", Series: "+3 SD", Value: 115 }
  - { Day: "D13", Series: "+2 SD", Value: 110 }
  - { Day: "D13", Series: "+1 SD", Value: 105 }
  - { Day: "D13", Series: "Mean", Value: 100 }
  - { Day: "D13", Series: "-1 SD", Value: 95 }
  - { Day: "D13", Series: "-2 SD", Value: 90 }
  - { Day: "D13", Series: "-3 SD", Value: 85 }
  # Day 14
  - { Day: "D14", Series: "Control Values", Value: 98 }
  - { Day: "D14", Series: "+3 SD", Value: 115 }
  - { Day: "D14", Series: "+2 SD", Value: 110 }
  - { Day: "D14", Series: "+1 SD", Value: 105 }
  - { Day: "D14", Series: "Mean", Value: 100 }
  - { Day: "D14", Series: "-1 SD", Value: 95 }
  - { Day: "D14", Series: "-2 SD", Value: 90 }
  - { Day: "D14", Series: "-3 SD", Value: 85 }
  # Day 15
  - { Day: "D15", Series: "Control Values", Value: 102 }
  - { Day: "D15", Series: "+3 SD", Value: 115 }
  - { Day: "D15", Series: "+2 SD", Value: 110 }
  - { Day: "D15", Series: "+1 SD", Value: 105 }
  - { Day: "D15", Series: "Mean", Value: 100 }
  - { Day: "D15", Series: "-1 SD", Value: 95 }
  - { Day: "D15", Series: "-2 SD", Value: 90 }
  - { Day: "D15", Series: "-3 SD", Value: 85 }
  # Day 16
  - { Day: "D16", Series: "Control Values", Value: 106 }
  - { Day: "D16", Series: "+3 SD", Value: 115 }
  - { Day: "D16", Series: "+2 SD", Value: 110 }
  - { Day: "D16", Series: "+1 SD", Value: 105 }
  - { Day: "D16", Series: "Mean", Value: 100 }
  - { Day: "D16", Series: "-1 SD", Value: 95 }
  - { Day: "D16", Series: "-2 SD", Value: 90 }
  - { Day: "D16", Series: "-3 SD", Value: 85 }
  # Day 17
  - { Day: "D17", Series: "Control Values", Value: 110 }
  - { Day: "D17", Series: "+3 SD", Value: 115 }
  - { Day: "D17", Series: "+2 SD", Value: 110 }
  - { Day: "D17", Series: "+1 SD", Value: 105 }
  - { Day: "D17", Series: "Mean", Value: 100 }
  - { Day: "D17", Series: "-1 SD", Value: 95 }
  - { Day: "D17", Series: "-2 SD", Value: 90 }
  - { Day: "D17", Series: "-3 SD", Value: 85 }
  # Day 18
  - { Day: "D18", Series: "Control Values", Value: 114 }
  - { Day: "D18", Series: "+3 SD", Value: 115 }
  - { Day: "D18", Series: "+2 SD", Value: 110 }
  - { Day: "D18", Series: "+1 SD", Value: 105 }
  - { Day: "D18", Series: "Mean", Value: 100 }
  - { Day: "D18", Series: "-1 SD", Value: 95 }
  - { Day: "D18", Series: "-2 SD", Value: 90 }
  - { Day: "D18", Series: "-3 SD", Value: 85 }
```
# Clinical Interpretation of the Chart

### 1. Normal Random Fluctuation (Days 1–5)
*   **Observation:** The first five data points fluctuate randomly across the central calculated mean ($\mu = 100$).
*   **Significance:** This represents *optimal laboratory functioning*. The analytical equipment is stable, and test reproducibility (precision) is excellent. 
*   **Statistical Limit:** Within a standard Gaussian distribution, $95\%$ of these normal control results will naturally fall strictly between the $+2SD$ and $-2SD$ limits.

### 2. Analytical Shift (Days 6–10)
*   **Observation:** There are *five consecutive values* on five consecutive days strictly grouped on the *same side* of the mean line, hovering constantly between $+1SD$ and $+2SD$.
*   **Significance:** This visual sequence confirms a **Shift**, which strongly indicates an abrupt **Systematic Error**.
*   **Root Causes:** Shifts are typically caused by sudden test system alterations. Common culprits include the introduction of a new batch of improperly calibrated reagents, failure of a light source, or an acute mechanical fault in the automated analyzer. 

### 3. Analytical Trend (Days 13–17)
*   **Observation:** Beginning at Day 13, the plotted measurements demonstrate *five consecutive values* tracing a *consistent and continuous upward increase* across multiple days.
*   **Significance:** This establishes a **Trend**, which acts as a marker of a progressively worsening **Systematic Error**.
*   **Root Causes:** Analytical trends usually reflect slow, evolving changes in the environment, such as the gradual deterioration of liquid reagents, slow aging of an instrument's lamp, or smoothly accumulating contamination within the laboratory testing apparatus.

### 4. Random Error Spike (Day 18)
*   **Observation:** The measurement suddenly leaps to 114, approaching the $+3SD$ boundary and severely violating the standard $+2SD$ threshold.
*   **Significance:** Because it breaks the routine pattern and jumps radically without predictable geometry, it constitutes a classic **Random Error**.
*   **Root Causes:** Random errors are unavoidable and arise from unpredictable, non-recurring events like transient voltage fluctuations, dirty glassware, temporary poor pipetting technique, or an air bubble trapped inside the sample line.

---
### Shift vs. Trend

| Error Type | Visual Pattern on Chart | Underlying Pathology of Test | Example Westgard Rule Triggered |
| :--- | :--- | :--- | :--- |
| **Shift** | Multiple consecutive points strictly on *one side* of the mean ($\vert \mu \vert$) line | **Systematic** (e.g., sudden mechanical fault) | **10 X** |
| **Trend** | Multiple consecutive points forming a steady *incline or decline* | **Systematic** (e.g., gradual reagent decay) | **4 1S** |

> **Mnemonic for Memorizing Systematic Chart Patterns:**
> *To recall the difference between the S-words and T-words:*
> **"Shift means Stuck, Trend means Traveling"**
> *   **S**hift = **S**tuck statically on one side of the mean.
> *   **T**rend = **T**raveling steadily up or down the graph.

---

### Types of Errors Detected

The Levey-Jennings chart is designed to visually expose two distinct categories of analytical errors in the laboratory:

1. **Random Error**
   *   **Definition:** An error that does not recur in a regular or predictable pattern.
   *   **Appearance on Chart:** Manifests as a single control result lying completely outside the established acceptable limits (e.g., beyond the ±2SD or ±3SD lines).
   *   **Common Causes:** Voltage fluctuations, temperature changes, dirty glassware, or improper pipetting techniques.

2. **Systematic Error**
   *   **Definition:** A recurring error inherent in the test procedure itself that consistently pushes all results higher or lower than the true value.
   *   **Appearance on Chart:** Manifests in two primary ways:
       *   **Shift:** Five consecutive control values on five consecutive days fall on the *same side* of the mean but remain at a relatively constant level.
       *   **Trend:** Five consecutive control values on five consecutive days show a *consistent and continuous increase or decrease*.
   *   **Common Causes:** Contamination or deterioration of reagents, aging of the light source, or a mechanical fault in the instrument.

---

### Interpretation: The Westgard Multirules

To provide a highly objective method for interpreting the Levey-Jennings chart, laboratories employ the **[[Westgard rules]]**. If a violation of these rules is detected, the test run must be **rejected**, and the underlying problem must be resolved before any patient samples can be processed. 

| Rule | Definition | Type of Error | Action Required |
| :--- | :--- | :--- | :--- |
| **1 2S** | One control exceeds 2SD from the mean; the other control is within normal limits. | *Warning Rule* | Initiates testing of controls by other rules; does not mandate immediate rejection. |
| **1 3S** | One control exceeds 3SD from the mean. | Random error | **Reject run** |
| **2 2S** | Two consecutive controls exceed 2SD from the mean on the *same side* (either +2SD or -2SD). | Systematic error | **Reject run** |
| **R 4S** | Two consecutive controls differ by >4SD (e.g., one control is +2SD and the other is -2SD). | Random error | **Reject run** |
| **4 1S** | Four consecutive controls exceed 1SD from the mean on the *same side* (either +1SD or -1SD). | Systematic error | **Reject run** |
| **10 X** | Ten consecutive controls fall on exactly the *same side* of the mean. | Systematic error | **Reject run** |

*Note: The data from Table 1.3 details how these combinations reliably separate random statistical noise from true systematic flaws in the testing apparatus.*

> **Mnemonic for Westgard Error Types:** 
> *Think of the numbers:* 
> **"1-3 and R-4 are Random and Wild"** (Rules **1 3S** and **R 4S** detect wild, unpredictable jumps, indicating *Random errors*). 
> **"2-4-10 represent a Trend"** (Rules **2 2S**, **4 1S**, and **10 X** require multiple consecutive points on the same side, indicating a *Systematic error* like a shift or trend).
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
