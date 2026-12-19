# Problem 1
1. **The diastolic blood pressures of 10 individuals were 84, 76, 80, 82, 78, 72, 96, 94, 92, and 98. Calculate (15 Marks)**
      - **A. Measures of central tendency (mean, median and mode)**
      - **B. Measures of dispersion (Range, Mean deviation, standard deviation Quartile deviation and CV)**

<u>Answer:</u>

To systematically calculate the required measures, the first step is to arrange the given raw data into an ascending order and set up a calculation table.
**Given Data ($n = 10$):** 84, 76, 80, 82, 78, 72, 96, 94, 92, 98
**Arranged Data in Ascending Order:** 72, 76, 78, 80, 82, 84, 92, 94, 96, 98

### Data Calculation Table
The following table illustrates the intermediate values needed for calculating the measures of central tendency and dispersion.

| S.No. ($i$) | Diastolic BP ($x_i$) | Deviation from Mean ($x_i - \bar{x}$) | Absolute Deviation ($\vert x_i - \bar{x} \vert$) | Squared Deviation ($(x_i - \bar{x})^2$) |
| :---------: | :------------------: | :-----------------------------------: | :----------------------------------------------: | :-------------------------------------: |
|      1      |          72          |                 -13.2                 |                       13.2                       |                 174.24                  |
|      2      |          76          |                 -9.2                  |                       9.2                        |                  84.64                  |
|      3      |          78          |                 -7.2                  |                       7.2                        |                  51.84                  |
|      4      |          80          |                 -5.2                  |                       5.2                        |                  27.04                  |
|      5      |          82          |                 -3.2                  |                       3.2                        |                  10.24                  |
|      6      |          84          |                 -1.2                  |                       1.2                        |                  1.44                   |
|      7      |          92          |                  6.8                  |                       6.8                        |                  46.24                  |
|      8      |          94          |                  8.8                  |                       8.8                        |                  77.44                  |
|      9      |          96          |                 10.8                  |                       10.8                       |                 116.64                  |
|     10      |          98          |                 12.8                  |                       12.8                       |                 163.84                  |
|  **Total**  |   $\sum x_i = 852$   |                   0                   |     $\sum \vert x_i - \bar{x} \vert = 78.4$      |    $\sum (x_i - \bar{x})^2 = 753.6$     |


---

## A. Measures of Central Tendency

Measures of central tendency indicate the central or typical value of a dataset.

### 1. Arithmetic Mean ($\bar{x}$)

The mean is the average of all observations. $$ \bar{x} = \frac{\sum x}{n} $$ $$ \bar{x} = \frac{852}{10} = 85.2 \text{ mmHg} $$

### 2. Median

The median is the middlemost value of a series when arranged in an ascending or descending order. Because $n = 10$ (an even number), the median is the average of the two middle values, which are the $\frac{n}{2}$th and $(\frac{n}{2} + 1)$th terms.

- 5th term = $82$
- 6th term = $84$

$$ \text{Median} = \frac{\text{5th term} + \text{6th term}}{2} $$ $$ \text{Median} = \frac{82 + 84}{2} = 83 \text{ mmHg} $$

### 3. Mode

The mode is defined as the most frequently occurring value in a given dataset.

- In this dataset, each value occurs exactly once.
- Therefore, this dataset has **no mode** (it is a non-modal distribution).

---

## B. Measures of Dispersion

Measures of dispersion reflect how the individual observations are scattered or spread out around the central value.

### 1. Range

The range is the simplest measure of dispersion and is calculated as the difference between the highest and lowest values in the dataset. $$ \text{Range} = \text{Maximum} - \text{Minimum} $$ $$ \text{Range} = 98 - 72 = 26 \text{ mmHg} $$

### 2. Mean Deviation (MD)

Mean deviation is the average of the absolute deviations of the observations from their arithmetic mean. $$ \text{MD} = \frac{\sum |x - \bar{x}|}{n} $$ $$ \text{MD} = \frac{78.4}{10} = 7.84 \text{ mmHg} $$

### 3. Standard Deviation (SD)

