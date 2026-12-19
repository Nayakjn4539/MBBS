---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 47
---

# Discuss in detail about relative risk and attributable risk

### <u>Relative Risk (RR) vs. Attributable Risk (AR)</u>

In analytical epidemiology, especially in *cohort studies*, measuring the extent of disease risk is crucial for understanding disease etiology and planning public health interventions. The two fundamental measures used to estimate this risk are **Relative Risk (RR)** and **Attributable Risk (AR)**. 

> [!warning] Diagram Alert
> A 2x2 contingency table demonstrating the calculation framework for incidence rates in exposed and non-exposed groups to derive Relative Risk and Attributable Risk

#### 1. Relative Risk (RR) / Risk Ratio
**Definition:** 
Relative Risk is the ratio of the incidence of the disease (or death) among the exposed group to the incidence among the non-exposed group. It is essentially a measure of the likelihood of developing the disease in the exposed group relative to the unexposed group.

**Formula:**
*Relative Risk (RR) = Incidence of disease among exposed / Incidence of disease among non-exposed*.

**Interpretation of RR Values:**
1. **RR = 1.0**: *No association*. The risk of disease is identical in both the exposed and non-exposed groups.
2. **RR > 1.0**: *Positive association*. The exposure increases the risk of the disease (e.g., RR of 2 means the exposed are twice as likely to develop the disease).
3. **RR < 1.0**: *Negative association*. The exposure reduces the incidence of the disease, indicating a *protective factor* (e.g., Vitamin A intake preventing epithelial cancers).

**Significance:**
* **Strength of Association:** It is a direct index of the <u>strength</u> of the association between a suspected cause and effect. 
* **Etiological Role:** The larger the RR, the stronger the association, making it incredibly important for *etiological inquiries* to establish causal relationships.

#### 2. Attributable Risk (AR) / Risk Difference
**Definition:** 
Attributable Risk (often expressed as *Attributable Risk Percent*) is the difference in incidence rates of disease between an exposed group and a non-exposed group, expressed as a percentage of the incidence among the exposed. It is also known as Absolute Risk Reduction or Risk Difference.

**Formula:**
*Attributable Risk (AR) = [ (Incidence among exposed - Incidence among non-exposed) / Incidence among exposed ] × 100*.

**Interpretation:**
* It indicates the specific *extent* or *proportion* of the disease under study that can be directly attributed to the exposure. 

**Significance:**
* **Public Health Impact:** It predicts the expected reduction in disease if the exposure could be removed (or never existed). 
* **Prioritizing Health Action:** It provides a better idea of the impact a successful preventive or public health program might have in eliminating the problem.

---

### <u>Comparison Table: Relative Risk vs. Attributable Risk</u>

| Feature | Relative Risk (RR) | Attributable Risk (AR) |
| :--- | :--- | :--- |
| **Synonym** | Risk Ratio | Risk Difference / Absolute Risk Reduction |
| **Core Function** | Measures the *strength* of an association | Measures the *excess risk* due to an exposure |
| **Primary Utility** | Essential for **Etiological** inquiries (finding the cause) | Essential for **Public Health** planning (measuring impact) |
| **Calculation Method** | Derived by *Dividing* incidences | Derived by *Subtracting* incidences |

---

### <u>Mnemonics to Remember</u>

To easily recall the difference in their application, remember:
* **"RR is for <u>R</u>esearchers, AR is for <u>A</u>dministrators!"** 
  *(Researchers seek the strength of the cause, while health administrators want to know how much disease they can prevent).*
* **"<u>R</u>elative <u>R</u>isk <u>R</u>eveals the <u>R</u>oot (etiology), <u>A</u>ttributable <u>R</u>isk <u>A</u>ssesses the <u>A</u>ction (public health impact)."**

---

### <u>Clinical Relevance</u>
Consider a cohort study investigating the association between **cigarette smoking and lung cancer**. 
* If the study finds an **RR of 10**, it implies that smokers are 10 times more at risk of developing lung cancer than non-smokers. This proves a very *strong etiological link*.
* If the same study calculates an **AR of 90%**, it means that 90% of the lung cancer cases *among the smokers* are specifically due to their smoking habit. Clinically and epidemiologically, this suggests that if the risk factor (smoking) were completely eliminated, 90% of lung cancer cases in that specific group could be successfully prevented.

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
