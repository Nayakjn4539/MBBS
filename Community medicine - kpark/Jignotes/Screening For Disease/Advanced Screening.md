---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 34.2
Date: 2026-07-28
Time: 11:17
video link:
---
# Advanced Screening
In advanced epidemiological screening and diagnostic testing, evaluating the true utility of a test requires moving beyond basic sensitivity and specificity. Likelihood Ratios (LR) and Receiver Operating Characteristic (ROC) curves are advanced biostatistical tools used to determine the diagnostic power, establish optimal clinical cut-off points, and directly influence clinical decision-making.

## Likelihood Ratios (LR)
Likelihood ratios incorporate both the sensitivity and specificity of a test into a single metric, providing a direct estimate of how much a specific test result will change the odds of a patient having a disease. Unlike predictive values, likelihood ratios are independent of the disease prevalence in the population, making them highly robust tools for clinical settings.
### 1. Positive Likelihood Ratio (LR+)
The positive likelihood ratio indicates how much the odds of the disease increase when a screening test returns a positive result. It is the ratio of the probability of a positive test in a diseased individual to the probability of a positive test in a healthy individual.
- It tells how common a positive result is in a sick individual. 
$$ LR^{+} = \frac{Sensitivity}{1 - Specificity} $$

### 2. Negative Likelihood Ratio (LR-)
The negative likelihood ratio indicates how much the odds of the disease decrease when a screening test returns a negative result. It represents the ratio of the probability of a negative test in a diseased individual to the probability of a negative test in a healthy individual.
- It tells how common a negative result is in a healthy individual. 
$$ LR^{-} = \frac{1 - Sensitivity}{Specificity} $$

### Application: Calculating Post-Test Odds
To apply likelihood ratios in clinical practice, one must first determine the pre-test odds of the disease. For screening, the pre-test probability is estimated by the disease prevalence in the population; for diagnostic testing, it is based on the clinical presentation.

First, convert the pre-test probability to pre-test odds:

$$ Odds_{pre} = \frac{Probability_{pre}}{1 - Probability_{pre}} $$

Next, multiply the pre-test odds by the likelihood ratio to determine the post-test odds:

$$ Odds_{post} = Odds_{pre} \times Likelihood Ratio $$

Finally, convert the post-test odds back to a post-test probability (which is equivalent to the Positive Predictive Value for a positive test result):

$$ Probability_{post} = \frac{Odds_{post}}{1 + Odds_{post}} $$

A likelihood ratio nomogram can also be used to graphically and rapidly convert pre-test probabilities into post-test probabilities without manual calculation.

---
## Receiver Operating Characteristic (ROC) Curve
Many screening and diagnostic tests yield continuous results (e.g., blood pressure, serum prostate-specific antigen, blood glucose) rather than simple binary outcomes. A Receiver Operating Characteristic (ROC) curve is a graphical representation that evaluates the predictive capability of a continuous test across all possible cut-off values.

### Structure of the ROC Curve
The ROC curve is constructed by plotting two key parameters against each other for every possible cut-off point of the continuous variable:
- **Y-Axis:** Sensitivity (True Positive Rate)
- **X-Axis:** $1 - Specificity$ (False Positive Rate)
In clinical testing, the primary utility of the ROC curve is to determine the optimal diagnostic cut-off point and to compare the validity of multiple testing modalities. It provides a visual trade-off: as you lower the cut-off to increase sensitivity, you inherently decrease specificity (thus increasing $1 - Specificity$).

### The C-Statistic (Area Under the Curve - AUC)
The overall predictive capacity of the continuous test is quantified by the C-statistic, which measures the Area Under the ROC Curve (AUC).
- A C-statistic of 100% (1.0) represents a perfect test.
- A C-statistic of 50% (0.5) represents a test that is no better than random chance.
- A C-statistic greater than 80% (0.8) indicates generally good overall predictive capacity.

When comparing two different tests (e.g., standard troponin versus high-sensitivity troponin), their respective ROC curves can be superimposed on the same graph, and the test with the higher C-statistic provides better overall validity.

