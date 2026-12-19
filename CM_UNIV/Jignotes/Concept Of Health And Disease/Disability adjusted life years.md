---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 22
---
# Disability adjusted life years
**Definition:**
DALY is a comprehensive measure of overall disease burden, expressed as the total number of years lost due to ill-health, disability, or early/premature death. It is universally considered the **BEST measure of the burden of disease** #pg  in a defined population and the most effective metric for evaluating public health interventions.

**The Core Concept:**
*   **1 DALY = One year of healthy life lost**.
*   It successfully bridges the gap between mortality (death) and morbidity (illness/disability), measuring *both* simultaneously.

---

### <u>**Formula and Components**</u>

**DALY = YLL + YLD**

**1. YLL (Years of Life Lost to premature death):**
*   This represents the *mortality* component.
*   **Calculation:** Number of deaths at a specific age × Expected remaining years of life at that age.
*   *Note:* The expected remaining years are based on a global standard life expectancy. **Japanese life expectancy statistics** are utilized as the gold standard because Japan historically has the longest life expectancy.

**2. YLD (Years Lived with Disability):**
*   This represents the *morbidity* component.
*   **Calculation:** Number of incident cases due to injury/illness × Average duration of the disease × **Weighting factor**.
*   **Weighting Factor:** Reflects the severity of the disease on a specific scale ranging from **0 (perfect health)** to **1 (dead)**.

> [!warning] Diagram Alert
> Flowchart breaking down DALY into two branches: YLL (Mortality) and YLD (Morbidity/Disability), combining at the bottom to form the Total Burden of Disease (DALY)

---

### **Key Epidemiological Features**

*   **Social Weighting:** The calculation of DALY often involves "social weighting," meaning the value of each year of life depends on the individual's age. Years lived as a young, productive adult are valued more highly than years spent as a young child or an elderly person, reflecting society's return on investment and productivity.
*   **Global Standard:** Originally developed by Harvard University for the World Bank in 1990, the metric was widely adopted by the WHO in the year 2000 for international comparisons.
*   **Mortality vs. Disability Contribution:** Globally, and especially in developing nations like India, premature mortality (YLL) contributes much more heavily to the total DALY lost than disability (YLD). 

---

### Clinical and Public Health Relevance

*   **Revealing the "Hidden" Burden:** DALY famously highlighted the massive, previously ignored burden of psychiatric and neurological conditions (e.g., depression). These conditions account for roughly 28% of all years lived with disability (YLD) but cause only about 1% of deaths—meaning mortality rates alone severely underestimate their impact. Among all diseases, **depression is responsible for the highest DALYs lost** in the disability category.
*   **Cost-Effectiveness Analysis:** Public health managers use DALY to allocate scarce resources. The goal is to select interventions that achieve the *maximum reduction in DALYs lost at the minimal cost*. For example, the World Bank recommends prioritizing highly cost-effective packages (like TB control, family planning, and immunization) that cost less than $50 per DALY gained.

---

### Mnemonic to Remember DALY

To easily recall the components and purpose of DALY, remember: **DALY** measures **D**eath **A**nd **L**ongstanding **Y**llnesses!
*   **D**eath = YLL (Years of Life Lost)
*   **A**nd 
*   **L**ongstanding **Y**llness = YLD (Years Lived with Disability)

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
