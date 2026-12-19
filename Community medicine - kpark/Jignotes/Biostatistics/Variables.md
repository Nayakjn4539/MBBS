---
status: pending
tags: []
subject:
topic:
up: 189
Date: 2026-04-23
Time: 08:55
video link:
---
# Variables
**Variables** in biostatistics are defined as **characteristics, attributes, or qualities that take on different values in different persons, places, things, or at different times**. They represent a quantity that varies within biological limits, such as height, weight, blood pressure, or age, and are typically denoted by the mathematical symbol $X$. Because biological subjects naturally exhibit variations (e.g., no two measurements in humans are absolutely equal), variables are the fundamental raw material used to collect, summarize, and analyze data in clinical and epidemiological research.

# Functions of Variables
**How Variables Function and What They Are Used For** In clinical research studies, variables function as the specific measurements or data points collected to answer a research question. Their primary functions and uses include:

- **Data Classification and Presentation:** Variables allow raw data to be sorted, categorized, and presented meaningfully in frequency distribution tables, histograms, scatter plots, and other graphical formats.
- **Statistical Analysis:** They enable researchers to calculate measures of central tendency (like mean, median, and mode) and measures of dispersion (like standard deviation and variance) to establish what is considered "normal" within a healthy population versus what is abnormal or pathological.
- **Hypothesis Testing and Prediction:** Variables function as exposures (independent variables or predictors) and outcomes (dependent variables) to test for statistical associations, perform regression analysis, and predict disease behaviors or treatment efficacies.
- **Indicator Functions:** They can function as binary indicators mapping out the presence or absence of a characteristic (e.g., assigning a value of 1 if a disease is present and 0 if it is absent) to facilitate complex mathematical and regression modeling.

**Types of Variables** Variables in biostatistics are broadly categorized based on their scale of measurement, magnitude, and the number of values they can assume. The major types include:

**1. Quantitative vs. Qualitative Variables**

- **Quantitative Variables:** These are variables that have a numerical magnitude and **can be measured directly**. They are usually measured on an interval or ratio scale and include metrics such as height, weight, body mass index (BMI), blood sugar level, pulse rate, and serum cholesterol.
- **Qualitative Variables:** These variables **cannot be measured directly and have no notion of magnitude** or size. They classify individuals by counting those who share a specific attribute or characteristic, using a nominal scale. Examples include ABO blood groups, gender, types of anemia, religious affiliation, and the simple presence or absence of a disease.

**2. Continuous vs. Discrete Variables**

- **Continuous Variables:** These are quantitative variables that **can take on a theoretically infinite number of possible values** from anywhere along a continuous spectrum or range. Because they allow for fractional measurements, there are several in-between values possible. Examples include body temperature, left ventricular mass, height, and blood pressure. Notably, many continuous variables in clinical research can only assume positive values because negative measurements (like negative weight or negative blood pressure) are scientifically impossible.
- **Discrete Variables:** These are variables that **can only take on a limited number of specific, separate values** with no in-between fractions possible. They are measurable or countable in whole numbers only. Examples include parity, the number of living children in a family, and heart rate (which is counted in discrete beats).

**3. Categorical Variables** Categorical variables **can take on only a few possible values** representing distinct groups. They are typically further classified into:

- **Ordered (Ordinal) Variables:** These categorical variables have responses that correspond to a **specific hierarchical scale or meaningful order**. For example, the severity of a disease like chronic kidney disease might be graded on a scale from 1 (mild) to 5 (most severe), or a cancer may be graded by TNM staging.
- **Nominal Variables:** These have **no ordered distinction or specific hierarchy** among the possible responses. Examples include marital status (never married, married, widowed, divorced), race, and country of birth.

**4. Binary (Dichotomous) vs. Polyotomous Variables**

- **Binary (Dichotomous) Variables:** These variables **can assume only two possible values**. Examples include biological sex (male/female), Rh blood group (positive/negative), or aspirin use (yes/no).
- **Polyotomous Variables:** These are variables that **can have more than two possible values**. Examples include ABO blood groups (A, B, AB, O) or different grades of obesity.

**Transformation of Variables** It is also highly relevant for data presentation that researchers often transform variables to suit their analytical needs. For the purpose of analysis, a **continuous variable can be transformed into an ordered categorical or binary variable**. For instance, Body Mass Index (BMI)—which is naturally a continuous variable—can be transformed into an ordered categorical variable by splitting it into clinically accepted responses such as "normal" (<25 kg/m²), "overweight" (25-30 kg/m²), and "obese" (>30 kg/m²). Similarly, continuous variables can be divided into equally sized categorical groups called quantiles (such as quartiles or quintiles) to facilitate clear data presentation and statistical risk assessment.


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