### Determining the Optimal Cut-off
Mathematically, the point on the ROC curve that lies closest to the upper left-hand corner represents the optimal trade-off between sensitivity and specificity. However, the actual clinical cut-off chosen also heavily depends on the prevalence of the disease, the natural history of the condition, and the clinical/economic costs associated with false-positive versus false-negative results.

### Interpretation of ROC Curve Shapes

|Curve Trajectory|Clinical Interpretation|Statistical Characteristics|
|:--|:--|:--|
|**Straight diagonal line at 45 degrees**|Completely uninformative test (no benefit over random chance)|Sensitivity and Specificity values expected by chance alone. AUC = 0.50|
|**Curve bowing above the 45-degree line**|Fair to Good diagnostic capability|Test successfully discriminates between diseased and non-diseased states|
|**Uppermost line touching Y-axis, then horizontal**|Excellent/Perfect diagnostic capability|100% Sensitivity and 100% Specificity. AUC = 1.0|
### X:Y ratios
While evaluating diagnostic and screening tests using a Receiver Operating Characteristic (ROC) curve, the requirement for the $X:Y$ ratio to be less than one is a fundamental rule of test validity and discriminatory power.

To understand why this is the case, we must first look at what the $X$ and $Y$ axes represent on an ROC curve:
- **X-axis ($X$):** Represents $1 - Specificity$, which is the **False Positive Rate (FPR)**. It measures the proportion of healthy individuals who are incorrectly identified as having the disease.
- **Y-axis ($Y$):** Represents Sensitivity, which is the **True Positive Rate (TPR)**. It measures the proportion of diseased individuals who are correctly identified as having the disease.
#### Reasoning
The $X:Y$ ratio evaluates the trade-off between the False Positive Rate and the True Positive Rate:

$$ \text{Ratio} = \frac{X}{Y} = \frac{1 - Specificity}{Sensitivity} $$

For a screening or diagnostic test to be considered "good" or clinically useful, it must be able to correctly identify the disease (True Positives) at a higher rate than it incorrectly flags healthy individuals (False Positives). Mathematically, this means that your $Y$ value must always be strictly greater than your $X$ value at any optimal clinical cut-off point.

When $Y > X$, dividing a smaller $X$ by a larger $Y$ will mathematically always yield a ratio of less than 1.

$$ \frac{X}{Y} < 1 $$

#### Visualizing the Ratio on the ROC Curve
The $X:Y$ ratio directly dictates the shape and trajectory of the ROC curve:
1. **When $X:Y < 1$ (The Ideal Scenario):** Because the True Positive Rate ($Y$) climbs faster than the False Positive Rate ($X$), the resulting curve will bow upward and to the left. The further the ratio drops below 1 (approaching 0), the closer the curve gets to the upper-left corner, indicating a highly accurate test with a high Area Under the Curve (AUC).
2. **When $X:Y = 1$ (Random Chance):** If the False Positive Rate perfectly equals the True Positive Rate, the test has an $X:Y$ ratio of exactly 1. This graphs as a straight 45-degree diagonal line running from the origin to the top-right corner. It means the test is completely uninformative and performs no better than random guessing (AUC = 0.50).
3. **When $X:Y > 1$ (Worse than Chance):** If a test yields a higher rate of false positives than true positives, the ratio exceeds 1. The curve would bow _below_ the 45-degree diagonal line, meaning the test is actively misleading and performing worse than random chance.

#### Summary Table of $X:Y$ Ratios

|$X:Y$ Ratio|Mathematical Relationship|Clinical & Graphical Interpretation|
|:--|:--|:--|
|**$< 1$**|$X < Y$|**Valid/Good Test:** The test successfully discriminates between states. The ROC curve bows above the 45-degree line.|
|**$= 1$**|$X = Y$|**Uninformative Test:** The test offers no benefit over random chance. The ROC curve is a straight 45-degree diagonal line.|
|**$> 1$**|$X > Y$|**Invalid Test:** The test is worse than chance, producing more false alarms than true detections. The ROC curve bows below the diagonal line.|

