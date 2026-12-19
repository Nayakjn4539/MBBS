# Problem 1
Pap smear test was being evaluated as a test to screen for cervical cancer. Among a total of 480 women who were screened, the test was found to be positive among 50 out of the 60 women with the disease as well as among 150 women who did not have the disease. Calculate following parameters: 
A. Sensitivity 
B. Specificity 
C. Percentage of false positives 
D. Percentage of false negatives 
E. Accuracy
<u>ANSWER</u>
## Step 1: Breakdown of the Given Data

First, let us identify the different components required to evaluate the screening test.

- Total screened = 480
- Women with the disease = 60
- Women without the disease = Total screened - Women with disease = 480 - 60 = 420
- True Positives ($TP$): Women with the disease who tested positive = 50
- False Positives ($FP$): Women without the disease who tested positive = 150
- False Negatives ($FN$): Women with the disease who tested negative = Total diseased - True Positives = 60 - 50 = 10
- True Negatives ($TN$): Women without the disease who tested negative = Total without disease - False Positives = 420 - 150 = 270

## Step 2: Construction of the 2x2 Contingency Table

To clearly represent the screening test results, we can organize the extracted data into a standard 2x2 table.

|Test Result|Diseased|Not Diseased|Total|
|---|---|---|---|
|**Positive**|50 ($TP$)|150 ($FP$)|200|
|**Negative**|10 ($FN$)|270 ($TN$)|280|
|**Total**|60|420|480|

## Step 3: Calculations of the Screening Test Parameters

### A. Sensitivity

Sensitivity is defined as the ability of a test to correctly identify all those who have the disease, that is, the "true-positives".

Formula:

$$ \text{Sensitivity} = \frac{TP}{TP + FN} \times 100 $$

Calculation:

$$ \text{Sensitivity} = \frac{50}{60} \times 100 = 83.33\% $$

### B. Specificity

Specificity is defined as the ability of a test to correctly identify those who do not have the disease, that is, the "true-negatives".

Formula:

$$ \text{Specificity} = \frac{TN}{TN + FP} \times 100 $$

Calculation:

$$ \text{Specificity} = \frac{270}{420} \times 100 = 64.29\% $$

### C. Percentage of False Positives

The percentage of false positives represents the proportion of non-diseased individuals who were incorrectly identified as having the disease by the test.

Formula:

$$ \%\text{ False Positives} = \frac{FP}{FP + TN} \times 100 $$

Calculation:

$$ \%\text{ False Positives} = \frac{150}{420} \times 100 = 35.71\% $$

### D. Percentage of False Negatives

The percentage of false negatives represents the proportion of diseased individuals who were incorrectly identified as not having the disease by the test.

Formula:

$$ \%\text{ False Negatives} = \frac{FN}{TP + FN} \times 100 $$

Calculation:

$$ \%\text{ False Negatives} = \frac{10}{60} \times 100 = 16.67\% $$

### E. Accuracy

Accuracy refers to the closeness with which measured values agree with the "true" values. It represents the overall probability of a true result, whether positive or negative.

Formula:

$$ \text{Accuracy} = \frac{TP + TN}{TP + FP + FN + TN} \times 100 $$

Calculation:

$$ \text{Accuracy} = \frac{50 + 270}{480} \times 100 = 66.67\% $$

# Problem 2
In a town with a population of 100,000, it was known that the prevalence of culture positive infectious tuberculosis (TB) is 400 per 100,000. Preliminary screening by chest X-ray identified 328 infectious TB cases correctly. 92,628 persons had negative cultures as well as normal chest X-rays. Calculate
A. Sensitivity 
B. Specificity 
C. Positive Predictive Value 
D. Negative Predictive Value 
E. Accuracy
<u>ANSWER</u>
## Data Extraction and Analysis

To evaluate the screening test (Chest X-ray) against the gold standard (Culture), we must first classify the population into true positives, false positives, false negatives, and true negatives.

Given the problem parameters:

- Total population = 100,000
- Total cases of culture-positive infectious TB (Disease Present) = 400
- Total people without TB (Disease Absent) = 100,000 - 400 = 99,600
- True Positives ($a$): Chest X-ray correctly identified infectious TB cases = 328
- False Negatives ($c$): Diseased individuals missed by the test = 400 - 328 = 72
- True Negatives ($d$): Persons with negative cultures and normal chest X-rays = 92,628
- False Positives ($b$): Healthy individuals incorrectly identified as positive by the test = 99,600 - 92,628 = 6,972

