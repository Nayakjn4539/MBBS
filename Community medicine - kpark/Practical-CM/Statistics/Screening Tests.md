To evaluate a screening test, a standard $2 \times 2$ contingency table is used to compare the test results against a gold-standard diagnostic method. The population is categorized into four groups:

- **True Positives ($a$ or $TP$)**: Individuals who have the disease and test positive.
- **False Positives ($b$ or $FP$)**: Individuals who do not have the disease but erroneously test positive.
- **False Negatives ($c$ or $FN$)**: Individuals who have the disease but erroneously test negative.
- **True Negatives ($d$ or $TN$)**: Individuals who do not have the disease and test negative.

Based on these values, the following parameters and formulas are used as screening test indicators:

### **1. Sensitivity (True Positive Rate)**

- **Formula:** $Sensitivity = \frac{a}{a+c} \times 100$ or $\frac{TP}{TP+FN} \times 100$
- **What it denotes:** The proportion of individuals who test positive among all people who actually have gold-standard evidence of the disease.
- **Interpretation:** Sensitivity measures the ability of a test to **correctly identify all those who have the disease**. A highly sensitive screening test is very useful because it yields few false negatives, meaning it rarely misses true cases of the disease.

### **2. Specificity (True Negative Rate)**

- **Formula:** $Specificity = \frac{d}{b+d} \times 100$ or $\frac{TN}{TN+FP} \times 100$
- **What it denotes:** The proportion of individuals who test negative among all people with gold-standard evidence for the absence of the disease.
- **Interpretation:** Specificity measures the ability of a test to **correctly identify those who do _not_ have the disease**. A highly specific test produces very few false positives, which is crucial for avoiding unnecessary diagnostic procedures, anxiety, and expenses for healthy individuals.

### **3. Positive Predictive Value (PPV)**

- **Formula:** $PPV = \frac{a}{a+b} \times 100$ or $\frac{TP}{TP+FP} \times 100$
- **What it denotes:** The probability of actually having the disease given a positive screening test result.
- **Interpretation:** PPV reflects the **diagnostic power of the test**. It is highly dependent on the prevalence of the disease in the tested population; as the prevalence of a disease increases in a population, the PPV of the screening test also increases.

### **4. Negative Predictive Value (NPV)**

- **Formula:** $NPV = \frac{d}{c+d} \times 100$ or $\frac{TN}{TN+FN} \times 100$
- **What it denotes:** The probability of _not_ having the actual disease given a negative screening test result.
- **Interpretation:** A high NPV provides strong reassurance to a patient that a negative result truly means they are free of the disease. Like PPV, it fluctuates depending on the frequency of the disease in the population.

### **5. Accuracy (Efficiency or Validity)**

- **Formula:** $Accuracy = \frac{a+d}{a+b+c+d} \times 100$ or $\frac{TP+TN}{TP+FP+FN+TN} \times 100$
- **What it denotes:** The percentage of times the test gave the correct answer (both true positives and true negatives) out of the total number of tests performed.
- **Interpretation:** Accuracy reflects the **degree of closeness of the measured test results to the actual (true) disease status**. It provides a broad overview of the test's overall validity, though it can be skewed if the disease is extremely rare.

### **6. Error Rates (False Positives and False Negatives)**

- **Formulas:**
    - **Percentage of False Positives:** $\frac{b}{b+d} \times 100$ or $\frac{FP}{FP+TN} \times 100$
    - **Percentage of False Negatives:** $\frac{c}{a+c} \times 100$ or $\frac{FN}{TP+FN} \times 100$
- **What they denote:** The percentage of incorrect classifications made by the test in healthy and diseased populations, respectively.
- **Interpretation:** A false-negative result gives patients a "false reassurance," potentially delaying crucial treatment. A false-positive result tells healthy people they are diseased, burdening the healthcare system with unnecessary follow-up diagnostics and causing the patient undue stress.

### **7. Likelihood Ratios (LR)**

- **Formulas:**
    - **Likelihood Ratio Positive (LR+):** $LR+ = \frac{Sensitivity}{1 - Specificity}$
    - **Likelihood Ratio Negative (LR-):** $LR- = \frac{1 - Sensitivity}{Specificity}$
