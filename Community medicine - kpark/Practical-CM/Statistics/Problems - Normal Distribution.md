# Problem 1
1. The menstruation cycle of women follows normal distribution with a mean of 28 days and SD of 2 days. Find the percentage and probability of females having a menstrual cycle between 26 and 34 days. Draw a normal distribution curve and depict the area covered under ±1, +2, +3 SD.
<u>Answers:</u>
## Analysis of the Menstrual Cycle Normal Distribution

A normal distribution is a bilaterally symmetrical, bell-shaped continuous frequency distribution curve where the mean, median, and mode completely coincide at the center. In biostatistics, determining the probability of a value falling within a certain range requires transforming the raw data points into standard normal deviates, also known as Z-scores.

### 1. Data Representation

Below is the structured data extracted from the given problem statement:

| Parameter | Symbol | Value |
| :--- | :---: | :---: |
| Mean | $\mu$ | 28 days |
| Standard Deviation | $\sigma$ | 2 days |
| Lower Target Boundary | $X_1$ | 26 days |
| Upper Target Boundary | $X_2$ | 34 days |

---

### 2. Step-by-Step Calculation

#### Step 1: Formula for Standard Normal Deviate (Z-Score)
To find the probability of a female having a menstrual cycle between 26 and 34 days, we must first convert these cycle lengths into Z-scores. The Z-score measures how many standard deviations an observation is above or below the mean.

The formula for the Z-score is:
$$
Z = \frac{X - \mu}{\sigma}
$$

#### Step 2: Calculate the Z-scores for the given boundaries
For the lower boundary ($X_1 = 26$ days):
$$
Z_1 = \frac{26 - 28}{2} = \frac{-2}{2} = -1.0
$$

For the upper boundary ($X_2 = 34$ days):
$$
Z_2 = \frac{34 - 28}{2} = \frac{6}{2} = +3.0
$$

This means we need to find the probability (area under the normal curve) between $Z = -1.0$ and $Z = +3.0$.

#### Step 3: Determine the Area Under the Normal Curve
According to the empirical properties of the standard normal distribution:

* **Mean ± 1 SD** ($\mu \pm 1\sigma$) encompasses approximately 68.27% of the total observations. Because the curve is perfectly symmetrical, the area between the mean ($Z = 0$) and -1 SD ($Z = -1.0$) is exactly half of this:
$$
P(-1 \le Z \le 0) = \frac{68.27\%}{2} = 34.135\%
$$

* **Mean ± 3 SD** ($\mu \pm 3\sigma$) encompasses approximately 99.73% of the total observations. The area between the mean ($Z = 0$) and +3 SD ($Z = +3.0$) is exactly half of this:
$$
P(0 \le Z \le 3) = \frac{99.73\%}{2} = 49.865\%
$$

#### Step 4: Calculate Final Probability and Percentage
To find the total percentage of females falling within this 26 to 34 days range, we sum the two calculated areas:
$$
\text{Total Percentage} = 34.135\% + 49.865\% = 84.00\%
$$

To express this as a probability, we convert the percentage to a decimal:
$$
\text{Probability} = \frac{84.00}{100} = 0.84
$$

**Conclusion:** There is an **84%** percentage, or a **0.84** probability, that a randomly selected female will have a menstrual cycle between 26 and 34 days.

---

### 3. Graphical Representation (Normal Curve)

The following Mermaid graph depicts the ideal Gaussian normal distribution curve for this population, illustrating the data spread across standard deviations.

```mermaid
%%{init: { 
  "theme": "dark", 
  "themeVariables": { 
    "xyChart": { 
      "plotColorPalette": "#FFEB3B" 
    } 
  } 
} }%%
xychart-beta
    title "Normal Distribution Curve (Mean = 28, SD = 2)"
    x-axis "Days & Z-scores" ["22 (-3σ)", "24 (-2σ)", "26 (-1σ)", "28 (μ)", "30 (+1σ)", "32 (+2σ)", "34 (+3σ)"]
    y-axis "Probability Density" 0.0 --> 0.5
    line [0.004, 0.054, 0.242, 0.399, 0.242, 0.054, 0.004]
```

To clearly depict the area covered under ±1 SD, ±2 SD, and ±3 SD, we look at the exact population dispersion:

