---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 96
---

# Differences between relative risk and attributable risk

### **Definitions and Formulas**

**1. Relative Risk (RR)**
*   <u>**Definition:**</u> It is the **ratio** of the incidence of the disease (or death) among the exposed to the incidence among the non-exposed. It is also known as the *Risk Ratio*.
*   <u>**Formula:**</u> $\frac{\text{Incidence among exposed}}{\text{Incidence among non-exposed}}$.
*   <u>**What it measures:**</u> It is a direct measure (or index) of the *"strength"* of the association between a suspected cause and effect.
*   <u>**Interpretation:**</u> A relative risk of 1 indicates no association. An RR > 1 suggests a positive association. For example, an RR of 10 means the exposed group is 10 times more likely to develop the disease compared to the unexposed group.

**2. Attributable Risk (AR)**
*   <u>**Definition:**</u> It is the **difference** in incidence rates of disease (or death) between an exposed group and a non-exposed group. It is also known as *Risk Difference* or *Absolute Risk Reduction*.
*   <u>**Formula:**</u> (Incidence among exposed) – (Incidence among non-exposed). 
It is very frequently expressed as a **percentage** using the formula: 
$\frac{\text{Incidence among exposed} - \text{Incidence among non-exposed}}{\text{Incidence among exposed}} \times 100$.
*   <u>**What it measures:**</u> It indicates to what extent the disease under study can be specifically attributed to the exposure.
*   <u>**Interpretation:**</u> It suggests the exact amount of disease that might be successfully eliminated if the specific risk factor could be controlled or removed entirely.

---

### **Key Differences Between RR and AR**

| **Feature** | **Relative Risk (RR)** | **Attributable Risk (AR)** |
| :--- | :--- | :--- |
| **Basic Concept** | **Ratio** of incidences ($I_{exp} / I_{non-exp}$) | **Difference** of incidences ($I_{exp} - I_{non-exp}$) |
| **Also known as** | Risk Ratio | Risk Difference, Absolute Risk Reduction |
| **Primary Utility** | Measures the **strength of association** | Measures the **excess risk** or potential impact |
| **Units** | No units (it is a pure mathematical ratio) | Same units as incidence values, or expressed as a percentage |
| **Target Audience** | Highly useful for **clinicians** in etiological inquiries | Highly useful for **public health administrators / epidemiologists** |
| **Significance** | High RR means strong causality (e.g., Smoking strongly causes lung cancer) | High AR means maximum disease reduction is possible by community intervention |

---

### **Clinical & Public Health Relevance**
*   **Relative Risk (Clinical utility):** RR is essential in determining etiology and guiding individual patient counseling. For example, if epidemiological studies show that the relative risk of cardiovascular complications in older women taking oral contraceptives is remarkably high, a clinician will use this information to advise an individual patient against using this method of contraception.
*   **Attributable Risk (Public Health utility):** AR gives a much better idea of the broad impact a successful preventive program might achieve than RR does. For example, smoking is attributable to roughly 90-92% of lung cancer cases. A health administrator uses AR to justify funding anti-smoking campaigns because eliminating the smoking habit will wipe out a massive proportion of the community's lung cancer burden.

---

### **Mnemonic to Remember**
> **RR** is for the **R**esearcher & **R**outine clinician (Measures **R**eal strength of a disease tie).
> **AR** is for the **A**dministrator (Measures the **A**mount of disease we can wipe out).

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
