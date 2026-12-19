---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 113
---

# Define specificity. Give examples of conditions where a

### **Specificity in Screening**

**Definition**
<u>Specificity</u> is the ability of a screening or diagnostic test to correctly identify those who **do not** have the disease. In epidemiological terms, it is the proportion of healthy individuals who show a **"True Negative"** result. 

For example, a test with 90% specificity means that 90% of non-diseased individuals will be correctly diagnosed as negative, while the remaining 10% will be wrongly classified as diseased (False Positives). 

> [!warning] Diagram Alert
> 2x2 contingency table for screening test evaluation showing True Positives, False Positives, False Negatives, and True Negatives

**Formula for Specificity**

| Screening Test Results | Diseased | Not Diseased (Healthy) | Total |
| :--- | :--- | :--- | :--- |
| **Positive** | True Positive (a) | False Positive (b) | a + b |
| **Negative** | False Negative (c) | True Negative (d) | c + d |
| **Total** | a + c | b + d | a + b + c + d |

* **Specificity** = $\frac{\text{True Negatives (d)}}{\text{True Negatives (d)} + \text{False Positives (b)}} \times 100$

---

### **Mnemonics**
* **SP-IN:** **SP**ecificity – if a highly specific test is positive, it **IN**dicates (Rules **IN**) the disease. 
* **S**uper **P**icky **T**ests **N**ever **F**ail **P**eople: **Sp**ecificity = **T**rue **N**egative / (**F**alse **P**ositive + True Negative). 

---

### **Clinical Relevance & Application**
A highly specific test is preferred when the goal is to minimize **False Positives**. False positives are dangerous because they burden the diagnostic facilities, cause immense psychological anxiety, and subject perfectly healthy individuals to unnecessary, invasive, and expensive diagnostic work-ups.

---

### **Examples of Conditions Where a Test with High Specificity is Chosen**

**1. Confirmatory Testing for Severe/Stigmatizing Diseases (e.g., HIV/AIDS)**
* When testing for HIV, a highly sensitive screening test (like ELISA) is used first to ensure no cases are missed. However, to prevent the devastating psychological and social impact of falsely diagnosing a healthy person with HIV, all positive results *must* be followed by a highly specific confirmatory test (like the **Western Blot** test). The Western blot's extremely high specificity weeds out the false positives.

**2. Low Prevalence Diseases in the General Population**
* When screening a population that has a very low inherent prevalence of a disease (e.g., 1% prevalence of breast cancer in young, asymptomatic women), the specificity of the test must be *extremely high* to prevent a massive influx of false-positive results. Even a 95% specific test in a 10,000-person cohort with 1% disease prevalence will yield 495 false positives, leading to hundreds of unnecessary, invasive biopsies. 

**3. Prevalent Diseases Where Early Treatment Does Not Drastically Alter Immediate Outcomes (e.g., Diabetes Mellitus)**
* For prevalent diseases like diabetes, false-positives should be strictly limited. If specificity is low, the health care system will be completely overburdened by the diagnostic demands of confirming the disease in a massive number of false-positive individuals. 

**4. When Subsequent Diagnostic Tests are Highly Invasive, Risky, or Expensive**
* If a positive screening test mandates a dangerous follow-up procedure (like a brain biopsy, exploratory laparotomy, or heavy radiation exposure), a highly specific test is chosen to ensure that only those who genuinely likely have the disease are put at risk.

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
