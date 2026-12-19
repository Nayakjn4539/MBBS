---
status: pending
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 34.1
Date: 2026-07-28
Time: 10:59
video link:
---
# Screening of Diagnostic Tests
### 1. Contingency Table ($2 \times 2$ Table)

The evaluation of any screening or diagnostic test is based on comparing its results against a definitive "gold standard" diagnosis. This comparison is standardly structured into a $2 \times 2$ contingency table.

By epidemiological convention, the **true disease status** (Present/Absent) is always placed in the top columns, and the **screening test results** (Positive/Negative) are always placed in the left-hand rows.

|Test Result|Disease Present (Cases)|Disease Absent (Healthy)|Total|
|:--|:--|:--|:--|
|**Positive**|True Positive (TP, a)|False Positive (FP, b)|a + b|
|**Negative**|False Negative (FN, c)|True Negative (TN, d)|c + d|
|**Total**|a + c (Total Diseased, D+)|b + d (Total Healthy, D-)|a + b + c + d|

- **True Positive (TP):** Diseased individuals who are correctly identified as positive by the test.
- **False Positive (FP):** Healthy individuals who are erroneously classified as positive by the test.
- **False Negative (FN):** Diseased individuals who are erroneously classified as negative by the test.
- **True Negative (TN):** Healthy individuals who are correctly identified as negative by the test.

### 2. False Positive Error Rate (FPER)

The False Positive Error Rate calculates the probability of a healthy person erroneously testing positive for the disease. It essentially reflects the proportion of non-diseased individuals incorrectly alarmed by the test result.

**Formula:** $$ FPER = \frac{\text{FP}}{\text{FP} + \text{TN}} = \frac{\text{FP}}{D^{-} \text{ (actual negatives)}} $$
- The FPER is mathematically equivalent to $1 - \text{Specificity}$.
- In terms of statistical hypothesis testing, the FPER corresponds to the **Type I error** ($\alpha$ error), which occurs when a true null hypothesis (the assumption that there is no disease) is incorrectly rejected.

### 3. False Negative Error Rate (FNER)

The False Negative Error Rate describes the probability of a diseased person erroneously testing negative for the disease. It reflects the proportion of individuals who actually have the disease but are entirely missed by the screening tool.

**Formula:** $$ FNER = \frac{\text{FN}}{\text{TP} + \text{FN}} = \frac{\text{FN}}{D^{+} \text{ (actual positive)}} $$

- The FNER is mathematically equivalent to $1 - \text{Sensitivity}$.
- In hypothesis testing, the FNER corresponds to the **Type II error** ($\beta$ error), which occurs when a false null hypothesis is incorrectly accepted (failing to detect the disease that is actually present).

### 4. Seriousness of Error
When evaluating screening parameters, deciding whether a False Positive or a False Negative is the more serious error depends entirely on the clinical context and natural history of the condition being tested:
- **False Negatives (Missed Cases):** This is generally considered a highly serious error in primary screening—especially for lethal but treatable diseases (e.g., cancers, HIV). A false negative gives the patient "false reassurance," leading to delayed diagnosis, lack of timely intervention, and potentially fatal outcomes. Therefore, minimizing the FNER is the absolute primary goal when casting a wide net in public health screenings.
- **False Positives (False Alarms):** This error tells a healthy person they are sick, leading to unnecessary psychological stress, severe anxiety, and expensive, invasive follow-up diagnostic procedures (e.g., unnecessary biopsies). While typically less immediately life-threatening than a missed case, false positives heavily burden the healthcare system and harm healthy individuals. Confirmatory diagnostic tests prioritize minimizing the FPER.

### 5. Requirements for Tests
Because screening and diagnostic tests serve different clinical purposes, their statistical requirements and required test characteristics differ significantly:
**Screening Tests:** The objective of a screening test is to catch as many potential cases as possible in an apparently healthy population.
- **Requirements:** A good screening test must possess very high **Sensitivity** (to minimize False Negatives) and a high **Negative Predictive Value (NPV)**.
- **Rule of Thumb:** Highly sensitive tests are utilized to **rule out** disease (often remembered by the mnemonic **SN-OUT**). If a highly sensitive test is negative, you can confidently rule out the condition.

**Diagnostic (Confirmatory) Tests:** The primary goal of a diagnostic test is to establish the absolute presence of a disease, applied either to symptomatic individuals or to those who have already screened positive.
- **Requirements:** A good diagnostic test must possess very high **Specificity** (to minimize False Positives) and a high **Positive Predictive Value (PPV)**.
- **Rule of Thumb:** Highly specific tests are utilized to **rule in** disease (often remembered by the mnemonic **SP-IN**). If a highly specific test is positive, you can confidently rule in the diagnosis and begin targeted treatment.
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