The standard deviation measures the root-mean-square deviation of the values from their mean. Because this is a relatively small dataset (less than 30 observations), we use the sample standard deviation formula with Bessel's correction $(n-1)$ to ensure an unbiased estimate. $$ SD (s) = \sqrt{\frac{\sum (x - \bar{x})^2}{n - 1}} $$ $$ s = \sqrt{\frac{753.6}{10 - 1}} $$ $$ s = \sqrt{\frac{753.6}{9}} = \sqrt{83.733} \approx 9.15 \text{ mmHg} $$

### 4. Quartile Deviation (Semi-Interquartile Range)

The quartile deviation measures the dispersion of the middle 50% of the data. It is half the difference between the third quartile ($Q_3$) and the first quartile ($Q_1$). $$ \text{QD} = \frac{Q_3 - Q_1}{2} $$

**Step 4a: Calculate $Q_1$ (First Quartile)** Position of $Q_1 = \frac{n+1}{4}\text{th value} = \frac{10+1}{4} = 2.75\text{th value}$ To find the exact value, we interpolate between the 2nd and 3rd terms (76 and 78 respectively): $$ Q_1 = 2\text{nd term} + 0.75 \times (3\text{rd term} - 2\text{nd term}) $$ $$ Q_1 = 76 + 0.75 \times (78 - 76) = 76 + 1.5 = 77.5 \text{ mmHg} $$

**Step 4b: Calculate $Q_3$ (Third Quartile)** Position of $Q_3 = \frac{3(n+1)}{4}\text{th value} = 3 \times 2.75 = 8.25\text{th value}$ Interpolating between the 8th and 9th terms (94 and 96 respectively): $$ Q_3 = 8\text{th term} + 0.25 \times (9\text{th term} - 8\text{th term}) $$ $$ Q_3 = 94 + 0.25 \times (96 - 94) = 94 + 0.5 = 94.5 \text{ mmHg} $$

**Step 4c: Calculate QD** $$ \text{QD} = \frac{94.5 - 77.5}{2} = \frac{17}{2} = 8.5 \text{ mmHg} $$

### 5. Coefficient of Variation (CV)

The coefficient of variation is a relative measure of dispersion, allowing comparison between datasets independent of their units. It expresses the standard deviation as a percentage of the mean. $$ \text{CV} = \frac{SD}{\text{Mean}} \times 100 $$ $$ \text{CV} = \frac{9.15}{85.2} \times 100 \approx 10.74\% $$

--- 

# Problem 2
2. The incubation periods (in years) of a random sample of 7 HIV infected individuals are as follows: 12, 10.5, 9.5, 6.3, 13.5, 12.5, 7.2. Calculate the Mean, Median, Mode, Mean Deviation and Standard Deviation.
<u>Answer:</u>
To begin, let us define our dataset ($x$) and the number of observations ($n$). The dataset of incubation periods (in years) is: **12, 10.5, 9.5, 6.3, 13.5, 12.5, 7.2** The total number of observations ($n$) = **7**
### 1. Calculation of the Mean
The arithmetic mean (or simply the mean) is the average of all values in the dataset. It is calculated by summing all the individual observations and then dividing that sum by the total number of observations.

$$ \bar{x} = \frac{\sum x_i}{n} $$

**Step-by-step calculation:**

$$ \bar{x} = \frac{12 + 10.5 + 9.5 + 6.3 + 13.5 + 12.5 + 7.2}{7} $$

$$ \bar{x} = \frac{71.5}{7} $$

$$ \bar{x} \approx 10.214 \text{ years} $$

### 2. Calculation of the Median
The median is the middlemost value of a series when the data is arranged in an ascending or descending order of magnitude. It is an excellent measure of central tendency because it is not heavily influenced by extreme values.

**Step-by-step calculation:** First, we arrange the data in ascending order: 6.3, 7.2, 9.5, 10.5, 12.0, 12.5, 13.5

Because the total number of observations ($n = 7$) is an odd number, the median corresponds to the position of the $\left( \frac{n+1}{2} \right)^{th}$ term.

$$ \text{Median} = \left( \frac{7 + 1}{2} \right)^{th} \text{ term} $$

$$ \text{Median} = \frac{8}{2}^{th} \text{ term} = 4^{th} \text{ term} $$

Looking at our ordered dataset, the 4th term is **10.5 years**.
### 3. Calculation of the Mode

The mode is defined as the most frequently occurring value in a series of observations.

Looking at our dataset (6.3, 7.2, 9.5, 10.5, 12.0, 12.5, 13.5), every single value appears exactly once. Because no number repeats more frequently than any other, this dataset has **no mode**.
### 4. Calculation of the Mean Deviation