## 2x2 Contingency Table

|Screening Test (Chest X-ray)|Culture Positive TB (Disease Present)|Culture Negative (Disease Absent)|Total|
|---|---|---|---|
|**Positive**|328 ($a$)|6,972 ($b$)|7,300 ($a+b$)|
|**Negative**|72 ($c$)|92,628 ($d$)|92,700 ($c+d$)|
|**Total**|400 ($a+c$)|99,600 ($b+d$)|100,000|

## A. Sensitivity

Sensitivity is the ability of a screening test to identify correctly all those who have the disease, which represents the true-positives.

$$ \text{Sensitivity} = \frac{a}{a + c} \times 100 $$

$$ \text{Sensitivity} = \frac{328}{400} \times 100 = 82\% $$

## B. Specificity

Specificity is defined as the ability of a test to identify correctly those who do not have the disease, which represents the true-negatives.

$$ \text{Specificity} = \frac{d}{b + d} \times 100 $$

$$ \text{Specificity} = \frac{92628}{99600} \times 100 = 93\% $$

## C. Positive Predictive Value (PPV)

The positive predictive value reflects the diagnostic power of the test and indicates the probability that a patient with a positive test result has, in fact, the disease in question.

$$ \text{PPV} = \frac{a}{a + b} \times 100 $$

$$ \text{PPV} = \frac{328}{7300} \times 100 = 4.49\% $$

## D. Negative Predictive Value (NPV)

The negative predictive value describes the probability of not having the actual disease given a negative test result.

$$ \text{NPV} = \frac{d}{c + d} \times 100 $$

$$ \text{NPV} = \frac{92628}{92700} \times 100 = 99.92\% $$

## E. Accuracy

Accuracy refers to the closeness with which measured values agree with true values. It evaluates the overall proportion of true results (both true positives and true negatives) across the entire tested population.

$$ \text{Accuracy} = \frac{a + d}{a + b + c + d} \times 100 $$

$$ \text{Accuracy} = \frac{328 + 92628}{100000} \times 100 $$

$$ \text{Accuracy} = \frac{92956}{100000} \times 100 = 92.96\% $$

# Problem 3
A pregnancy test was carried out among 1000 women. 200 of the women were actually pregnant, but the test detected only 160 of them as pregnant. 80 women who were test positive were not pregnant. Calculate 
A. Sensitivity 
B. Specificity 
C. Positive Predictive Value 
D. Negative Predictive Value 
E. Prevalence of pregnancy
<u>ANSWER</u>
## Biostatistics: Evaluation of a Screening Test

To accurately calculate the epidemiological indicators for the pregnancy test, we must first break down the provided data and arrange it into a standard 2x2 contingency table.

### Step 1: Data Extraction and Deduction

Based on the query provided, we can identify the following parameters:

- **Total population ($N$):** 1000 women
- **Actually pregnant ($D+$):** 200 women
- **True Positives ($TP$):** The test correctly detected 160 women as pregnant out of the 200 who were actually pregnant.
- **False Positives ($FP$):** 80 women tested positive but were not actually pregnant.

From this information, we can deduce the missing values required for the 2x2 table:

- **False Negatives ($FN$):** Women who were actually pregnant but tested negative.
    - Calculated as: Actually pregnant - True Positives = 200 - 160 = 40
- **Total Not Pregnant ($D-$):**
    - Calculated as: Total women - Actually pregnant = 1000 - 200 = 800
- **True Negatives ($TN$):** Women who were not pregnant and correctly tested negative.
    - Calculated as: Total Not Pregnant - False Positives = 800 - 80 = 720

### Step 2: 2x2 Contingency Table

We represent the categorized data in the table below.

|Test Result|Pregnant ($D+$)|Not Pregnant ($D-$)|Total|
|---|---|---|---|
|**Positive ($T+$)**|True Positive ($TP$) = 160|False Positive ($FP$) = 80|240|
|**Negative ($T-$)**|False Negative ($FN$) = 40|True Negative ($TN$) = 720|760|
|**Total**|200|800|1000|

---

### Step 3: Calculations and Explanations

