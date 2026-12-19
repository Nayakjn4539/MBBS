---
status: exam
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 54
---

# Mortality data

### **Basis of Mortality Data**
Mortality data provides the fundamental starting point for most epidemiological studies. In many countries, it is relatively easy to obtain and reasonably accurate.

The foundation of mortality data relies entirely on the **Death Certificate**. To ensure national and international comparability, the WHO recommends a standardized system. 

**Structure of the International Death Certificate:**
1. **Part I:** Deals with the sequence of events leading to death.
   *   *(a) Immediate cause:* The disease or condition directly leading to death.
   *   *(b) Antecedent causes:* Intervening morbid conditions.
   *   *(c) Underlying cause:* The disease or injury that initiated the fatal train of events. This is the most crucial part and is often termed the *essence of the death certificate*.
2. **Part II:** Records any other significant associated diseases that contributed to the death but were not part of the direct sequence leading to it.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of events on a Death Certificate, from Underlying Cause -> Antecedent Cause -> Immediate Cause of Death

---

### **Uses of Mortality Data**
Mortality statistics are widely utilized for several critical public health and epidemiological purposes. 

> **Mnemonic to remember Uses:** <u>**T**he **P**resident **D**esigns **A**wesome **E**vents</u>
> *   **T** - Explaining **T**rends and differentials in overall mortality.
> *   **P** - Indicating **P**riorities for health action and allocation of resources.
> *   **D** - **D**esigning intervention programmes.
> *   **A** - **A**ssessment and monitoring of public health problems and programmes.
> *   **E** - Giving important clues for **E**pidemiological research.

---

### **Limitations of Mortality Data**
Despite their widespread use, mortality data have inherent drawbacks, especially in developing countries. 

> **Mnemonic to remember Limitations:** <u>**I** **L**ack **C**ommon **C**ense **D**iagnoses</u>
> *   **I** - **I**ncomplete reporting of deaths.
> *   **L** - **L**ack of accuracy (in recording age or exact cause of death, often due to inexperience or lack of diagnostic evidence) and **L**ack of uniformity across different regions.
> *   **C** - **C**hoosing a single cause of death (most countries tabulate only the underlying cause, losing valuable information about contributing risk factors).
> *   **C** - **C**hanging coding systems and shifting fashions in medical diagnosis.
> *   **D** - **D**iseases with low fatality (e.g., mental diseases, arthritis) make mortality statistics virtually useless for understanding their true burden.

---

### **Common Mortality Indicators (Rates and Ratios)**

Mortality data is expressed using various parameters to facilitate accurate community diagnosis and comparison. 

| Mortality Indicator | Formula | Significance / Use | Limitations |
| :--- | :--- | :--- | :--- |
| **Crude Death Rate (CDR)** | (Total deaths in a year / Estimated mid-year population) × 1000 | Simplest measure of mortality; provides a broad tool for assessing overall health improvement. | Lacks comparability between communities due to differences in age/sex composition. |
| **Specific Death Rate (SDR)** | (No. of deaths from a specific cause or in a specific group / Mid-year population of that group) × 1000 | Helps identify "at-risk" groups for targeted preventive action; throws light on disease etiology. | Requires highly accurate civil registration and medical certification. |
| **Case Fatality Rate (CFR)** | (Total deaths due to a specific disease / Total cases of the same disease) × 100 | Represents the *killing power* or *virulence* of a disease. | Time interval is not specified; useless for chronic diseases; varies across epidemics. |
| **Proportional Mortality Rate (PMR)** | (No. of deaths from a specific disease / Total deaths from all causes) × 100 | Simplest measure to estimate the burden of a disease; highly useful when population denominator data is unavailable. | Does not indicate the true risk of members of the population contracting or dying from the disease. |
| **Survival Rate** | (Total patients alive after a period, e.g., 5 years / Total patients diagnosed) × 100 | Used to describe prognosis in specific conditions (e.g., Cancer). | - |

---

### **Standardized (Adjusted) Mortality Rates**
Because the Crude Death Rate (CDR) is heavily confounded by the age and sex structure of different populations, rates must be standardized to allow for direct comparisons between different communities.

*   **Direct Standardization:** A "standard population" is chosen, and the age-specific death rates of the study population are applied to it to calculate expected deaths.
*   **Indirect Standardization (Standardized Mortality Ratio - SMR):** Used when age-specific rates of the study population are unavailable or unstable due to small numbers. It applies the death rates of the standard population to the age structure of the study group. 
    *   *SMR = (Observed Deaths / Expected Deaths) × 100*.

---

### **Clinical & Public Health Relevance**
*   **Case Fatality Rate (CFR)** is heavily utilized during outbreaks of acute infectious diseases (like Cholera or COVID-19) to assess the severity of the pathogen. 
*   **Proportional Mortality** guides public health policymakers on where to allocate funding. For instance, if 30% of all deaths are due to Coronary Heart Disease (CHD), it prompts national campaigns for lifestyle modification.
*   **Survival Rate** acts as the ultimate yardstick for assessing the effectiveness of new therapies in oncology and chronic disease management.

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
