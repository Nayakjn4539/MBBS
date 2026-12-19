---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 91
---

# Define attributable risk

### **Attributable Risk (AR)**

**Attributable Risk (AR)**, also referred to as *Risk Difference*, *Excess Risk*, or *Absolute Risk*, is defined as the difference in the incidence rates of a disease (or death) between an exposed group and a non-exposed group. 

It measures the quantity of additional disease outcomes among the exposed cohort that can be specifically attributed to that exposure.

#### **Formulas for Calculation**
It can be calculated and expressed in two main ways:

**1. Absolute Attributable Risk (Risk Difference)**
This gives the exact excess rate of the disease in the exposed group.
> **AR = Incidence (Exposed) - Incidence (Non-Exposed)**

**2. Attributable Risk Percent (AR % or Attributable Proportion)**
This expresses the attributable risk as a percentage and is the most commonly used format in epidemiology.
> **AR % =** $\frac{\text{Incidence (Exposed) - Incidence (Non-Exposed)}}{\text{Incidence (Exposed)}} \times 100$

***

#### **Interpretation and Significance**
* **Measures Public Health Impact:** While Relative Risk (RR) measures the *strength* of an association, Attributable Risk indicates the *extent* to which the disease under study can be attributed to the exposure. 
* **Estimates Preventable Disease:** It estimates the exact amount of disease that might be eliminated if the risk factor under study could be controlled, removed, or never existed. 
* **Guides Health Action:** Because it reflects the potential impact of an intervention, AR is a highly useful tool for health administrators in assessing priorities for public health action and allocating resources.

> **Clinical Relevance:** 
> If a cohort study reveals that the incidence of lung cancer among smokers is 10 per 1000 and among non-smokers is 1 per 1000, the AR% is $\frac{10 - 1}{10} \times 100 = 90\%$. 
> *Interpretation:* This implies that **90%** of lung cancer cases *among the smokers* are specifically due to smoking. Clinically, it means that if this population stopped smoking, 90% of their lung cancer cases could be completely avoided. 

***

#### **Comparison Table: Attributable Risk vs. Relative Risk**

| **Feature** | **Attributable Risk (AR)** | **Relative Risk (RR)** |
| :--- | :--- | :--- |
| **Synonyms** | Risk Difference, Excess Risk, Absolute Risk | Risk Ratio |
| **Calculation** | $\text{I(exposed)} - \text{I(non-exposed)}$ | $\frac{\text{I(exposed)}}{\text{I(non-exposed)}}$ |
| **What it measures** | Measures the **public health impact** of an exposure | Measures the **strength of association** between exposure and disease |
| **Utility** | Best for **health administrators/planners** to prioritize preventive programs | Best for **clinicians/etiological researchers** to establish disease causes |
| **Indicates** | How much disease can be *prevented* if the exposure is removed | How many *times higher* the risk is for exposed vs. non-exposed |

***

#### **Memory Aids**
* **Mnemonic:** "**A**ttributable **R**isk evaluates **A**ctual **R**eduction." (It tells you the *Actual Reduction* in disease burden you will see if you eliminate the risk factor).
* **Mnemonic:** "**AR** = **A**lways **R**emember to **Subtract**" (Unlike Relative Risk, which uses division, AR uses subtraction to find the difference).

***
> [!warning] Diagram Alert
> A bar chart comparing the incidence of a disease in an exposed group versus an unexposed group. A distinct bracket should highlight the difference in height between the two bars, explicitly labeled as "Attributable Risk (Excess Risk due to exposure)"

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