**A. Sensitivity** Sensitivity is defined as the ability of a test to correctly identify all those who have the condition (the true positive rate). It tells us the proportion of actually pregnant women who returned a positive test.

$$ \text{Sensitivity} = \frac{TP}{TP + FN} \times 100 $$

$$ \text{Sensitivity} = \frac{160}{200} \times 100 = 80\% $$ **Answer:** The sensitivity of the pregnancy test is 80%.

**B. Specificity** Specificity is defined as the ability of a test to correctly identify those who do not have the condition (the true negative rate). It tells us the proportion of non-pregnant women who correctly returned a negative test.

$$ \text{Specificity} = \frac{TN}{TN + FP} \times 100 $$

$$ \text{Specificity} = \frac{720}{800} \times 100 = 90\% $$ **Answer:** The specificity of the pregnancy test is 90%.

**C. Positive Predictive Value (PPV)** The positive predictive value reflects the diagnostic power of the test. It is the probability that a person with a positive test result is actually pregnant.

$$ \text{PPV} = \frac{TP}{TP + FP} \times 100 $$

$$ \text{PPV} = \frac{160}{160 + 80} \times 100 = \frac{160}{240} \times 100 = 66.67\% $$ **Answer:** The positive predictive value is 66.67%.

**D. Negative Predictive Value (NPV)** The negative predictive value is the probability that a person with a negative test result is truly not pregnant.

$$ \text{NPV} = \frac{TN}{TN + FN} \times 100 $$

$$ \text{NPV} = \frac{720}{720 + 40} \times 100 = \frac{720}{760} \times 100 = 94.74\% $$ **Answer:** The negative predictive value is 94.74%.

**E. Prevalence of pregnancy** Prevalence refers to the proportion of individuals in the studied population who have the condition at a given point in time.

$$ \text{Prevalence} = \frac{\text{Total Pregnant (D+)}}{\text{Total Population (N)}} \times 100 $$

$$ \text{Prevalence} = \frac{200}{1000} \times 100 = 20\% $$ **Answer:** The prevalence of pregnancy in this group is 20%.

# Problem 4
In a gonorrhoea screening program among 1000 people using VDRL, 80 of the 180 diseased tested positive while 30 were falsely labelled as positive by the test. Calculate
A. Sensitivity 
B. Specificity 
C. Positive Predictive Value 
D. Negative Predictive Value 
E. Accuracy
<u>ANSWER</u>
To determine the requested statistical values, we first need to extract the given data and construct a 2x2 contingency table.

## Given Data

From the screening program data provided:

- Total population ($N$) = 1000
- Total diseased individuals = 180
- True Positives ($TP$) = 80 (diseased individuals who correctly tested positive)
- False Positives ($FP$) = 30 (healthy individuals falsely labelled as positive by the test)

Using these numbers, we can calculate the remaining values required for the 2x2 table:

- False Negatives ($FN$) = Total diseased - True Positives ($TP$) = 180 - 80 = 100
- Total healthy individuals = Total population - Total diseased = 1000 - 180 = 820
- True Negatives ($TN$) = Total healthy - False Positives ($FP$) = 820 - 30 = 790

## 2x2 Contingency Table

|Test Result|Diseased|Healthy|Total|
|---|---|---|---|
|Positive|80 ($TP$)|30 ($FP$)|110|
|Negative|100 ($FN$)|790 ($TN$)|890|
|Total|180|820|1000|

## Calculations

### A. Sensitivity

Sensitivity is the ability of a screening test to identify correctly all those who have the disease. It represents the proportion of true positives among all diseased individuals.

$$ \text{Sensitivity} = \frac{TP}{TP + FN} \times 100 $$

$$ \text{Sensitivity} = \frac{80}{180} \times 100 = 44.44\% $$

### B. Specificity

Specificity is the ability of a test to correctly identify those who do not have the disease. It is the proportion of true negatives among all healthy individuals.

$$ \text{Specificity} = \frac{TN}{TN + FP} \times 100 $$

$$ \text{Specificity} = \frac{790}{820} \times 100 = 96.34\% $$

### C. Positive Predictive Value

The Positive Predictive Value (PPV) is the probability of actually having the disease given a positive test result. It depends heavily on the prevalence of the disease in the tested population.

