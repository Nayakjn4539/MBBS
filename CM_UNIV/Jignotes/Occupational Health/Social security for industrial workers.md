---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 538
---

# **Social Security for Industrial Workers**

### **Definition & Concept**
**Social security** is defined as the *"security that society furnishes through appropriate organization, against certain risks to which its members are exposed."* 

For an industrial worker, these occupational and life risks primarily include sickness, invalidity, maternity, old age, and death. Social security is a fundamental aspect of occupational health aimed at alleviating economic, physical, and social ruin. 

### **Approaches to Social Security**
| Approach | Description |
| :--- | :--- |
| **Social Insurance** | *Contributory* benefit extended to individuals as a matter of right (e.g., Employees' State Insurance Scheme). |
| **Social Assistance** | *Non-contributory* benefit extended entirely free to vulnerable or marginalized groups. |

---

### **Key Legislations in India**
The state protection to factory workers in India for social security is primarily contained in the following four legislations:

1. **Workmen’s Compensation Act, 1923**
2. **Employees' State Insurance (ESI) Act, 1948**
3. **Central Maternity Benefit Act, 1961**
4. **The Family Pension Scheme, 1971**

> [!warning] Diagram Alert
> Flowchart illustrating the hierarchy and relationship between the different legislative acts providing social security to industrial workers in India

---

### **The Employees' State Insurance (ESI) Act, 1948**
The ESI Act is the most crucial, unique, and comprehensive piece of social legislation in India. It is a self-financing health insurance scheme that introduced the principle of joint contribution by the employer and the employee.

#### **Financing the ESI Scheme**
Contributions to the ESI fund are made as a specified percentage of wages:
*   **Employer Contribution:** 3.25% of the total wage bill.
*   **Employee Contribution:** 0.75% of wages (*Note: Employees earning less than ₹100/day are exempted from paying their share*).
*   **Government Share:** State and Central Governments share medical expenditure in a **1:7 ratio**.

#### **Benefits Under the ESI Act**
The ESI Act provides seven distinct benefits in cash and kind to insured persons and their dependents. 

> **💡 Mnemonic to remember the 7 ESI Benefits:**
> ***M*any *S*ick *M*onkeys *D*emand *D*octors *F*or *R*ecovery!**
> 
> *   **M** - **M**edical Benefit
> *   **S** - **S**ickness Benefit
> *   **M** - **M**aternity Benefit
> *   **D** - **D**isablement Benefit
> *   **D** - **D**ependent's Benefit
> *   **F** - **F**uneral Expenses
> *   **R** - **R**ehabilitation Allowance

**1. Medical Benefit (In-kind):**
*   Provides **full medical care** (out-patient, specialist, diagnostic, and in-patient hospitalization) free of cost to the insured person and their family from day one.
*   Services are delivered directly through ESI hospitals/dispensaries or indirectly via empanelled private *Insurance Medical Practitioners* (Panel System).

**2. Sickness Benefit (Cash):**
*   **Standard Sickness Benefit:** 70% of average daily wages, payable for a maximum of **91 days** in any continuous 365-day period.
*   **Extended Sickness Benefit:** 80% of wages payable for up to **2 years** for 34 specified long-term diseases (e.g., Tuberculosis, Leprosy, Malignancies, Paraplegia).
*   **Enhanced Sickness Benefit:** 100% of wages provided for family planning operations (*7 days for Vasectomy; 14 days for Tubectomy*).

**3. Maternity Benefit (Cash):**
*   Payable to an insured woman at **100% of average daily wages**.
*   *Confinement (Delivery):* 26 weeks.
*   *Miscarriage / Medical Termination of Pregnancy (MTP):* 6 weeks.
*   *Sickness arising from pregnancy/confinement:* 30 days.

**4. Disablement Benefit (Cash):**
*   *Temporary Disablement:* 90% of wages paid for the entire duration the disablement lasts.
*   *Permanent Disablement:* Life pension granted as a proportion of 90% of wages, based on the percentage loss of earning capacity determined by a Medical Board.

**5. Dependent's Benefit (Cash):**
*   In the event of an employee's death due to an employment injury, dependents (widow, legitimate/adopted children) receive a monthly pension equivalent to **90% of the wages**. 

**6. Funeral Expenses (Cash):**
*   A lump-sum payment not exceeding **₹15,000/-** is given to the eldest surviving family member to meet funeral costs.

**7. Rehabilitation Allowance (Cash/Kind):**
*   Includes free supply of physical aids (crutches, spectacles, hearing aids, artificial limbs).
*   Daily allowance is paid at the sickness benefit rate for each day admitted to an artificial limb center for fixation or repair.

---

### **Other Important Security Schemes**
*   **Rajiv Gandhi Shramik Kalyan Yojana:** An unemployment allowance providing up to 50% of wages for a maximum of 2 years to ESI-covered employees involuntarily rendered unemployed due to factory closures, retrenchment, or non-employment injury.
*   **Rashtriya Swasthya Bima Yojana (RSBY):** A health insurance scheme targeting Below Poverty Line (BPL) and unorganized sector workers, providing an inpatient medical cover of ₹30,000 per family per year for an initial contribution of just ₹30.

### **Clinical Relevance**
For community physicians and medical officers stationed in industrial zones or ESI dispensaries, understanding these social security provisions is a core competency. A doctor's medical certification directly dictates a worker's eligibility for sickness cash benefits or extended leave. Accurate diagnosis of occupational diseases (e.g., Pneumoconiosis, Lead poisoning) and precise assessment of impairments are legally binding requirements that ensure a disabled worker is neither wrongfully deprived of their livelihood nor denied necessary physical and vocational rehabilitation.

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