The Mean Deviation (MD) is the average of the absolute deviations of the observations from their arithmetic mean. We ignore the positive or negative signs of the deviations.

$$ \text{MD} = \frac{\sum \vert x_i - \bar{x} \vert}{n} $$

**Step-by-step calculation:** Using our calculated mean ($\bar{x} \approx 10.214$), we find the absolute difference between each observation and the mean.

|$i$|Observation ($x_i$)|Absolute Deviation ($\vert x_i - \bar{x} \vert$)|
|:-:|:-:|:-:|
|1|6.3|$\vert 6.3 - 10.214 \vert = 3.914$|
|2|7.2|$\vert 7.2 - 10.214 \vert = 3.014$|
|3|9.5|$\vert 9.5 - 10.214 \vert = 0.714$|
|4|10.5|$\vert 10.5 - 10.214 \vert = 0.286$|
|5|12.0|$\vert 12.0 - 10.214 \vert = 1.786$|
|6|12.5|$\vert 12.5 - 10.214 \vert = 2.286$|
|7|13.5|$\vert 13.5 - 10.214 \vert = 3.286$|
|**Total**|$\sum x_i = 71.5$|$\sum \vert x_i - \bar{x} \vert = 15.286$|

$$ \text{MD} = \frac{15.286}{7} \approx 2.184 \text{ years} $$

### 5. Calculation of the Standard Deviation

The standard deviation is the most frequently used and reliable measure of dispersion. It is defined as the root-mean-square deviation of the values from their mean. Because this is a _random sample_ drawn from a larger population (rather than an entire population), we calculate the Sample Standard Deviation ($s$) by dividing the sum of squared deviations by $n - 1$ (the degrees of freedom) instead of $n$.

$$ s = \sqrt{\frac{\sum (x_i - \bar{x})^2}{n - 1}} $$

**Step-by-step calculation:**

|$i$|Observation ($x_i$)|Deviation ($x_i - \bar{x}$)|Squared Deviation ($(x_i - \bar{x})^2$)|
|:-:|:-:|:-:|:-:|
|1|6.3|-3.914|15.321|
|2|7.2|-3.014|9.086|
|3|9.5|-0.714|0.510|
|4|10.5|0.286|0.082|
|5|12.0|1.786|3.189|
|6|12.5|2.286|5.224|
|7|13.5|3.286|10.796|
|**Total**|$\sum x_i = 71.5$|$\sum (x_i - \bar{x}) \approx 0$|$\sum (x_i - \bar{x})^2 = 44.208$|

Now, we substitute the sum of the squared deviations into the standard deviation formula:

$$ s = \sqrt{\frac{44.208}{7 - 1}} $$

$$ s = \sqrt{\frac{44.208}{6}} $$

$$ s = \sqrt{7.368} $$

$$ s \approx 2.714 \text{ years} $$

_(Note: If calculated using the direct method formula $s = \sqrt{\frac{\sum x_i^2 - \frac{(\sum x_i)^2}{n}}{n - 1}}$, the result perfectly matches $\approx 2.714$ years, validating the step above.)_

---

### Final Results Summary

Based on the calculations above for the incubation periods of the 7 HIV-infected individuals, the final parameters are:

- **Mean:** $10.21 \text{ years}$
- **Median:** $10.5 \text{ years}$
- **Mode:** $\text{None}$
- **Mean Deviation:** $2.18 \text{ years}$
- **Standard Deviation:** $2.71 \text{ years}$

# Problem 3
3. Find out the Range, IQR and Quartile Deviation for the given data of weight measurements (in kg) from 12 children of the same age in an area: 14, 12, 16, 13, 10, 16, 12, 16, 15, 11, 16, 13.
<u>Answers:</u>
To analyze the variability of the given dataset of weight measurements, we will systematically calculate the Range, Interquartile Range (IQR), and Quartile Deviation (Semi-interquartile Range).
### Data Organization
First, we must arrange the given ungrouped data (weight of 12 children in kg) in an ascending order of magnitude to properly identify our positional values (like quartiles) and extremes.

**Raw Data:** 14, 12, 16, 13, 10, 16, 12, 16, 15, 11, 16, 13 **Number of observations ($n$):** 12