Therefore, ensuring the $X:Y$ ratio is less than 1 guarantees that the diagnostic test actually has predictive validity and a higher likelihood of correctly diagnosing the patient than incorrectly alarming them.
### Prostate-Specific Antigen (PSA) Example
A classic clinical example used to understand the Receiver Operating Characteristic (ROC) curve is the Prostate-Specific Antigen (PSA) test, which is utilized as a screening and diagnostic tool for prostate cancer.

Many clinical tests, like the PSA test, yield naturally continuous results rather than simple binary (positive/negative) outcomes. Because these results can theoretically take on an infinite number of values, clinicians must establish a specific pre-determined cut-off point to classify a test as "positive" or "negative".

Every possible cut-off value alters the validity of the test, creating a direct trade-off between Sensitivity (True Positive Rate) and Specificity (True Negative Rate).

### The PSA Test Data
To construct an ROC curve, we evaluate the test's performance across multiple cut-off points. The table below demonstrates the Sensitivity and Specificity for various PSA cut-off values.

For the ROC curve, the X-axis represents the False Positive Rate, which is calculated mathematically as $1 - \text{Specificity}$. The Y-axis represents the True Positive Rate, which is the Sensitivity.

|Cut-off Value (ng/mL)|Definition of Positive Test|Sensitivity (TPR)|Specificity|$1 - \text{Specificity}$ (FPR)|
|:--|:--|:--|:--|:--|
|0|> 0|1.00|0.00|1.00|
|1.0|> 1.0|0.90|0.20|0.80|
|3.0|> 3.0|0.80|0.60|0.40|
|4.0|> 4.0|0.60|0.75|0.25|
|5.0|> 5.0|0.50|0.80|0.20|
|10.0|> 10.0|0.00|1.00|0.00|

### ROC Curve Visualization

Below is the DualAxes chart to map the PSA test's ROC curve against a "Random Chance" diagonal line.

```chartsview
#-----------------#
#- chart type    -#
#-----------------#
type: DualAxes

#-----------------#
#- chart data    -#
#-----------------#
data:
  - - FPR: '0.00'
      TPR: 0.00
    - FPR: '0.20'
      TPR: 0.50
    - FPR: '0.25'
      TPR: 0.60
    - FPR: '0.40'
      TPR: 0.80
    - FPR: '0.80'
      TPR: 0.90
    - FPR: '1.00'
      TPR: 1.00
  - - FPR: '0.00'
      Chance: 0.00
    - FPR: '1.00'
      Chance: 1.00

#-----------------#
#- chart options -#
#-----------------#
options:
  xField: 'FPR'
  yField:
    - 'TPR'
    - 'Chance'
  geometryOptions:
    - geometry: 'line'
      lineStyle:
        lineWidth: 3
        stroke: '#5B8FF9'
    - geometry: 'line'
      lineStyle:
        lineWidth: 2
        stroke: '#aaaaaa'
        lineDash:
  meta:
    TPR:
      min: 0
      max: 1
      alias: 'Sensitivity (PSA Test)'
    Chance:
      min: 0
      max: 1
      alias: 'Random Chance (No Discrimination)'
```

```mermaid
%%{init: {
  "theme": "dark",
  "themeVariables": {
    "xyChart": {
      "plotColorPalette": "#4CAF50"
    }
  }
} }%%
xychart-beta
    title "ROC Curve: PSA Test Sensitivity vs (1 - Specificity)"
    x-axis "1 - Specificity (FPR)" ["0.00", "0.20", "0.25", "0.40", "0.80", "1.00"]
    y-axis "Sensitivity (TPR)" 0.0 --> 1.0
    line [0.00, 0.50, 0.60, 0.80, 0.90, 1.00]
```

### Interpretation of the ROC Curve

