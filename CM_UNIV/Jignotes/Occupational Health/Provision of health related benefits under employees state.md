---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 529
---

# Provision of health related benefits under employees state

# Employees' State Insurance (ESI) Act, 1948

The ESI Act of 1948 is a unique and comprehensive social security legislation in India designed to protect industrial workers and their families against the financial and physical distress of sickness, maternity, and employment injury. It operates on a self-financing model where the **employer contributes 3.25%** and the **employee contributes 0.75%** of the wages.

### **Mnemonic to Remember ESI Benefits**
To easily recall the seven core benefits provided under the ESI Act, remember the funny phrase: 
**"<u>M</u>any <u>S</u>ick <u>M</u>en <u>D</u>ie <u>D</u>uring <u>F</u>ree <u>R</u>ehab"**

*   **M** – **M**edical Benefit
*   **S** – **S**ickness Benefit
*   **M** – **M**aternity Benefit
*   **D** – **D**isablement Benefit
*   **D** – **D**ependants' Benefit
*   **F** – **F**uneral Expenses
*   **R** – **R**ehabilitation Allowance

---

### **Detailed Provision of Benefits**

**<u>1. Medical Benefit</u>**
This is the only benefit provided entirely in *kind* (services rather than cash). It comes into effect from the very first day of insurable employment.
*   **Full Medical Care:** Includes outpatient (OPD) care, inpatient (IPD) hospitalization, specialist consultations, diagnostic services, drugs, dressings, and emergency services.
*   **Delivery Models:** 
    *   *Direct Pattern:* Delivered via ESI-owned hospitals and dispensaries.
    *   *Indirect Pattern (Panel System):* Delivered via empaneled private medical practitioners (Insurance Medical Practitioners).
*   **Special Aids:** Free provision of physical aids such as spectacles, hearing aids, dentures, artificial limbs, spinal braces, and cardiac pacemakers.
*   **Preventive Care:** Includes family planning, immunization, and antenatal/postnatal services. 

**<u>2. Sickness Benefit</u>**
Periodical cash payment to an insured person to compensate for the loss of wages during certified illness.
*   **Standard Sickness Benefit:** Payable at **70% of the average daily wage** for a maximum of **91 days** in any continuous period of 365 days. 
*   **Extended Sickness Benefit:** Applicable for **34 specified long-term diseases** (e.g., Tuberculosis, Leprosy, Malignancy, AIDS, Paraplegia, Hemiplegia). It provides cash compensation at **80% of wages** for up to **2 years**.
*   **Enhanced Sickness Benefit:** Designed to promote family planning. It pays **100% of the daily wage** for **7 days for Vasectomy** and **14 days for Tubectomy**.

**<u>3. Maternity Benefit</u>**
Cash payment to an insured woman for confinement, miscarriage, or pregnancy-related sickness. 
*   **Confinement (Delivery):** Payable at **100% of wages** for **26 weeks**.
*   **Miscarriage or MTP:** Payable for **6 weeks**.
*   **Sickness arising from pregnancy:** Payable for a maximum of **30 days**.

**<u>4. Disablement Benefit</u>**
Cash payment in the event of an employment injury or occupational disease.
*   **Temporary Disablement:** Payable at **90% of the wage** for as long as the temporary disability lasts (till recovery).
*   **Permanent Disablement:** Depending on the loss of earning capacity (assessed by a medical board), a life pension is paid at a maximum of **90% of the wage**. 

**<u>5. Dependants' Benefit</u>**
If an insured person dies due to an employment injury or occupational hazard, a monthly pension is provided to the surviving dependents (widow, legitimate/adopted children).
*   The pension is distributed at the rate of **90% of the deceased worker's wage**.

**<u>6. Funeral Expenses</u>**
A lump-sum cash payment up to a maximum of **Rs. 15,000/-** is paid to the eldest surviving member of the family or the person actually incurring the expenditure on the funeral of the deceased insured worker.

**<u>7. Rehabilitation Benefit</u>**
*   Insured persons and their family members can continue to receive medical treatment even after permanent disablement or post-retirement by paying a nominal token amount of **Rs. 10 per month**.

**<u>8. Rajiv Gandhi Shramik Kalyan Yojana (Unemployment Allowance)</u>**
*   Provides a safety net for workers rendered involuntarily unemployed due to factory closure, retrenchment, or permanent invalidity.
*   Grants an unemployment allowance equal to **50% of the wage** for a maximum period of **up to 2 years**, along with continued medical care.

---

### **Summary Table of Cash Benefits**

| Benefit Type | Cash Compensation (% of Wage) | Maximum Duration |
| :--- | :--- | :--- |
| **Standard Sickness** | 70% | 91 days in a 365-day period |
| **Extended Sickness** | 80% | Up to 2 years (for 34 specific diseases) |
| **Enhanced Sickness** | 100% | 7 days (Vasectomy) / 14 days (Tubectomy) |
| **Maternity** | 100% | 26 weeks (Confinement) / 6 weeks (Miscarriage) |
| **Temporary Disablement** | 90% | Until complete recovery |
| **Permanent Disablement**| Up to 90% | Lifelong (Proportional to earning capacity loss)|
| **Dependants' Pension** | 90% | Lifelong for widow; till 18 years for children |

---

> [!warning] Diagram Alert
> A flowchart showing the Employees' State Insurance (ESI) Act benefits branching out into "Cash Benefits" and "Benefits in Kind (Medical)", further detailing the specific sub-types under each branch with their respective wage percentages.

### **Clinical Relevance in Practice**
As a community or occupational physician, you are the authorized gatekeeper for ESI benefits. If an industrial worker is diagnosed with *Tuberculosis* or *Leprosy*, promptly identifying and certifying the condition ensures they receive the **Extended Sickness Benefit (80% wages for 2 years)**. This prevents the worker from falling into poverty, stops them from returning to work prematurely (which would risk workplace disease transmission), and dramatically improves compliance with long-term DOTS or MDT regimens.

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
