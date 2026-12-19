---
status: Done
tags: []
subject:
topic:
up: 189.1
Date: 2026-04-28
Time: 21:55
video link:
---
# Scales
In biostatistics, scales of measurement (also called levels of measurement) represent the systems of assigning numbers or labels to events, subjects, or variables. They are used to categorize, rank, or quantify data so that it can be accurately processed, tabulated, and analyzed mathematically or graphically. 

The type of scale utilized determines how the data functions, the kinds of arithmetic operations that are permissible, and the specific statistical tests that can be reliably applied to evaluate it. 

Measurement scales are broadly classified into **categorical scales** (for qualitative data) and **dimensional/metric scales** (for quantitative data). There are four primary scales of measurement: Nominal, Ordinal, Interval, and Ratio.

### **1. Nominal Scale**
The nominal scale is a categorical scale and is the least powerful among all measurement scales.
*   **What it is:** The term "nominal" is based on "NOM" (names), meaning it involves a system of dividing data into qualitative categories that have no specific logical order or hierarchy. 
*   **How it functions:** It functions by assigning numbers or labels to events purely to identify them. Data measured on a nominal scale can be grouped into discrete, mutually exclusive categories, but the categories cannot be ranked. Arithmetic functions are restricted to basic counting ($>$ or $<$) operations.
*   **What it is used for:** It is used to record qualitative variables such as gender (male/female), residence (urban/rural), sides (right/left), binary or dichotomous data (yes/no, $0/1$), race, religion, ABO blood groups, and types of anemia or malignancies.
*   **Permissible Statistics:** Among the measures of central tendency, only the **mode** (most frequent value) can be applied to nominal data. The Chi-square ($\chi^2$) test is the most common test of statistical significance utilized for data on this scale.

### **2. Ordinal Scale**
The ordinal scale is the lowest level among the ordered scales (ordinal $<$ interval $<$ ratio).
*   **What it is:** Based on "ORD" (order), this is a categorical scale that places qualitative events into a meaningful sequence or graded categories.
*   **How it functions:** It permits the ranking of items from highest to lowest (or vice versa). However, no attempt is made to measure the exact size of the interval between the ranks. For instance, the difference in severity between a first and second grade of a disease is not necessarily mathematically identical to the difference between a second and third grade. 
*   **What it is used for:** It is used to grade variables like the severity of a disease (e.g., Acute Respiratory Infection classified as no pneumonia, pneumonia, severe pneumonia, and very severe disease), TNM staging for cancers, and social classes. 
*   **Permissible Statistics:** The **median** and **percentiles** are the appropriate measures to use for ordinal data. 

### **3. Interval Scale**
The interval scale is a metric scale that handles quantitative, continuous data.
*   **What it is:** This scale has all the properties of an ordinal scale (meaningful order) but adds the property of having meaningful, measurable intervals between data points.
*   **How it functions:** The distance between any two data points can be precisely measured. However, the interval scale lacks an absolute zero point; any zero assigned to this scale is purely arbitrary. Because of this, it permits addition and subtraction ($+$ or $-$), but you cannot establish meaningful ratios (i.e., you cannot use $\times$ or $\div$).
*   **What it is used for:** The Celsius ($^\circ$C) and Fahrenheit ($^\circ$F) temperature scales are classic examples. On the Celsius scale, the difference between $100^\circ$C and $90^\circ$C is identical to the difference between $60^\circ$C and $50^\circ$C. However, because $0^\circ$C represents the freezing point of water and not the complete absence of heat, $100^\circ$C is not literally "twice as hot" as $50^\circ$C. Another example is the Intelligence Quotient (IQ), where an IQ of zero does not represent a complete lack of intelligence.
*   **Permissible Statistics:** The **mean** is the appropriate measure of central tendency. Statistical tests and measures like Standard Deviation (SD), Correlation, Regression, and ANOVA can be applied.

### **4. Ratio Scale**
The ratio scale is a metric scale and represents the highest and most powerful level of measurement.
*   **What it is:** It possesses all the characteristics of an interval scale but includes an **absolute zero** point, indicating the complete absence of the quantity being measured.
*   **How it functions:** Because an absolute zero exists, meaningful ratios can be calculated from this data. Along with addition and subtraction, permissible arithmetic includes multiplication ($\times$) and division ($\div$).
*   **What it is used for:** It is used for strictly quantitative parameters such as weight (in grams or pounds), height, length of time (seconds/days), blood pressure (mm Hg), serum cholesterol, blood glucose, hemoglobin levels, and pulse rate. A zero pulse rate indicates a complete lack of a pulse, making it mathematically correct to state that a pulse rate of 120 is exactly twice as fast as a pulse rate of 60. The Kelvin (K) scale is the only temperature scale that qualifies as a ratio scale because $0$ K is absolute zero.
*   **Permissible Statistics:** In addition to all the statistics allowed for interval scales, ratio scale data can be summarized using the **geometric mean** and **harmonic mean**, and evaluated using the **coefficient of variation**. 

### **Other Specialized Scales of Measurement**
In addition to the standard four scales, surveys and psychological variables use specialized continuum scales:
*   **Likert Scale (Summative Scale):** A type of ordinal scale used extensively to quantify subjective attitudes and behavior. Responses are graded along a bipolar continuum, commonly capturing agreement or disagreement (e.g., Strongly agree, Agree, Neutral, Disagree, Strongly disagree). Likert scales generally offer 3, 5, or 7 response options. The central tendency of Likert responses is summarized using the **median** or **mode** (never the mean), dispersion is calculated by the range, and they must be analyzed using non-parametric statistical tests.
*   **Visual Analog Scale (VAS):** A scale used to measure characteristics that range across a continuous spectrum that cannot be directly measured (such as a patient's pain intensity). It functions as a horizontal line, usually 100 mm (10 cm) long, with specific word descriptors at each end. The score is calculated by measuring the exact millimeters from the start of the line to where the patient marked.
*   **Guttman Scale (Cumulative Scale):** A scale consisting of a one-dimensional set of statements arranged in increasing intensity. A respondent is asked to agree or disagree with items that rank from the least extreme to the most extreme position.
*   **Adjectival Scale:** A linguistic scale that orders a set of words belonging to the same grammatical category by their semantic strength or degree of intensity (e.g., lukewarm, warm, hot).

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