$$ \text{PPV} = \frac{TP}{TP + FP} \times 100 $$

$$ \text{PPV} = \frac{80}{110} \times 100 = 72.73\% $$

### D. Negative Predictive Value

The Negative Predictive Value (NPV) is the probability of not having the disease given a negative test result.

$$ \text{NPV} = \frac{TN}{FN + TN} \times 100 $$

$$ \text{NPV} = \frac{790}{890} \times 100 = 88.76\% $$

## E. Accuracy

Accuracy (or Validity) refers to the degree of closeness of a measured or calculated quantity to its actual or true value. It reflects the overall proportion of correct test results (both true positives and true negatives) across the entire population.

$$ \text{Accuracy} = \frac{TP + TN}{TP + FP + FN + TN} \times 100 $$

$$ \text{Accuracy} = \frac{80 + 790}{1000} \times 100 = 87\% $$

# Problem 5
A screening test for disease X was carried out among 600 people. The prevalence of the disease was known to be 16%. While the test was positive in 20% of the people, there were 12 false negatives. Calculate 
A. Sensitivity 
B. Specificity 
C. Positive Predictive Value 
D. Negative Predictive Value 
E. Comment on the usefulness of the test as a screening tool for disease X 
F. Assuming this disease is unimodal in distribution, what will happen if the cut- off values are increased or decreased for this screening test?
<u>ANSWER</u>
To evaluate the screening test for disease X, we must first construct a 2x2 contingency table by extracting the values from the given data.

**Given Data:**
- Total population screened ($N$) = 600
- Prevalence of disease X = 16%
- Total positive tests = 20%
- False Negatives (FN) = 12

**Step-by-step Calculation for the 2x2 Table:**
1. **Total Actual Cases (Disease Present):** Calculated from the prevalence. 16% of 600 people = 96 people.
2. **Total Healthy People (Disease Absent):** Total population minus actual cases = 600 - 96 = 504 people.
3. **Total Test Positives:** 20% of 600 people = 120 people.
4. **Total Test Negatives:** Total population minus total test positives = 600 - 120 = 480 people.
5. **True Positives (TP):** Total actual cases minus False Negatives (FN). 96 - 12 = 84 people.
6. **False Positives (FP):** Total test positives minus True Positives (TP). 120 - 84 = 36 people.
7. **True Negatives (TN):** Total healthy people minus False Positives (FP). 504 - 36 = 468 people.

**2x2 Contingency Table**

|Screening Test Results|Disease Present (Cases)|Disease Absent (Healthy)|Total|
|:--|:--|:--|:--|
|**Positive**|84 (TP)|36 (FP)|120|
|**Negative**|12 (FN)|468 (TN)|480|
|**Total**|96|504|600|

Here are the specific calculations for the parameters requested:

## A. Sensitivity

Sensitivity is the ability of a screening test to identify correctly all those who have the disease (True Positives).

$$ \text{Sensitivity} = \frac{TP}{TP + FN} \times 100 $$ $$ \text{Sensitivity} = \frac{84}{84 + 12} \times 100 = 87.5\% $$

## B. Specificity

Specificity is the ability of a screening test to identify correctly those who do not have the disease (True Negatives).

$$ \text{Specificity} = \frac{TN}{TN + FP} \times 100 $$ $$ \text{Specificity} = \frac{468}{468 + 36} \times 100 \approx 92.86\% $$

## C. Positive Predictive Value (PPV)

PPV reflects the diagnostic power of the test, denoting the probability that a patient with a positive test result actually has the disease.

$$ \text{PPV} = \frac{TP}{TP + FP} \times 100 $$ $$ \text{PPV} = \frac{84}{84 + 36} \times 100 = 70.0\% $$

## D. Negative Predictive Value (NPV)

NPV is the probability that a person with a negative test result is truly free of the disease.

$$ \text{NPV} = \frac{TN}{TN + FN} \times 100 $$ $$ \text{NPV} = \frac{468}{468 + 12} \times 100 = 97.5\% $$

## E. Comment on the usefulness of the test as a screening tool

A good screening test must appropriately balance sensitivity and specificity while being relatively inexpensive and easy to apply. This test shows a high Sensitivity of 87.5%, meaning it effectively picks up a large majority of true cases, leaving only a 12.5% false-negative rate. The Specificity is also excellent at approximately 92.86%, which keeps the false-positive numbers strictly controlled (only 36 false alarms out of 504 healthy individuals).