```mermaid
graph TD
    A[Normal Distribution Limits <br/> Mean = 28 Days] --> B
    A --> C
    A --> D
    B["±1 SD (26 to 30 Days)"] --> B1["Covers 68.27% of Population"]
    C["±2 SD (24 to 32 Days)"] --> C1["Covers 95.45% of Population"]
    D["±3 SD (22 to 34 Days)"] --> D1["Covers 99.73% of Population"]
    style B fill:#e6f3ff,stroke:#333,stroke-width:2px
    style C fill:#b3d9ff,stroke:#333,stroke-width:2px
    style D fill:#80bfff,stroke:#333,stroke-width:2px
```

> **Note:** The calculated range from our mathematical steps (26 to 34 days) functionally covers the left half of the ±1 SD sector combined with the entire right half of the ±3 SD sector.

# Problem 2
2. The mean pulse rate of a group of individuals is 72/min with SD 4/min. Assuming the pulse rate follows normal distribution, what is the percentage and probability of the population that will have pulse rate 76 and above.
<u>Answer:</u>
### Problem Analysis & Given Data

To find the percentage and probability of a population having a pulse rate of 76 beats per minute and above, we must analyze the distribution of the data based on the properties of the Normal (Gaussian) curve.

According to the provided data, we have:

* **Mean ($\mu$)** = 72 beats/min
* **Standard Deviation ($\sigma$)** = 4 beats/min
* **Target Value ($X$)** = 76 beats/min

### Step 1: Calculate the Standard Normal Deviate (Z-score)

To determine the probability of a specific observation occurring in a normally distributed dataset, we first need to convert the target value into a Standard Normal Deviate, commonly known as a Z-score. The Z-score tells us exactly how many standard deviations our value ($X$) is away from the mean ($\mu$).

The formula for the Z-score is:
$$
Z = \frac{X - \mu}{\sigma}
$$

Substituting our given values into the formula:
$$
Z = \frac{76 - 72}{4}
$$
$$
Z = \frac{4}{4}
$$
$$
Z = +1.0
$$

This calculated Z-score indicates that a pulse rate of 76 is exactly 1 standard deviation above the mean.

### Step 2: Determine Probability using the Standard Normal Curve

In a normal distribution, the total area under the curve represents 100% of the population, which equals a total probability of 1.0. The curve is bilaterally symmetrical, meaning 50% (0.50 probability) of the values lie above the mean, and 50% lie below the mean.

According to the characteristics of the normal distribution curve, the area falling between Mean $\pm$ 1 SD ($\mu \pm 1\sigma$) covers approximately 68.27% of all values. Because the curve is perfectly symmetrical, exactly half of this area lies between the mean and $+1\sigma$:
$$
\text{Area between } \mu \text{ and } +1\sigma = \frac{68.27\%}{2} = 34.13\%
$$

To find the probability of finding a pulse rate of 76 or above (which corresponds to $X \ge 76$ or $Z \ge +1.0$), we must subtract the area between the mean and $+1\sigma$ from the entire right half of the curve (which represents 50% or 0.5 probability).
$$
P(X \ge 76) = P(Z \ge +1.0)
$$
$$
P(Z \ge +1.0) = 0.5000 - 0.3413
$$
$$
P(Z \ge +1.0) = 0.1587
$$

### Step 3: Conclusion & Final Results

Based on the Standard Normal Probability parameters, the probability of the random variable (pulse rate) being more than 76 is **0.1587**. By multiplying the probability by 100, we convert this to a percentage.

Therefore, **15.87%** of the population is expected to have a pulse rate of 76 beats per minute and above.

---

### Data Summary Table

Here is a structured table containing the statistical parameters for your notes:

| Statistical Parameter | Value | Interpretation |
| :-- | :-- | :-- |
| Mean ($\mu$) | 72 | Central value of the pulse rate. |
| Standard Deviation ($\sigma$) | 4 | Measure of dispersion. |
| Target Observation ($X$) | 76 | The specific pulse rate being evaluated. |
| Z-Score ($Z$) | +1.0 | Standard deviations above the mean. |
| Probability ($P(X \ge 76)$) | 0.1587 | The relative frequency of occurrence. |
| **Percentage** | **15.87%** | **Proportion of population $\ge$ 76 beats/min.** |

---

### Graphical Representation

