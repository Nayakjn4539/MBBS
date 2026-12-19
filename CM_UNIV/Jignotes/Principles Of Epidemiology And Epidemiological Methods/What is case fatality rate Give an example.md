---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 94
---

# What is case fatality rate Give an example

### **Case Fatality Rate (CFR)**

**Case Fatality Rate (CFR)** is a crucial epidemiological metric that measures the risk of persons dying from a certain disease within a given time period. Simply put, it is the ratio of deaths to cases and acts as the primary indicator of the **_killing power_** of a disease. CFR is intrinsically linked to the *virulence* of the infectious organism.

#### **Formula for Calculation**
Because the numerator is a part of the denominator, CFR is mathematically a **proportion** and is always expressed as a percentage (%). 

**CFR** = (<u>Total number of deaths due to a particular disease</u> / <u>Total number of cases due to the same disease</u>) × 100

#### **Key Characteristics**
1. **Links Morbidity to Mortality:** It bridges the gap between how many people get sick (morbidity) and how many die (mortality) from a specific condition.
2. **Complement to Survival Rate:** CFR is the exact mathematical complement of the Survival Rate. 
   * *Formula:* CFR = 1 – Survival Rate.

#### **Limitations of CFR**
While highly useful, CFR has three major limitations in epidemiological studies:
1. **Time Interval is Unspecified:** The exact time period over which the deaths occur is often not strictly defined.
2. **Poor Fit for Chronic Diseases:** Because the period from onset to death is long and highly variable in chronic diseases, CFR is really only useful for **acute infectious diseases** (e.g., food poisoning, cholera, measles).
3. **Epidemic Variability:** The CFR for the exact same disease can fluctuate widely across different epidemics. This happens due to shifting interactions in the epidemiological triad—specifically changes in agent (e.g., mutation), host (e.g., nutritional status), and environmental factors.

---

### **Examples of Case Fatality Rates**

Here is a quick look at the CFR of various high-yield public health diseases:

| Disease | Case Fatality Rate (CFR) |
| :--- | :--- |
| **Rabies** | 100% |
| **Yellow fever** | 80% |
| **Japanese encephalitis** | 30 – 35% (median 35%) |
| **Diphtheria** | 5 – 10% |
| **Chicken pox** | < 1% |

*[Data references: 1016, 1207, 535]*

---

### **Mnemonic to Remember CFR**

To easily remember the core concepts of the Case Fatality Rate, remember that a high CFR means the disease is like a vampire: **"<u>Vampires</u> <u>K</u>ill <u>A</u>ll <u>C</u>ats"**

*   **<u>V</u>** - Indicates **Virulence** of the organism
*   **<u>K</u>** - Measures the **Killing power** of a disease
*   **<u>A</u>** - Best utilized for **Acute** infectious diseases
*   **<u>C</u>** - **Complement** of the Survival rate

---

### **Clinical Relevance & Application**
Monitoring the CFR is vital for evaluating the efficacy of clinical treatments and public health interventions. 
* *Example:* In untreated cases of severe cholera, the case fatality rate can soar to 30% to 40%, or even up to 80% in extreme epidemics. However, with early diagnosis, prompt administration of Oral Rehydration Solution (ORS), and effective fluid and electrolyte management, the CFR dramatically plummets to less than 1%. Therefore, a rapidly declining CFR in the middle of a cholera outbreak serves as the ultimate proof that the local healthcare management strategy is working successfully.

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