Because the disease prevalence is 16%, the Positive Predictive Value stands at 70%. This signifies that 7 out of 10 people who test positive will genuinely have the disease, which is a reasonably strong yield for a screening tool without severely overburdening the healthcare system with diagnostic follow-ups. Furthermore, the excellent NPV of 97.5% ensures that patients receiving a negative result can be highly reassured that they are disease-free. Overall, this test is highly useful and valid as a primary screening tool for disease X.

## F. Effect of altering cut-off values in a unimodal distribution

In a unimodal distribution (like blood pressure or blood sugar levels), there is no sharp dividing line between normal and diseased populations, resulting in an overlapping "borderline" group. The cut-off point is therefore arbitrary and determines the test's validity parameters:

- **Decreasing the cut-off value:** If the cut-off point is lowered to detect more cases early, the **Sensitivity of the test will increase** (catching more true positives), but this comes at the expense of **decreased Specificity** (yielding far more false positives).
- **Increasing the cut-off value:** If the cut-off point is raised, the **Specificity of the test will increase** (reducing false positives), but the **Sensitivity will decrease** (yielding more false negatives and missing early cases of the disease).

Sensitivity and specificity are inversely related, meaning one can only be increased at the expense of the other.

# Problem 6
The RBS of 20 people as per a new screening tool is given and their actual diabetic status as per gold standard is also provided. 

| S.no | RBS | Diabetes as per gold standard | S.no | RBS | Diabetes as per gold standard |     |
| ---- | --- | ----------------------------- | ---- | --- | ----------------------------- | --- |
| 1    | 110 | +                             | 11   | 115 | +                             |     |
| 2    | 100 | -                             | 12   | 110 | -                             |     |
| 3    | 105 | -                             | 13   | 120 | +                             |     |
| 4    | 120 | +                             | 14   | 110 | +                             |     |
| 5    | 115 | -                             | 15   | 115 | -                             |     |
| 6    | 125 | -                             | 16   | 125 | -                             |     |
| 7    | 130 | +                             | 17   | 95  | -                             |     |
| 8    | 135 | +                             | 18   | 105 | +                             |     |
| 9    | 140 | +                             | 19   | 100 | -                             |     |
| 10   | 120 | +                             | 20   | 105 | -                             |     |
A. If the cut-off for diabetes is set at ≥120, calculate Sensitivity and Specificity. 
B. Suppose the diabetic cut-off is lowered to ≥ 110. Find the proportion of FP rate and FN rate and compare against FP rate and FN rate of the previous scenario.
<u>ANSWER</u>
To analyze the performance of the new screening tool, we first need to divide the 20 individuals based on their true diabetic status (the gold standard).

From the provided dataset:
- **Total Actual Positives (D+) = 10** (S.no: 1, 4, 7, 8, 9, 10, 11, 13, 14, 18)
- **Total Actual Negatives (D-) = 10** (S.no: 2, 3, 5, 6, 12, 15, 16, 17, 19, 20)

Below is the step-by-step breakdown and statistical calculation for both scenarios.
## Part A: Cut-off for diabetes is $\ge 120$
When the Random Blood Sugar (RBS) threshold is set to $\ge 120$, we classify the test results as follows:

- **True Positives (TP):** D+ individuals with RBS $\ge 120$. These are S.no: 4, 7, 8, 9, 10, 13 (Total = 6).
- **False Negatives (FN):** D+ individuals with RBS $< 120$. These are S.no: 1, 11, 14, 18 (Total = 4).
- **False Positives (FP):** D- individuals with RBS $\ge 120$. These are S.no: 6, 16 (Total = 2).
- **True Negatives (TN):** D- individuals with RBS $< 120$. These are S.no: 2, 3, 5, 12, 15, 17, 19, 20 (Total = 8).

**2x2 Contingency Table for Cut-off $\ge 120$**

|Screening Test|Disease Present (D+)|Disease Absent (D-)|Total|
|---|---|---|---|
|**Test Positive (T+)**|6 (TP)|2 (FP)|8|
|**Test Negative (T-)**|4 (FN)|8 (TN)|12|
|**Total**|10|10|20|