1. **The Diagonal Line (Random Chance):** A completely uninformative test is represented by a straight 45-degree diagonal line running from the bottom-left to the top-right. For example, if we arbitrarily used patient height to test for prostate cancer, the resulting ROC curve would follow this diagonal because height is irrelevant to the disease. Any point on this line indicates that the Sensitivity and Specificity values are occurring by chance alone.
2. **The Curve Trajectory (The PSA Line):** The solid curve represents the predictive capability of the PSA test. Because the curve bows upward and to the left of the diagonal line, it demonstrates that the PSA test has the ability to correctly discriminate between men with and without prostate cancer. A theoretically perfect test would start at the origin, shoot straight up the Y-axis to a Sensitivity of 1.0, and then move horizontally across the top of the graph.
3. **Defining the Optimal Cut-off:** Mathematically, the optimal clinical trade-off between Sensitivity and Specificity is the point on the curve that lies closest to the upper left-hand corner. Looking at the data, a cut-off of 4.0 ng/mL provides a reasonable statistical balance (Sensitivity 0.60, Specificity 0.75). However, setting the optimal clinical cut-off also requires evaluating:
	- The prevalence of the disease in the tested population.
	- The natural history of the condition if left untreated.
	- The diagnostic, economic, and physical costs associated with a false-positive result (e.g., an invasive, expensive prostate biopsy).

For instance, if you apply the test to a low-risk population, a cut-off of 4.0 ng/mL yields many false positives. Raising the cut-off to 5.0 ng/mL increases the Specificity (to 0.80), reducing unnecessary biopsies, but inherently decreases the Sensitivity (to 0.50), meaning more actual cancers will be missed.

### The C-Statistic (Area Under the Curve)
To quantify the overall predictive capacity of the continuous test across all possible cut-off values, biostatistician use the C-statistic, which measures the Area Under the Curve (AUC).

$$ \text{C-Statistic} = \text{Area Under the ROC Curve (AUC)} $$

- An AUC of $100\%$ ($1.0$) indicates a perfect diagnostic test.
- An AUC of $50\%$ ($0.5$) indicates a test that performs no better than random chance (the area under the 45-degree diagonal line).
- An AUC greater than $80\%$ ($0.8$) generally indicates a good overall predictive capacity.

When comparing multiple testing modalities for the same disease (e.g., standard troponin vs. high-sensitivity troponin for myocardial infarction), their ROC curves can be superimposed onto the same graph, and the test with the higher C-statistic provides superior overall diagnostic validity.

# Youden's Index (Youden's J Statistic)
Youden's Index, also referred to as Youden's J statistic, is a single statistical measure used to evaluate the overall diagnostic accuracy, utility, and quality of a screening test.
By incorporating both the true positive rate and the true negative rate into one metric, it provides a summary of the test's performance. It is calculated using the following formula:

$$ J = Sensitivity + Specificity - 1 $$

### Relationship to the ROC Curve
In the context of advanced screening, Youden's Index represents a specific point calculated directly on the Receiver Operating Characteristic (ROC) curve. Geometrically, it determines how far the investigation (the predictive capability of the test) is away from the baseline. The baseline in this scenario is the 45-degree diagonal line that represents an uninformative test operating purely by random chance.

Because the index measures the maximum vertical distance from the ROC curve to this random chance diagonal line, it is frequently utilized to identify the optimal diagnostic cut-off point for a continuous test. The cut-off threshold that yields the highest Youden's Index provides the mathematically optimal trade-off between Sensitivity and Specificity.

### Interpretation
Its used for evaluating the quality of a screening tool, the mathematical boundaries of the formula dictate this interpretation:
- **Perfect Test ($J = 1$):** If a test has perfect discrimination, both Sensitivity and Specificity are $1.0$ ($100\%$), resulting in a Youden's Index of $1$.
- **Useless Test ($J = 0$):** If a test performs no better than random guessing, the sum of its Sensitivity and Specificity equals $1.0$, resulting in a Youden's Index of $0$.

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