Below is the Mermaid code representing the Normal Distribution Curve of the pulse rate data, plotting the standard deviations against their corresponding probabilities. The target region calculated above corresponds to the area strictly to the right of the `76 (+1σ)` mark.

```mermaid
%%{init: {
  "theme": "dark",
  "themeVariables": {
    "xyChart": {
      "plotColorPalette": "#FFEB3B"
    }
  }
} }%%
xychart-beta
    title "Normal Distribution Curve for Pulse Rate (Mean = 72, SD = 4)"
    x-axis "Pulse Rate (beats/min) & Z-scores" ["60 (-3σ)", "64 (-2σ)", "68 (-1σ)", "72 (μ)", "76 (+1σ)", "80 (+2σ)", "84 (+3σ)"]
    y-axis "Probability Density" 0.0 --> 0.5
    line [0.004, 0.054, 0.242, 0.399, 0.242, 0.054, 0.004]
```

# Problem 3
3. The mean height of the students is 165 cm with SD of 5 cm. If we assume that the population's mean height follows normal distribution. What will be the +2 SD and -2 SD values?

<u>Answer:</u>
To find the +2 Standard Deviation (+2 SD) and -2 Standard Deviation (-2 SD) values for the students' heights, we apply the mathematical properties of a normal (Gaussian) distribution.
### **1. Given Data**

* **Mean ($\mu$):** 165 cm
* **Standard Deviation ($\sigma$):** 5 cm
### **2. Understanding the Normal Distribution**

A normal distribution is a continuous probability distribution that is bilaterally symmetrical and bell-shaped, where the mean, median, and mode all coincide at the center of the distribution.

In a perfectly normal distribution, the dispersion of data points around the mean follows the empirical rule:

* **$\mu \pm 1\sigma$** covers approximately 68.27% of the values.
* **$\mu \pm 2\sigma$** covers approximately 95.45% of the values.
* **$\mu \pm 3\sigma$** covers approximately 99.73% of the values.

This means that approximately 95.45% of the students will have a height that falls exactly within the -2 SD and +2 SD range.
### **3. Step-by-Step Calculation**

**Calculating the +2 SD Limit:**
The upper limit is calculated by adding two standard deviations to the mean.
$$
\text{Upper Limit} = \mu + 2\sigma
$$
$$
\text{Upper Limit} = 165 + 2(5)
$$
$$
\text{Upper Limit} = 165 + 10 = 175
$$
**(Upper Limit = 175 cm)**

**Calculating the -2 SD Limit:**
The lower limit is calculated by subtracting two standard deviations from the mean.
$$
\text{Lower Limit} = \mu - 2\sigma
$$
$$
\text{Lower Limit} = 165 - 2(5)
$$
$$
\text{Lower Limit} = 165 - 10 = 155
$$
**(Lower Limit = 155 cm)**
### **4. Summary Table of the Distribution**

Below is a structured table showing the step-wise dispersion of the students' heights across the normal curve.

| Standard Deviation ($\sigma$) | Formula | Calculated Height (cm) | Interpretation |
| :-- | :-- | :-- | :-- |
| **-3 SD** | $\mu - 3\sigma$ | 150 | 0.13% of students are shorter than this |
| **-2 SD** | $\mu - 2\sigma$ | 155 | Lower bound of the central 95.45% |
| **-1 SD** | $\mu - 1\sigma$ | 160 | Lower bound of the central 68.27% |
| **Mean ($\mu$)** | $\mu$ | 165 | The central value / average height |
| **+1 SD** | $\mu + 1\sigma$ | 170 | Upper bound of the central 68.27% |
| **+2 SD** | $\mu + 2\sigma$ | 175 | Upper bound of the central 95.45% |
| **+3 SD** | $\mu + 3\sigma$ | 180 | 0.13% of students are taller than this |

### **5. Graphical Representation**

Here is the normal distribution curve modeled using Mermaid.js, reflecting the mean of 165 cm and a standard deviation of 5 cm.

```mermaid
%%{init: {
  "theme": "dark",
  "themeVariables": {
    "xyChart": {
      "plotColorPalette": "#FFEB3B"
    }
  }
} }%%
xychart-beta
    title "Normal Distribution Curve of Student Heights (Mean = 165cm, SD = 5cm)"
    x-axis "Height in cm & Z-scores" ["150 (-3σ)", "155 (-2σ)", "160 (-1σ)", "165 (μ)", "170 (+1σ)", "175 (+2σ)", "180 (+3σ)"]
    y-axis "Probability Density" 0.0 --> 0.5
    line [0.004, 0.054, 0.242, 0.399, 0.242, 0.054, 0.004]
```