### 1. Calculation of Sensitivity
Sensitivity represents the ability of the test to correctly identify those who truly have the disease.

$$ \text{Sensitivity} = \frac{\text{TP}}{\text{TP} + \text{FN}} \times 100 $$

$$ \text{Sensitivity} = \frac{6}{10} \times 100 = 60\% $$ **Interpretation:** At a cut-off of 120, the screening tool correctly identifies 60% of the individuals who truly have diabetes.

### 2. Calculation of Specificity

Specificity represents the ability of the test to correctly identify those who are truly healthy and free of the disease.

$$ \text{Specificity} = \frac{\text{TN}}{\text{TN} + \text{FP}} \times 100 $$

$$ \text{Specificity} = \frac{8}{10} \times 100 = 80\% $$ **Interpretation:** At a cut-off of 120, the screening tool correctly identifies 80% of the healthy individuals who do not have diabetes.

---

## Part B: Lowering the Cut-off to $\ge 110$

By lowering the threshold to $\ge 110$, more individuals will test positive. Let's re-evaluate the data:

- **True Positives (TP):** D+ individuals with RBS $\ge 110$. These are S.no: 1, 4, 7, 8, 9, 10, 11, 13, 14 (Total = 9).
- **False Negatives (FN):** D+ individuals with RBS $< 110$. This is S.no: 18 (Total = 1).
- **False Positives (FP):** D- individuals with RBS $\ge 110$. These are S.no: 5, 6, 12, 15, 16 (Total = 5).
- **True Negatives (TN):** D- individuals with RBS $< 110$. These are S.no: 2, 3, 17, 19, 20 (Total = 5).

**2x2 Contingency Table for Cut-off $\ge 110$**

|Screening Test|Disease Present (D+)|Disease Absent (D-)|Total|
|---|---|---|---|
|**Test Positive (T+)**|9 (TP)|5 (FP)|14|
|**Test Negative (T-)**|1 (FN)|5 (TN)|6|
|**Total**|10|10|20|

### 1. Calculation of FP Rate and FN Rate at $\ge 110$

The **False Positive (FP) rate** (also known as the $\alpha$ error rate or $1 - \text{Specificity}$) measures the proportion of healthy individuals who were incorrectly identified as positive.

$$ \text{FP Rate} = \frac{\text{FP}}{\text{FP} + \text{TN}} \times 100 $$

$$ \text{FP Rate} = \frac{5}{10} \times 100 = 50\% $$

The **False Negative (FN) rate** (also known as the $\beta$ error rate or $1 - \text{Sensitivity}$) measures the proportion of diseased individuals who were incorrectly missed by the test.

$$ \text{FN Rate} = \frac{\text{FN}}{\text{TP} + \text{FN}} \times 100 $$

$$ \text{FN Rate} = \frac{1}{10} \times 100 = 10\% $$

### 2. Comparison with the Previous Scenario ($\ge 120$)

Let us quickly derive the FP rate and FN rate from the $\ge 120$ cut-off scenario computed in Part A to establish our comparison point:

- Old FP Rate = $2 / 10 \times 100 = 20\%$
- Old FN Rate = $4 / 10 \times 100 = 40\%$

**Comparison Table:**

| Metric                       | Cut-off $\ge 120$ (Scenario A) | Cut-off $\ge 110$ (Scenario B) | Change Observed  |
| ---------------------------- | ------------------------------ | ------------------------------ | ---------------- |
| **False Positive (FP) Rate** | 20%                            | 50%                            | Increased by 30% |
| **False Negative (FN) Rate** | 40%                            | 10%                            | Decreased by 30% |
**Interpretation of the Comparison:** As a fundamental principle in biostatistics, sensitivity and specificity are inversely related; altering the cut-off value inherently compromises one property to enhance the other. When we lowered the diagnostic cut-off from 120 to 110, the test became highly sensitive (detecting 9 out of 10 actual diabetics). Consequently, the **False Negative rate significantly decreased from 40% to 10%**, which minimizes the number of missed cases. However, this gain in sensitivity came at a direct cost to specificity. Because a lower threshold tags more people as "positive," a larger number of healthy individuals were incorrectly classified as diabetic, causing the **False Positive rate to surge from 20% to 50%**.