|Serial Number ($i$)|Weight ($X_i$) in kg|
|:--|:--|
|1|10|
|2|11|
|3|12|
|4|12|
|5|13|
|6|13|
|7|14|
|8|15|
|9|16|
|10|16|
|11|16|
|12|16|

### 1. Calculation of Range

The **Range** is the simplest measure of dispersion. It is defined as the difference between the highest (maximum) and lowest (minimum) figures in a given sample.

$$ Range = Maximum \text{ value} - Minimum \text{ value} $$

From our ordered table:

- Maximum value = 16 kg
- Minimum value = 10 kg

$$ Range = 16 - 10 = 6 \text{ kg} $$

---

### 2. Calculation of Interquartile Range (IQR)
The **Interquartile Range (IQR)** represents the middle 50% of the data and is calculated as the difference between the third quartile ($Q_3$) and the first quartile ($Q_1$).
To find the IQR, we must first locate $Q_1$ and $Q_3$. For an ungrouped series, the positional formulas are based on dividing the dataset into four equal parts:
**First Quartile ($Q_1$):** This value divides the distribution such that 25% of the observations fall below it. Its position is found using the formula: $$ Q_1 \text{ position} = \frac{n + 1}{4} $$ $$ Q_1 \text{ position} = \frac{12 + 1}{4} = \frac{13}{4} = 3.25^{th} \text{ term} $$ Since the position is 3.25, $Q_1$ lies between the $3^{rd}$ and $4^{th}$ observations.

- $3^{rd}$ observation = 12 kg
- $4^{th}$ observation = 12 kg

Because both the $3^{rd}$ and $4^{th}$ values are identical, the value of $Q_1$ is simply: $$ Q_1 = 12 \text{ kg} $$

**Third Quartile ($Q_3$):** This value divides the distribution such that 75% of the observations fall below it. Its position is found using the formula: $$ Q_3 \text{ position} = \frac{3(n + 1)}{4} $$ $$ Q_3 \text{ position} = 3 \times 3.25 = 9.75^{th} \text{ term} $$ The 9.75th position lies between the $9^{th}$ and $10^{th}$ observations.

- $9^{th}$ observation = 16 kg
- $10^{th}$ observation = 16 kg

Because both the $9^{th}$ and $10^{th}$ values are identical, the value of $Q_3$ is: $$ Q_3 = 16 \text{ kg} $$

**Interquartile Range:** $$ IQR = Q_3 - Q_1 $$ $$ IQR = 16 - 12 = 4 \text{ kg} $$

---

### 3. Calculation of Quartile Deviation

The **Quartile Deviation**, also known as the **Semi-interquartile Range**, is exactly half of the Interquartile Range. It is a measure of dispersion that describes the average distance of the first and third quartiles from the median, effectively removing the influence of extreme outlying values at both ends of the distribution.

$$ Quartile \text{ Deviation } (Q) = \frac{Q_3 - Q_1}{2} $$

Substituting the values we obtained: $$ Quartile \text{ Deviation } (Q) = \frac{16 - 12}{2} $$ $$ Quartile \text{ Deviation } (Q) = \frac{4}{2} = 2 \text{ kg} $$

### Summary of Results

- **Range**: 6 kg
- **Interquartile Range (IQR)**: 4 kg
- **Quartile Deviation**: 2 kg

# Problem 4
4. The following are haemoglobin levels (gms%) of 15 pregnant mothers: 11.6, 10.3. 10, 11.5, 11.8, 11.8, 12.1, 10.8, 11.9, 10.7, 11.5, 11.1, 8.9, 9.2 & 8.8. Calculate Measures of central tendency (mean, median and mode).
<u>Answers:</u>
Here is the detailed step-by-step calculation for the measures of central tendency (mean, median, and mode) for the given dataset of haemoglobin levels.
### Step 1: Organize the Data
Before calculating the measures of central tendency, it is best practice to arrange the raw data in an ascending order of magnitude. This step is strictly required to locate the median and also makes it much easier to identify the mode.

Dataset ($n=15$): 11.6, 10.3, 10.0, 11.5, 11.8, 11.8, 12.1, 10.8, 11.9, 10.7, 11.5, 11.1, 8.9, 9.2, 8.8

