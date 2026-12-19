---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 583
---

# Define regression and types of regression

### **Definition of Regression**
Regression is a mathematical procedure used to describe, estimate, and evaluate the relationship or association between two or more study variables. 

*   It enables us to **predict or estimate** the value of one characteristic (the *<u>dependent variable</u>*, usually denoted as Y) from the knowledge of another characteristic (the *<u>independent variable</u>*, denoted as X), provided they are correlated.
*   The term "regression" literally implies a change in the measurements of a variable character, on the positive or negative side, beyond the mean.

**Regression Coefficient ($b$):** 
It is a crucial constant in regression analysis. It measures the change in one dependent variable (y) for a **single-unit change** in the independent variable (x). 

> [!warning] Diagram Alert
> Scatter plot with a regression line (line of best fit) showing the relationship between an independent variable on the X-axis and a dependent variable on the Y-axis, demonstrating how Y is predicted from X

---

### **Types of Regression**
Depending on the number of variables, the nature of the data, and the shape of the relationship, regression is classified into several types:

**1. Simple Linear Regression**
*   **Concept:** Involves only **one** dependent variable and **one** independent variable. The relationship forms a straight line.
*   **Equation:** $y = a + b(x)$.

**2. Multiple Linear Regression**
*   **Concept:** Involves **one** dependent variable but **more than one** independent variables. It is heavily used to control for confounding factors.
*   **Equation:** $y = a + b(x_1) + c(x_2) + d(x_3)$.

**3. Simple Curvilinear Regression**
*   **Concept:** Involves **one** dependent variable and **one** independent variable, but the relationship is not a straight line. It involves some power of the independent variable.
*   **Equation Example:** $y = a + b(x)^6$.

**4. Multiple Curvilinear Regression**
*   **Concept:** Involves **one** dependent variable and **more than one** independent variables, with some powers of independent variables.
*   **Equation Example:** $y = a + b(x_1)^2 + c(x_2)^4 + d(x_3)^3$.

**5. Logistic Regression**
*   **Concept:** Used specifically when the dependent (outcome) variable is **qualitative and dichotomous** (binary; e.g., Yes/No, Dead/Alive, Diseased/Healthy). It models the *log odds* of an outcome.

**6. Log-Link / Poisson Regression**
*   **Concept:** Used to study the *relative or percent change* in an outcome variable (often used for discrete count data or disease incidence rates).

**7. Cox Proportional Hazards Model**
*   **Concept:** A regression method specifically used for **survival data** that smoothly accounts for censoring and adjusts for multiple confounding characteristics simultaneously.

---

### **Mnemonic to Remember Types of Regression**
To remember the core types of regression models easily, think of: 
**"<u>S</u>ome <u>M</u>onkeys <u>C</u>ook <u>L</u>ovely <u>P</u>asta <u>C</u>urry"**

*   **<u>S</u>**ome = **S**imple Linear
*   **<u>M</u>**onkeys = **M**ultiple Linear
*   **<u>C</u>**ook = **C**urvilinear (Simple & Multiple)
*   **<u>L</u>**ovely = **L**ogistic
*   **<u>P</u>**asta = **P**oisson (Log-Link)
*   **<u>C</u>**urry = **C**ox Proportional Hazards Model

---

### **Clinical Relevance of Regression**
Regression analysis is deeply embedded in everyday clinical and epidemiological practice. 
*   **Predicting Physiological Parameters:** You can predict a person’s expected blood pressure (dependent variable) using their age (independent variable) or estimate weight gain based on calorie intake. 
*   **Pharmacological Responses:** It is used to predict changes in heart rate corresponding to varying concentrations of an injected drug.
*   **Adjusting for Confounders:** Multiple regression allows researchers to assess the true effect of a risk factor by "holding other variables constant". For example, determining the direct impact of diabetes on kidney function while mathematically adjusting for age, NSAID use, and hypertension.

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
