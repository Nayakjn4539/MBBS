---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 84
---

# Define Relative risk

### **Relative Risk (RR) / Risk Ratio**

**Definition**
Relative risk (RR), also commonly referred to as the risk ratio, is defined as the ratio of the incidence of a disease (or death) among individuals exposed to a specific risk factor compared to the incidence of the disease among those who are non-exposed. 

**Formula**
The mathematical calculation for Relative Risk is:
**Relative Risk (RR)** = _Incidence of disease among exposed_ / _Incidence of disease among non-exposed_.

> [!warning] Diagram Alert
> 2x2 Contingency table depicting Exposure Status (rows) vs. Disease Status (columns) to illustrate the calculation of incidence rates for Relative Risk

**Key Epidemiological Features**
*   **Primary Study Design:** The relative risk can be *exactly* determined only from a **Cohort Study**. (In a case-control study, we calculate the Odds Ratio, which serves as a cross-product *estimate* of the relative risk).
*   **Core Significance:** It is a direct measure or index of the **"strength" of the association** between a suspected cause (exposure) and an effect (disease). The larger the RR, the stronger the causal association between the suspected factor and the disease.
*   **Utility Focus:** RR is of paramount importance to the *clinician* for patient care, etiology understanding, and counseling, whereas Attributable Risk (AR) and Population Attributable Risk (PAR) are of greater importance to public health program managers and epidemiologists.

**Interpretation of Relative Risk**
The resulting value of the calculation provides direct insight into the nature of the exposure. 

| **Relative Risk (RR) Value** | **Epidemiological Interpretation** | **Type of Association** | **Classic Example** |
| :--- | :--- | :--- | :--- |
| **RR = 1** | Incidence in exposed = Incidence in non-exposed. The chances of disease development are identical in both groups. | **No Association** | Smoking and HIV/AIDS. |
| **RR > 1** | Incidence in exposed > Incidence in non-exposed. The exposure is causative and increases the likelihood of disease. | **Positive Association** | Smoking and Lung Cancer. |
| **RR < 1** | Incidence in exposed < Incidence in non-exposed. The exposure actually reduces the likelihood of the disease. | **Negative (Protective) Association** | Vitamin-A intake and Epithelial cancers. |

*Note on magnitude:* An RR of 2.0 indicates that the incidence rate of the disease is 2 times higher in the exposed group (representing a 100% increase in risk). An RR of 0.25 indicates a 75% reduction in the incidence rate among exposed individuals. 

**Clinical Relevance**
In daily clinical practice, relative risk is the backbone of patient counseling regarding risk factor modification. For example, if a physician knows that the relative risk of lung cancer in smokers is 10, they can effectively communicate to the patient that their current habit puts them at a 10-fold greater risk of developing the malignancy compared to a non-smoker. This quantitative clarity drives evidence-based behavioral interventions. 

**Mnemonic for RR Interpretation**
**"Greater than 1, the disease has begun; Equal to 1, no harm done; Less than 1, protection won!"**
*   **RR > 1:** *Risky* (Disease has begun)
*   **RR = 1:** *Redundant* (No harm done)
*   **RR < 1:** *Rewarding* (Protection won)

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