| Serial No. | Raw Data (gms%) | Sorted Data ($X$) |
| :---: | :---: | :---: |
| 1 | 11.6 | 8.8 |
| 2 | 10.3 | 8.9 |
| 3 | 10.0 | 9.2 |
| 4 | 11.5 | 10.0 |
| 5 | 11.8 | 10.3 |
| 6 | 11.8 | 10.7 |
| 7 | 12.1 | 10.8 |
| 8 | 10.8 | 11.1 |
| 9 | 11.9 | 11.5 |
| 10 | 10.7 | 11.5 |
| 11 | 11.5 | 11.6 |
| 12 | 11.1 | 11.8 |
| 13 | 8.9 | 11.8 |
| 14 | 9.2 | 11.9 |
| 15 | 8.8 | 12.1 |
| **Total ($n$)** | **15** | **15** |

### Step 2: Calculate the Mean
The arithmetic mean is the central value obtained by summing up all the individual observations and dividing that total by the number of observations.

The formula for the mean ($\bar{X}$) is:
$$
\bar{X} = \frac{\sum X}{n}
$$

Where:
* $\sum X$ is the summation of all the observations.
* $n$ is the total number of observations (which is 15).

First, let us calculate the sum of all haemoglobin levels:
$$
\sum X = 8.8 + 8.9 + 9.2 + 10.0 + 10.3 + 10.7 + 10.8 + 11.1 + 11.5 + 11.5 + 11.6 + 11.8 + 11.8 + 11.9 + 12.1 = 162.0
$$

Now, apply the sum to the formula:
$$
\bar{X} = \frac{162.0}{15} = 10.8
$$

**Mean = 10.8 gms%**
### Step 3: Calculate the Median
The median represents the middlemost value of a series when the data is arranged in ascending or descending order. Because the total number of observations ($n = 15$) is an odd number, we use the following formula to find the exact position of the median observation:

$$
\text{Position} = \frac{n + 1}{2}
$$

Substitute the value of $n$:
$$
\text{Position} = \frac{15 + 1}{2} = \frac{16}{2} = 8
$$

Looking back at our sorted data table in Step 1, the 8th observation in the ordered list is 11.1 gms%.

**Median = 11.1 gms%**
### Step 4: Calculate the Mode
The mode is simply defined as the most frequently occurring value (the most fashionable observation) in a distribution. To find the mode, we count the frequency of each distinct observation in our sorted dataset.

By observing the sorted list:
* The value **11.5** appears exactly 2 times.
* The value **11.8** appears exactly 2 times.
* All other values appear only 1 time.

Because there are two different values that share the highest frequency, this specific data series represents a bimodal distribution.

**Mode = 11.5 gms% and 11.8 gms%**

### Final Summary
* **Mean:** 10.8 gms%
* **Median:** 11.1 gms%
* **Mode:** 11.5 gms% and 11.8 gms% (Bimodal)

# Problem 5
5. The following table represents mean and standard deviation (SD) of Hb level and diastolic B.P. Calculate the variation & infer which characteristic shows more variation

| Group        | n   | Mean | SD  |  
| ------------ | --- | ---- | -- | 
| Hb           | 10  | 10   | 2.5 |   
| Diastolic BP | 10  | 80   | 6.8 |
<u>Answers:</u>
To compare the variability of two different biological characteristics that have different units of measurement (e.g., Hemoglobin in g/dL and Diastolic BP in mmHg) and different magnitudes, we cannot simply compare their Standard Deviations (SD) directly. Instead, we must use a measure of relative dispersion known as the **Coefficient of Variation (CV)**.

The Coefficient of Variation is a unit-free measure that expresses the standard deviation as a percentage of the mean, allowing for an accurate comparison of variability between dissimilar characteristics.
### Formula
The formula for the Coefficient of Variation is:

$$ CV = \left( \frac{SD}{Mean} \right) \times 100 $$

### Step-by-Step Calculation

**Step 1: Calculate the Coefficient of Variation for Hemoglobin (Hb) level**

- Given Mean = 10
- Given SD = 2.5

$$ CV_{Hb} = \left( \frac{2.5}{10} \right) \times 100 $$

$$ CV_{Hb} = 0.25 \times 100 = 25\% $$

**Step 2: Calculate the Coefficient of Variation for Diastolic Blood Pressure (DBP)**

- Given Mean = 80
- Given SD = 6.8

$$ CV_{DBP} = \left( \frac{6.8}{80} \right) \times 100 $$