**Conclusion:** Assuming a normal distribution, the -2 SD value is **155 cm**, and the +2 SD value is **175 cm**. Approximately 95.45% of the student population will have heights falling within this specific interval.

# Problem 4
4. The menstrual cycle of women follows normal distribution with a mean of 28 days and SD of 2 days. 99% women will lie under what range of values?
<u>Answer:</u>
To determine the range of values under which 99% of women's menstrual cycles fall, we must apply the empirical rules of the standard normal (Gaussian) distribution. In a normal distribution, the data is bilaterally symmetrical and clustered around the central mean.
### 1. Identify the Given Parameters

- **Mean (** $\mu$ **):** 28 days
- **Standard Deviation (** $\sigma$ **):** 2 days
### 2. Apply Normal Distribution Properties

According to the principles of a normal distribution curve, the area under the curve dictates the probability (or percentage) of observations falling within a specific range of standard deviations from the mean:

- $\mu \pm 1\sigma$ covers 68.27% of values.
- $\mu \pm 1.96\sigma$ covers 95% of values.
- $\mu \pm 2\sigma$ covers 95.45% of values.
- $\mu \pm 2.58\sigma$ covers exactly 99% of values.
- $\mu \pm 3\sigma$ covers 99.73% of values.

Since the query specifically asks for the range encompassing **99% of women**, we must use the Z-score of 2.58.
### 3. Calculation of the 99% Range

The formula to calculate the confidence limits for 99% of the population is:

$$ \text{Range} = \mu \pm 2.58\sigma $$

We calculate the lower and upper limits by substituting the given values into the formula:

**Lower Limit:**

$$ \text{Lower Limit} = 28 - (2.58 \times 2) $$

$$ \text{Lower Limit} = 28 - 5.16 $$

$$ \text{Lower Limit} = 22.84 $$

**Upper Limit:**

$$ \text{Upper Limit} = 28 + (2.58 \times 2) $$

$$ \text{Upper Limit} = 28 + 5.16 $$

$$ \text{Upper Limit} = 33.16 $$

Thus, exactly 99% of women will have a menstrual cycle strictly ranging between **22.84 days and 33.16 days**.

_(Note: In some simplified general medical texts, 3 standard deviations are loosely quoted for "almost all" or roughly 99% of the population, which would yield a range of $28 \pm 6$, or 22 to 34 days. However, statistically, the precise range for exactly 99% requires the 2.58 multiplier)._
### 4. Tabular Representation of the Distribution

The table below breaks down the limits for various standard probabilities based on the mean of 28 days and SD of 2 days:

|Distribution Range|Z-score ($\vert Z \vert$)|Included Population|Calculated Range (Days)|
|---|---|---|---|
|$\mu \pm 1\sigma$|1.00|68.27%|26.00 to 30.00|
|$\mu \pm 1.96\sigma$|1.96|95.00%|24.08 to 31.92|
|$\mu \pm 2\sigma$|2.00|95.45%|24.00 to 32.00|
|$\mu \pm 2.58\sigma$|2.58|99.00%|22.84 to 33.16|
|$\mu \pm 3\sigma$|3.00|99.73%|22.00 to 34.00|

### 5. Graphical Representation

Below is the visual representation of the normal distribution curve for this dataset, mapping the cycle days against their respective standard deviations.

```mermaid
%%{init: {
  "theme": "dark",
  "themeVariables": {
    "xyChart": {
      "plotColorPalette": "#FFEB3B"
    }
  }
} }%%
xychart-beta
    title "Normal Distribution Curve of Menstrual Cycles (Mean = 28, SD = 2)"
    x-axis "Cycle Length in Days & Z-scores" ["22 (-3σ)", "24 (-2σ)", "26 (-1σ)", "28 (μ)", "30 (+1σ)", "32 (+2σ)", "34 (+3σ)"]
    y-axis "Probability Density" 0.0 --> 0.5
    line [0.004, 0.054, 0.242, 0.399, 0.242, 0.054, 0.004]
```