# Problem 7
A new screening test for diabetes has sensitivity of 90% and specificity of 80%. In total, 1000 persons were screened in a community by this test.
A. If the prevalence of diabetes in the community is 10%, how many will be suffering from the disease among those who are positive on screening (PPV)? 
B. If this test is applied to a population where prevalence is 30%, how will it affect the PPV?
<u>ANSWER</u>
## Part A: Prevalence of 10%

To find how many people will actually be suffering from the disease among those who tested positive, we need to calculate the Positive Predictive Value (PPV).

**Given Data:**

- Total population ($N$) = 1000
- Sensitivity = 90%
- Specificity = 80%
- Prevalence = 10%

**Step 1: Calculate the total number of diseased and non-diseased individuals.** The prevalence of diabetes in this community is 10%. Total Diseased = 10% of 1000 = 100 Total Non-Diseased = 1000 - 100 = 900

**Step 2: Calculate True Positives (TP) and False Negatives (FN).** Sensitivity is the ability of the test to correctly identify those who truly have the disease. Since the Sensitivity is 90%, 90% of the 100 diseased individuals will test positive.

$$ TP = \frac{90}{100} \times 100 = 90 $$

$$ FN = 100 - 90 = 10 $$

**Step 3: Calculate True Negatives (TN) and False Positives (FP).** Specificity is the ability of the test to correctly identify those who truly do not have the disease. Since the Specificity is 80%, 80% of the 900 non-diseased individuals will test negative.

$$ TN = \frac{80}{100} \times 900 = 720 $$

$$ FP = 900 - 720 = 180 $$

**2x2 Contingency Table (Prevalence = 10%)**

|Screening Test Result|Disease Present (Diabetes)|Disease Absent (Healthy)|Total|
|---|---|---|---|
|**Positive**|90 (TP)|180 (FP)|270|
|**Negative**|10 (FN)|720 (TN)|730|
|**Total**|100|900|1000|

**Step 4: Calculate the Positive Predictive Value (PPV).** PPV represents the probability that a person with a positive test result actually has the disease.

$$ PPV = \frac{TP}{TP + FP} \times 100 $$

$$ PPV = \frac{90}{90 + 180} \times 100 $$

$$ PPV = \frac{90}{270} \times 100 = 33.33\% $$

**Conclusion for Part A:** Among those who tested positive on the screening test, 33.33% will actually be suffering from diabetes.

## Part B: Prevalence of 30%

If the same test is applied to a different population where the prevalence of the disease is higher, we repeat the steps using the new prevalence data.

**Given Data:**

- Total population ($N$) = 1000
- Sensitivity = 90%
- Specificity = 80%
- Prevalence = 30%

**Step 1: Calculate the new total number of diseased and non-diseased individuals.** Total Diseased = 30% of 1000 = 300 Total Non-Diseased = 1000 - 300 = 700

**Step 2: Calculate the new True Positives (TP) and False Negatives (FN).**

$$ TP = \frac{90}{100} \times 300 = 270 $$

$$ FN = 300 - 270 = 30 $$

**Step 3: Calculate the new True Negatives (TN) and False Positives (FP).**

$$ TN = \frac{80}{100} \times 700 = 560 $$

$$ FP = 700 - 560 = 140 $$

**2x2 Contingency Table (Prevalence = 30%)**

|Screening Test Result|Disease Present (Diabetes)|Disease Absent (Healthy)|Total|
|---|---|---|---|
|**Positive**|270 (TP)|140 (FP)|410|
|**Negative**|30 (FN)|560 (TN)|590|
|**Total**|300|700|1000|

**Step 4: Calculate the new Positive Predictive Value (PPV).**

$$ PPV = \frac{TP}{TP + FP} \times 100 $$

$$ PPV = \frac{270}{270 + 140} \times 100 $$

$$ PPV = \frac{270}{410} \times 100 = 65.85\% $$

**Conclusion for Part B:** When the prevalence of the disease in the community increases from 10% to 30%, the Positive Predictive Value (PPV) of the test also increases significantly from 33.33% to 65.85%.

This demonstrates a fundamental epidemiological principle: **The predictive value of a positive test is directly proportional to the prevalence of the disease in the population**. As the prevalence rises, the proportion of true positives among all positive results increases, meaning a positive test result becomes much more reliable and produces fewer false-positive errors.

