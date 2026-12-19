---
status: pending
tags: []
subject: Biochemistry
topic: Electives
up: 788
Date: 2026-06-29
Time: 12:44
video link:
---
# Westgard Rules in Clinical Pathology

**Westgard Multirules** are a set of standard statistical quality control rules used in clinical laboratories. They are designed to monitor the accuracy and precision of analytical test runs. The rules are applied to control values that are plotted on a **Levey-Jennings chart** to determine whether a specific testing sequence is acceptable or must be rejected. 
### Purpose and Application
*   **Quality Control (QC):** A control is a sample containing an analyte of interest with a known concentration. It is physically and chemically similar to the patient's sample and is tested in exactly the same manner. 
*   **Testing Frequency:** At least two controls (one low and one high) are used for quantitative estimation and must be run alongside patient samples, or at least thrice in a 24-hour period.
*   **Interpretation:** The control results are recorded daily on a Levey-Jennings chart. Westgard rules dictate whether the plotted points indicate a stable testing environment. 
*   **Action:** If a violation of the rejection rules is detected, the test run is immediately rejected, patient results are withheld, and the problem must be resolved before any further patient samples are tested.

### Types of Laboratory Errors Detected
Westgard rules are specifically designed to differentiate between two major categories of analytical errors:

1.  **Random Error**
    *   An error that does not recur in a regular pattern across measurements.
    *   *Causes:* Voltage fluctuations, temperature changes, dirty glassware, or interfering substances present in the patient sample (due to diet or drugs).
    *   *Chart Indication:* A single control result lying significantly outside the established limit, typically violating the $1_{3S}$ or $R_{4S}$ rules.
2.  **Systematic Error**
    *   A recurring or constant error inherent in the test procedure that affects all results, shifting them consistently higher or lower than the actual value.
    *   *Causes:* Contamination or deterioration of reagents, or a mechanical/calibration fault in the instrument.
    *   *Chart Indication:* Seen as a **shift** (consecutive values falling on the same side of the mean at a constant level) or a **trend** (consecutive values showing a consistent increase or decrease). This typically violates the $2_{2S}$, $4_{1S}$, or $10_{x}$ rules.

### The Six Basic Westgard Multirules
The rules are expressed in the format **$N_{L}$**, where **N** is the number of control observations and **L** is the statistical limit (usually a multiple of the Standard Deviation, SD).

| Rule | Description | Type of Error | Action Required |
|---|---|---|---|
| **$1_{2S}$** | One control observation exceeds $2$ SD from the mean (either $+2$ SD or $-2$ SD), while the other control remains within normal limits. | N/A | **Warning:** This acts as a trigger. It initiates the testing of the control data by the other Westgard rules. |
| **$1_{3S}$** | One control observation exceeds $3$ SD from the mean. | Random Error | **Reject run** |
| **$2_{2S}$** | Two consecutive control observations exceed $2$ SD from the mean on the *same side* (either both $> +2$ SD or both $< -2$ SD). | Systematic Error | **Reject run** |
| **$R_{4S}$** | Two consecutive controls differ by more than $4$ SD. For example, if one control is $+2$ SD and the next is $-2$ SD, the absolute difference $\vert (+2) - (-2) \vert$ equals $4$ SD. | Random Error | **Reject run** |
| **$4_{1S}$** | Four consecutive control observations exceed $1$ SD from the mean on the *same side* (either all $> +1$ SD or all $< -1$ SD). | Systematic Error | **Reject run** |
| **$10_{x}$** | Ten consecutive control observations fall on *one side* of the mean. | Systematic Error | **Reject run** |

### Statistical Basis: Standard Deviation and the Gaussian Curve
Westgard rules rely on the normal Gaussian distribution of control values. The reference ranges and limits are established by measuring the analyte in a large number of normal subjects to calculate the mean ($\bar{x}$) and the standard deviation (SD). 

*   **Mean $\pm 1$ SD** incorporates $68\%$ of all values.
*   **Mean $\pm 2$ SD** incorporates $95\%$ of all values.
*   **Mean $\pm 3$ SD** incorporates $99\%$ of all values.

The Standard Deviation is calculated using the following formula:

$$
SD = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}}
$$

*(Where $x_i$ is the individual value, $\bar{x}$ is the mean, and $n$ is the total number of values).*

### Diagnostic Mnemonic for Clinical Recall
To easily remember which rules correspond to which type of error, use this simple breakdown:
*   **Random Errors = Odd or Extreme:** The $1_{3S}$ (one massive deviation) and $R_{4S}$ (a massive range/swing between two points) rules flag unpredictable, random mistakes.
*   **Systematic Errors = Even and Consecutive:** The $2_{2S}$, $4_{1S}$, and $10_{x}$ rules require multiple, consecutive failures on the exact same side of the mean, proving a continuous machine or reagent bias.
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