- **What it denotes:** These ratios combine both the sensitivity and specificity of a test.
- **Interpretation:** Likelihood ratios allow for the easy conversion of pre-test probabilities into post-test probabilities. **LR+** estimates how much the odds of having the disease _increase_ when a test is positive, whereas **LR-** tells you how much the odds of the disease _decrease_ when a test is negative.


Here are the parameters and formulas for the Percentage of False Positives and Percentage of False Negatives, based on the standard $2 \times 2$ contingency table where $a$ = True Positives (TP), $b$ = False Positives (FP), $c$ = False Negatives (FN), and $d$ = True Negatives (TN):

### **8. Percentage of False Positives**

- **Formula:** $\frac{b}{b+d} \times 100$ or $\frac{FP}{FP+TN} \times 100$.
- **What it denotes:** It represents the proportion of people who do not have the disease but erroneously yield a positive test result.
- **Interpretation:** A false-positive result means that perfectly normal, healthy people are incorrectly told they have the disease. This subjects these individuals to further unnecessary diagnostic tests, causing them inconvenience, discomfort, psychological anxiety, and added financial expense. Additionally, a high rate of false positives places a heavy burden on the healthcare system's diagnostic facilities and can bring discredit to the overall screening program.

### **9. Percentage of False Negatives**

- **Formula:** $\frac{c}{a+c} \times 100$ or $\frac{FN}{TP+FN} \times 100$.
- **What it denotes:** It represents the proportion of people who actually have the disease but erroneously yield a negative test result.
- **Interpretation:** A false-negative result means that patients who truly have the disease are told they are free of it, providing them with a dangerous "false reassurance". Because of this false sense of security, patients might ignore the development of clinical signs and symptoms and postpone necessary medical treatment. This delay can be highly detrimental to the patient's health, particularly if the disease being screened for is serious and the screening test is unlikely to be repeated in the near 

### **10. What are TP and FN?**

- **True Positive (TP) or $a$:** This refers to the population of individuals who actually have the disease and correctly show a positive result on the screening test.
- **False Negative (FN) or $c$:** This refers to the population of individuals who actually have the disease but erroneously show a negative result on the screening test.

### **2. What is the Total Population?**

In the context of a screening test, the **Total Population** is the sum of all individuals who were tested and categorized in the $2 \times 2$ contingency table.

- **Formula:** $Total Population = TP + FP + FN + TN$ (or $a + b + c + d$).

### **3. Why is Total Population not used in these formulas?**

The total population is deliberately excluded from the denominators of certain formulas (like Sensitivity, Specificity, Percentage of False Positives, and Percentage of False Negatives) because these indicators are designed to evaluate the test's performance _within specific subgroups_, independent of how common or rare the disease is overall.

Here is why specific denominators are used instead of the total population:

- **For Sensitivity and Percentage of False Negatives:** These parameters assess how well the test performs exclusively among people who **actually have the disease**. Therefore, the only relevant denominator is the total number of diseased individuals ($TP + FN$ or $a + c$). If you divided by the total population, a highly sensitive test would mathematically appear to have poor sensitivity if the disease itself was just extremely rare in that population.
- **For Specificity and Percentage of False Positives:** These parameters assess how well the test performs exclusively among people who **do not have the disease** (the healthy population). Therefore, the correct denominator is the total number of non-diseased individuals ($FP + TN$ or $b + d$).

By restricting the denominator to these specific at-risk groups, Sensitivity and Specificity are considered inherent, fixed properties of the test itself that do not drastically change just because the disease frequency changes across different populations.

**When IS the Total Population used?** The total population _is_ used as the denominator when you need a broad overview of the community or the overall test validity. For example:

- **Disease Prevalence:** $\frac{TP + FN}{TP + FP + FN + TN} \times 100$ (Measures the total proportion of people who have the disease out of everyone tested).
- **Overall Accuracy:** $\frac{TP + TN}{TP + FP + FN + TN} \times 100$ (Measures the percentage of times the test gave the correct answer out of the total number of tests performed).