$$ CV_{DBP} = 0.085 \times 100 = 8.5\%$$ 

### Summary Data Table

Here is the structured representation of the provided data alongside our calculated variations:

|Group|n|Mean|SD|Coefficient of Variation (CV)|
|---|---|---|---|---|
|**Hb**|10|10|2.5|$25\%$|
|**Diastolic BP**|10|80|6.8|$8.5\%$|

### Inference

By comparing the resulting Coefficients of Variation, we can objectively determine which characteristic exhibits a wider relative spread around its central value.

- The CV for Hemoglobin is $25\%$.
- The CV for Diastolic Blood Pressure is $8.5\%$.

**Conclusion:** The **Hemoglobin (Hb) level** shows much greater relative variation compared to Diastolic Blood Pressure within this sample. Even though the absolute Standard Deviation of Diastolic BP (6.8) is numerically larger than that of Hb (2.5), evaluating them relative to their respective means proves that Hb is the more highly variable characteristic.

# Problem 6
6. The following data shows the monthly expenses of 6 families: 12, 15, 10, 18, 14, 20. Calculate the Mean, Standard deviation and CV.
<u>Answers:</u>
### Data Presentation and Tabulation
To calculate the Mean, Standard Deviation (SD), and Coefficient of Variation (CV), we first organize the data into a frequency distribution table. For a small ungrouped series like this, we list the individual observations ($X$), calculate their deviation from the mean ($X - \bar{X}$), and square these deviations ($(X - \bar{X})^2$).

Let $X$ represent the monthly expenses of the families, and $n$ represent the total number of families ($n = 6$).

|Family|Expenses ($X$)|Deviation ($x = X - \bar{X}$)|Squared Deviation ($x^2$)|
|:-:|:-:|:-:|:-:|
|1|12|-2.83|8.01|
|2|15|0.17|0.03|
|3|10|-4.83|23.33|
|4|18|3.17|10.05|
|5|14|-0.83|0.69|
|6|20|5.17|26.73|
|**Total**|**$\sum X = 89$**|**$\sum x \approx 0$**|**$\sum x^2 = 68.84$**|

_(Note: The exact sum of squared deviations $\sum x^2$ is mathematically $68.833$. We will use exact figures in the equations below to prevent rounding errors.)_

---

### 1. Calculation of Mean ($\bar{X}$)

The arithmetic mean is obtained by summing up all the individual observations ($\sum X$) and dividing the total by the number of observations ($n$).

**Formula:** $$ \bar{X} = \frac{\sum X}{n} $$

**Steps:** $$ \bar{X} = \frac{12 + 15 + 10 + 18 + 14 + 20}{6} $$

$$ \bar{X} = \frac{89}{6} $$

$$ \bar{X} = 14.833... \approx 14.83 $$

**Answer:** The Mean monthly expense is **14.83**.

---

### 2. Calculation of Standard Deviation ($s$)

Standard deviation is the root-mean-square deviation of the values from their mean. Because this data represents a sample of families (rather than an entire population), we calculate the **sample standard deviation** by dividing the sum of squared deviations by $n - 1$ (also known as the degrees of freedom) to get an unbiased estimate.

**Formula:** $$ s = \sqrt{ \frac{\sum (X - \bar{X})^2}{n - 1} } $$

**Steps:**

1. **Sum of Squares ($\sum x^2$):** From our table, the sum of the squared deviations is $68.833$.
2. **Calculate Variance ($s^2$):** Divide the sum of squares by $n - 1$ (which is $6 - 1 = 5$). $$ s^2 = \frac{68.833}{5} $$ $$ s^2 = 13.766 $$
3. **Calculate Standard Deviation ($s$):** Take the square root of the variance. $$ s = \sqrt{13.766} $$ $$ s \approx 3.71 $$

**Answer:** The Standard Deviation is **3.71**.

---

### 3. Calculation of Coefficient of Variation (CV)

The Coefficient of Variation is a unit-free measure used to compare relative dispersion. It expresses the standard deviation as a percentage of the mean.

**Formula:** $$ CV = \frac{s}{\bar{X}} \times 100 $$

**Steps:** $$ CV = \frac{3.71}{14.83} \times 100 $$

$$ CV = 0.25016 \times 100 $$

$$ CV \approx 25.02\% $$

**Answer:** The Coefficient of Variation is **25.02%**.