# Problem 8
A screening test done for diabetes in a population of 10000 using random blood glucose examination. Blood glucose levels above 120 gms/dl were considered positive. The results are represented by the following table. 
 
| Table | Diabetic | Non Diabetic | Total |
| ----- | -------- | ------------ | ----- |
| RBS + | 70       | 100          | 170   |
| RBS - | 80       | 9750         | 9830  |
| Total | 150      | 9850         | 10000 |
 
  Calculate 
  A. Sensitivity 
  B. Specificity 
  C. Positive Predictive Value 
  D. Negative Predictive Value 
  E. The prevalence of diabetes among the population is high. How does this information impact the use of a screening test for DM
<u>ANSWER</u>
Based on the provided contingency table, we can extract the following values to calculate the parameters for the screening test:

- **True Positives (TP)** = 70 (Diabetic individuals correctly identified by a positive RBS test)
- **False Positives (FP)** = 100 (Non-diabetic individuals incorrectly identified by a positive RBS test)
- **False Negatives (FN)** = 80 (Diabetic individuals incorrectly identified by a negative RBS test)
- **True Negatives (TN)** = 9750 (Non-diabetic individuals correctly identified by a negative RBS test)

## A. Sensitivity

Sensitivity is the ability of a test to correctly identify all those who truly have the disease.

**Formula:** $$ \text{Sensitivity} = \frac{TP}{TP + FN} \times 100 $$

**Calculation:** $$ \text{Sensitivity} = \frac{70}{70 + 80} \times 100 $$

$$ \text{Sensitivity} = \frac{70}{150} \times 100 = 46.67\% $$

**Explanation:** The screening test correctly identified 46.67% of the actual diabetic patients in the population.

## B. Specificity

Specificity is the ability of a test to correctly identify those who do not have the disease.

**Formula:** $$ \text{Specificity} = \frac{TN}{TN + FP} \times 100 $$

**Calculation:** $$ \text{Specificity} = \frac{9750}{9750 + 100} \times 100 $$

$$ \text{Specificity} = \frac{9750}{9850} \times 100 = 98.98\% $$

**Explanation:** The screening test correctly identified 98.98% of the healthy, non-diabetic individuals.

## C. Positive Predictive Value (PPV)

The positive predictive value indicates the probability that a patient with a positive test result actually has the disease.

**Formula:** $$ \text{PPV} = \frac{TP}{TP + FP} \times 100 $$

**Calculation:** $$ \text{PPV} = \frac{70}{70 + 100} \times 100 $$

$$ \text{PPV} = \frac{70}{170} \times 100 = 41.18\% $$

**Explanation:** Among all the individuals who tested positive for random blood glucose, only 41.18% were truly diabetic.

## D. Negative Predictive Value (NPV)

The negative predictive value indicates the probability that a person with a negative test result is truly free of the disease.

**Formula:** $$ \text{NPV} = \frac{TN}{TN + FN} \times 100 $$

**Calculation:** $$ \text{NPV} = \frac{9750}{9750 + 80} \times 100 $$

$$ \text{NPV} = \frac{9750}{9830} \times 100 = 99.19\% $$

**Explanation:** Among all the individuals who tested negative, 99.19% were genuinely free of diabetes.

## E. Impact of High Prevalence on the Use of a Screening Test for DM

The prevalence of a disease has a direct and significant impact on how a screening test performs and is utilized in a community:

1. **Direct Impact on Predictive Value:** Positive Predictive Value (PPV) is directly proportional to the prevalence of the disease. As the prevalence of diabetes increases in the population, the PPV of the screening test also increases, meaning a positive test result is much more likely to represent a true diabetic case.
2. **Adjustment of the Cut-off Level:** When the prevalence of a disease is notably high in a community, public health administrators often set the screening cut-off point at a lower level to intentionally increase the test's sensitivity and ensure fewer cases are missed.
3. **The Need for High Specificity:** While sensitivity is important, diabetes is a highly prevalent disease where immediate treatment does not markedly alter the immediate short-term outcome (unlike highly lethal diseases like cancer). Because of this, it is absolutely critical that the screening test maintains a high specificity. If specificity is low in a high-prevalence, high-population setting, it will yield an enormous absolute number of false-positive errors. This would severely overburden the healthcare system with unnecessary follow-up diagnostic demands and costs for healthy individuals.