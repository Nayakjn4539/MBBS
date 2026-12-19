---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 568
---

# Correlation and Regression

In biostatistics, when dealing with two quantitative or continuous variables (e.g., height and weight, age and blood pressure), it is essential to determine if they are related, the strength of that relationship, and how one variable predicts the other. This is achieved through **correlation** and **regression** analysis.

---

### **1. CORRELATION**

**Definition:** Correlation indicates the *degree and direction* of a linear relationship or association between two continuous variables. 
*   **Important Caveat:** Correlation simply implies that two variables exist together; *it does not necessarily imply causation*. 

**Scatter Diagram (Dot Diagram):** 
A graphical presentation used to depict the correlation between two quantitative variables. The varying frequencies give a number of dots that show a scatter, and an imaginary line is drawn to show the trend.
> [!warning] Diagram Alert
> Scatter diagram depicting perfectly positive, perfectly negative, moderately positive, moderately negative, and zero correlation trends

#### **A. Correlation Coefficient ($r$)**
It is a mathematical measure of the strength and direction of the relationship between two variables.
*   The value of $r$ always lies between **–1.0 and +1.0** (i.e., –1 < $r$ < +1).

**Types of Correlation:**
| Type of Correlation | Value of '$r$' | Interpretation | Example |
| :--- | :--- | :--- | :--- |
| **Perfect Positive** | $r = +1$ | Both variables rise/fall in the exact same proportion. | Extremely rare in biology (e.g., Age & height up to a certain age). |
| **Moderately Positive** | $0 < r < +1$ | Rise in one variable leads to a rise in the other, but not perfectly proportional. | Temperature and pulse rate; Height and weight. |
| **Perfect Negative** | $r = -1$ | Rise in one variable leads to a proportionate fall in the other. | Pressure and volume of a gas at a constant temperature. |
| **Moderately Negative** | $-1 < r < 0$ | Rise in one variable leads to a fall in the other. | Age and vital capacity in adults; Income and infant mortality rate. |
| **Absolute Zero (No Correlation)** | $r = 0$ | Complete independence. Rise/fall in one variable leads to no change in the other. | Height and pulse rate. |

#### **B. Types of Correlation Coefficients**
1.  **Pearson’s Correlation Coefficient ($r$):** Used for *ungrouped series* when the associated variables are *normally distributed*.
2.  **Spearman’s Rank Correlation Coefficient ($\rho$):** Used for *grouped series* when the associated variables are *not normally distributed*.

> **Mnemonic to remember Correlation Coefficients:**
> **"P**erfectly **N**ormal **P**earson, **S**kewed **S**pearman"
> *   **P**earson = **N**ormal distribution
> *   **S**pearman = **S**kewed (Non-normal) distribution

---

### **2. REGRESSION**

**Definition:** While correlation measures the strength of a relationship, regression provides the *structure and quantification* of that relationship. It enables us to **predict or estimate** the value of one dependent variable ($Y$) based on the known value of an independent variable ($X$).

#### **A. Regression Coefficient ($b$)**
*   It is a measure of the relative change in the dependent variable ($Y$) for one unit of change in the independent variable ($X$).
*   **Regression line:** When expected values of $Y$ corresponding to $X$ are plotted on a graph, it forms a straight line called the regression line (or the mean correlation line). 

#### **B. The Regression Equation**
The standard equation for a simple linear regression is: 
<center><b> $Y = a + bX$ </b></center>

*   **$Y$** = Dependent variable (the outcome you are trying to predict).
*   **$X$** = Independent variable (the known predictor variable).
*   **$a$** = Constant (the intercept; value of $Y$ when $X$ is 0).
*   **$b$** = Regression coefficient (slope of the line).

#### **C. Types of Regression**
| Type | Characteristics |
| :--- | :--- |
| **Simple linear regression** | Only 1 dependent and 1 independent variable ($Y = a + bX$). |
| **Multiple linear regression** | Only 1 dependent variable but >1 independent variables ($Y = a + bX_1 + cX_2 + dX_3$). |
| **Logistic regression** | Used when the outcome/dependent variable is qualitative/dichotomous (e.g., Disease: Yes/No). |

---

### **3. COEFFICIENT OF DETERMINATION ($r^2$)**
*   It is the square of the correlation coefficient ($r^2$).
*   It signifies the *percentage of variation* in a dependent variable that is explained by the independent variable(s).
*   **Range:** $0 < r^2 < +1$.

---

### **CLINICAL RELEVANCE in COMMUNITY MEDICINE**
*   **Etiological Studies & Causation:** Determining the degree of association between cholesterol intake and coronary heart disease (correlation). 
*   **Predictive Medicine:** Using linear regression to predict a patient's expected blood pressure (Dependent variable $Y$) based on their increasing age (Independent variable $X$). 
*   **Pharmacology:** Predicting heart rate response based on the exact concentration of an injected drug.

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
