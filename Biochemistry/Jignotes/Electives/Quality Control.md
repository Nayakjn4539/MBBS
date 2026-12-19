---
status: pending
tags: []
subject: Biochemistry
topic: Electives
up: 786
Date: 2026-06-29
Time: 11:47
video link:
---
# Quality Control and Quality Assurance in Biochemical Laboratories

## Definitions and Purposes
**Quality Assurance (QA)** is a comprehensive process that ensures the highest quality of laboratory results by closely monitoring the preanalytical, analytical, and postanalytical phases of testing. **Quality Control (QC)** specifically focuses on the analytical phase and involves the systematic monitoring of analytical processes using control samples to verify the accuracy and reproducibility of patient results. 

The primary purpose of quality control in measurement is not to completely eliminate errors—as this is virtually impossible—but to reduce them to an acceptable level. Any error in the clinical biochemistry laboratory can severely jeopardize the lives of patients, making the identification and rectification of these errors of utmost importance. 

## Characteristics of Measurement
An ideal biochemical test must be both accurate and precise. 

| Characteristic | Definition | Interpretation |
| :--- | :--- | :--- |
| **Accuracy (Trueness)** | The degree of closeness of a measured or calculated quantity to its actual or true value. | Indicates how close the test result is to the gold standard or expected mean. |
| **Precision (Reliability/Reproducibility)** | The ability of a test to reproduce the same result (or closely clustered results) when the same sample is tested multiple times. | Measured using Standard Deviation (SD) or Coefficient of Variation. A smaller SD indicates better precision. |

**Mathematical Measurement of Precision:**
Standard deviation is calculated to determine the precision and dispersion of the test results:
$$
\text{SD} = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n-1}}
$$
*Where $x_i$ represents individual values, $\bar{x}$ is the mean, and $n$ is the total number of values.*

## Types of Analytical Errors
Errors in the laboratory are predominantly classified into two categories: random errors and systematic errors.

| Type of Error | Description | Common Causes | Detection in QC |
| :--- | :--- | :--- | :--- |
| **Random Error** | An error that does not recur in a regular pattern during repeated measurements. | Voltage fluctuations, temperature changes, dirty glassware, or interfering substances in the sample. | Indicated by a single control result wildly deviating from the mean (e.g., violation of $1_{3S}$ or $R_{4S}$ rules). |
| **Systematic Error** | A recurring error inherent in the test procedure that remains constant and pushes results consistently higher or lower than the actual value. | Contamination or deterioration of reagents, mechanical faults in the instrument, or erroneous calibration. | Indicated by a *shift* or *trend* on the control chart (e.g., violation of $2_{2S}$, $4_{1S}$, or $10_{X}$ rules). |

*Note on Absolute Deviations:* In assessing acceptable error margins, the absolute deviation from the mean, calculated as $\vert x_i - \bar{x} \vert$, is continuously monitored to ensure it falls within the acceptable standard deviation limits.

## Internal Quality Control (IQC)
Internal quality control relies heavily on the daily use of control samples (samples with known concentrations of the analyte) which are processed exactly like patient samples. At least two controls (one high and one low) should be run with patient samples or at least thrice in a 24-hour period.

### Levey-Jennings (L-J) Chart
Results of control samples are recorded and plotted on a **[[Levey-Jennings chart]]**. 
*   This graph plots all control values over an extended period against the established mean and standard deviations (SD). 
*   The median line represents the actual target value, and test findings are plotted around this line based on their closeness to the actual value.
*   If all control values fall within the acceptable limit of Mean $\pm$ 2SD, the test runs for that period are deemed acceptable.

### Delta Check
A delta check is the process of comparing a patient's current laboratory values with their previous results over a period of time. Since a patient's physiological state usually does not change drastically in a short time, a failed delta check (a massive deviation) alerts the lab to either a significant medical change or a preanalytical/analytical error, such as a specimen mix-up.

## Westgard Multirules
[[Westgard rules]] are specific statistical criteria applied to the Levey-Jennings chart to determine whether an analytical run is "in control" or needs to be rejected.

| Rule | Description | Interpretation & Action |
| :--- | :--- | :--- |
| **$1_{2S}$** | One control observation exceeds $\pm$ 2SD from the mean. | **Warning rule:** Initiates testing of controls by other rules. |
| **$1_{3S}$** | One control observation exceeds $\pm$ 3SD from the mean. | **Random error:** Reject the run. |
| **$2_{2S}$** | Two consecutive controls exceed $\pm$ 2SD from the mean on the same side. | **Systematic error:** Reject the run. |
| **$R_{4S}$** | Two consecutive controls differ by more than 4SD (one is +2SD, the other is -2SD). | **Random error:** Reject the run. |
| **$4_{1S}$** | Four consecutive controls exceed $\pm$ 1SD from the mean on the same side. | **Systematic error:** Reject the run. |
| **$10_{X}$** | Ten consecutive controls fall on one side of the mean. | **Systematic error:** Reject the run. |

> **💡 Funny & Easy Mnemonic for Westgard Rule Violations:**
> **"13 Rats, 4 Random Spiders, 22 Snakes, 41 Snails, 10 X-treme Slugs"**
> *   **13 R**ats = **$1_{3S}$** -> **R**andom error
> *   **4 R**andom Spiders = **$R_{4S}$** -> **R**andom error
> *   **22 S**nakes = **$2_{2S}$** -> **S**ystematic error
> *   **41 S**nails = **$4_{1S}$** -> **S**ystematic error
> *   **10 X**-treme **S**lugs = **$10_{X}$** -> **S**ystematic error

## External Quality Control (EQC)
External quality control involves proficiency testing programs conducted by an external government agency or commercial company. 
1.  A pooled, unknown sample is sent to multiple participating laboratories.
2.  Each laboratory analyzes the specimen and submits the results back to the agency.
3.  The agency evaluates the results and establishes a target mean.
4.  **Acceptability criteria:** A laboratory's result is considered acceptable if it falls within $\pm$ 2SD of the combined mean, or is within $10\%$ of the target value.
5.  If a proficiency testing program is unavailable, laboratories must validate their test results every 6 months by splitting a sample and comparing results with a reference laboratory.

$$
\text{Acceptable EQC limit} \approx \text{Target} \pm 10\%
$$

## Elements of Quality Assurance (QA)
To maintain a high standard, a biochemistry laboratory must enforce strict QA protocols that govern everything outside and inside the direct test analysis:
*   **Documentation:** Development and regular monitoring of Standard Operating Procedures (SOPs) for all tests and activities.
*   **Preanalytical controls:** Proper patient identification, sample labeling, transport, and storage to prevent sample deterioration or hemolysis.
*   **Analytical controls:** Use of valid, unexpired test kits, properly stored reagents, and calibrated instruments.
*   **Blanks & Spikes:** Use of trip blanks to rule out shipping contamination, matrix-fortified blanks to determine bias, and sample blanks to ensure no interfering peaks exist in the methodology.
*   **Postanalytical controls:** Accurate documentation with proper units, correct reference ranges, and immediate reporting of critical (panic) values to the physician.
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
