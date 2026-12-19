---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 42
---

# Relative risk

# **Relative Risk (RR)**

**Relative risk (RR)**, also known as the **risk ratio**, is a fundamental epidemiological measure that compares the risk of a health-related event (such as a disease or death) between two groups: those exposed to a suspected risk factor and those not exposed. 

### **Formula and Calculation**
It is the ratio of the incidence of the disease among exposed individuals to the incidence among non-exposed individuals.

**RR = Incidence of disease among exposed / Incidence of disease among non-exposed**,

**Calculation using a 2x2 Contingency Table:**

| Exposure Status | Disease Present | Disease Absent | Total |
| :--- | :--- | :--- | :--- |
| **Exposed** | a | b | a+b |
| **Non-exposed** | c | d | c+d |

1. **Incidence among exposed** = a / (a+b)
2. **Incidence among non-exposed** = c / (c+d)
3. **Relative Risk (RR)** = [a / (a+b)] / [c / (c+d)]

> [!warning] Diagram Alert
> Flowchart demonstrating a Cohort Study design, showing an exposed group and an unexposed group branching out into "Disease" and "No Disease", culminating in the incidence calculation for Relative Risk.

### **Study Design Application**
*   Relative risk can **only** be calculated directly from a **Cohort Study** (prospective or retrospective).
*   It *cannot* be calculated directly from a typical Case-Control study because there is no appropriate denominator (population at risk) to calculate true incidence rates. 
*   In Case-Control studies, an estimate of relative risk is calculated, which is known as the **Odds Ratio (OR) or Cross-Product Ratio**. 

### **Interpretation of Relative Risk Values**
The value of RR helps determine both the presence and the direction of an association:

| RR Value | Interpretation | Association Type | Classic Example |
| :--- | :--- | :--- | :--- |
| **RR = 1** | Incidence in exposed = Incidence in non-exposed. The risk is identical in both groups. | **No Association** | Smoking and HIV/AIDS |
| **RR > 1** | Incidence in exposed > Incidence in non-exposed. Exposure increases the chances of disease development. | **Positive Association** (Causative/Risk factor) | Smoking and Lung Cancer |
| **RR < 1** | Incidence in exposed < Incidence in non-exposed. Exposure decreases the chances of disease development. | **Negative Association** (Protective factor) | Vitamin-A intake and Epithelial cancers |

*Example:* An RR of 2 means the incidence rate is 2 times higher in the exposed group, representing a 100% increase in risk. An RR of 0.25 indicates a 75% reduction in the incidence rate among exposed individuals.

### **Clinical Relevance and Importance**
*   **Measure of Etiological Strength:** RR is a direct measure (or index) of the *"strength"* of the association between a suspected cause and an effect. The larger the relative risk, the stronger the association. 
*   **Clinical vs. Public Health Focus:** While Relative Risk (RR) is extremely important for a clinician exploring etiology and causation, it does not reflect the total public health impact. To measure how much disease can actually be prevented in a community by eliminating a risk factor, epidemiologists rely on **Attributable Risk (AR)** and **Population Attributable Risk (PAR)**. 

### **Useful Mnemonic**
To easily remember the study design and interpretation for Relative Risk, remember **"C-R-R-O-C"** (Pronounced *Croc*):
*   **C**ohort studies calculate...
*   **R**elative 
*   **R**isk
*   **O**dds ratio belongs to...
*   **C**ase-control!

*(Or a funny way to recall what RR values mean: **RR = Really Risky?** If it’s >1, your habits are Really Risky. If it’s <1, your habits are Radically Robust!)*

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
