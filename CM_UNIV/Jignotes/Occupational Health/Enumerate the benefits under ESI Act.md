---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 521
---

# Enumerate the benefits under ESI Act

### **Benefits Under the Employees' State Insurance (ESI) Act, 1948**

The ESI Act of 1948 is a pioneering piece of social security legislation in India designed to protect industrial workers against the financial and physical distress caused by sickness, maternity, and employment injury. 

To easily remember the 7 core benefits provided under the ESI scheme, use this funny mnemonic:
💡 **Mnemonic:** **M**edical **S**tudents **M**ust **D**rink **D**aily **F**or **R**elaxation
*   **M** = **M**edical Benefit
*   **S** = **S**ickness Benefit
*   **M** = **M**aternity Benefit
*   **D** = **D**isablement Benefit
*   **D** = **D**ependant's Benefit
*   **F** = **F**uneral Expenses
*   **R** = **R**ehabilitation Benefit

> [!warning] Diagram Alert
> Flowchart depicting an insured worker at the center with 7 branching arrows pointing to the 7 different ESI benefits, along with the Rajiv Gandhi Shramik Kalyan Yojana

---

#### **1. Medical Benefit**
This is the most comprehensive benefit, providing **full and free medical care** to the insured person and their dependent family members.
*   **Commencement:** Starts from the very first day the worker enters insurable employment.
*   **Coverage:** Includes outpatient care, inpatient treatment, specialist consultations, supply of drugs and dressings, pathological/radiological investigations, and emergency services.
*   **Super-specialty Care:** If required, patients are referred to advanced empanelled private/public institutions, with expenses completely borne by the ESI Corporation. 

#### **2. Sickness Benefit**
It provides periodic cash compensation to insured workers to offset the loss of wages during certified periods of illness.
It is sub-classified into three types:
*   **Standard Sickness Benefit:** Cash payment equal to **70% of average daily wages** for a maximum of **91 days** in any continuous 365-day period.
*   **Extended Sickness Benefit:** For 34 specified long-term and severe diseases (e.g., Tuberculosis, Leprosy, Malignancy, AIDS, Paraplegia), cash payment at **80% of wages** is provided for up to **2 years**.
*   **Enhanced Sickness Benefit:** To promote family planning, **100% of average daily wages** is paid for **7 days** following a vasectomy and **14 days** following a tubectomy.

#### **3. Maternity Benefit**
Payable in cash to an insured woman for confinement, miscarriage, or sickness arising out of pregnancy.
*   **Confinement (Delivery):** **100% of average daily wages** for **26 weeks**.
*   **Miscarriage/MTP:** Paid for **6 weeks**.
*   **Pregnancy-related Sickness:** Extended for up to **1 month**.

#### **4. Disablement Benefit**
Provides cash compensation and free medical treatment for employment-related injuries and occupational diseases.
*   **Temporary Disablement:** **90% of wages** is paid as long as the temporary disablement lasts, with no specified maximum duration.
*   **Permanent Disablement:** Depending on the loss of earning capacity (assessed by a medical board), a life pension is granted at **90% of wages** (either full or partial proportion depending on the extent of disability).

#### **5. Dependant's Benefit**
If an insured person dies as a result of an employment injury or occupational hazard, the dependents receive financial security.
*   **Compensation:** A monthly pension equivalent to **90% of the deceased worker's wages** is shared among the dependents.
*   **Eligibility:** The widow receives it for life or until remarriage. Legitimate or adopted children receive it up to 18 years of age (or until marriage for daughters).

#### **6. Funeral Expenses**
*   A lump-sum cash payment not exceeding **Rs. 10,000 to Rs. 15,000** is paid to the eldest surviving family member or the person actually incurring the expenditure for the funeral of the deceased insured worker.

#### **7. Rehabilitation Benefit**
*   **Medical Rehabilitation:** Artificial limbs, hearing aids, spectacles, and special appliances (e.g., spinal braces) are provided completely free of cost to incapacitated workers.
*   **Post-Retirement/Disablement Care:** By paying a token amount of Rs. 10 per month, an insured person and their spouse can continue receiving medical treatment even after retirement or permanent total disablement.

#### **🌟 Bonus Benefit: Rajiv Gandhi Shramik Kalyan Yojana**
An unemployment allowance scheme introduced by the ESIC for workers who lose their jobs involuntarily.
*   **Reason for job loss:** Factory closure, retrenchment, or permanent invalidity non-related to employment.
*   **Allowance:** **50% of the wage** for a maximum period of **1 to 2 years** during their lifetime, along with continued medical care for the family.

---

### **Summary Table for Quick Revision**

| **Type of Benefit** | **Cash Compensation Rate** | **Maximum Duration** |
| :--- | :--- | :--- |
| **Sickness (Standard)** | 70% of wages | 91 days / 365 days |
| **Extended Sickness** | 80% of wages | Up to 2 years (for 34 specified diseases) |
| **Enhanced Sickness** | 100% of wages | 7 days (Vasectomy) / 14 days (Tubectomy) |
| **Maternity** | 100% of wages | 26 weeks (Confinement) / 6 weeks (Miscarriage) |
| **Disablement (Temporary)** | 90% of wages | Till recovery |
| **Disablement (Permanent)** | 90% of wages (Life Pension) | Lifelong (Proportional to loss of earning capacity) |
| **Dependant's** | 90% of wages (Pension) | Widow: Lifelong/till remarriage. Children: Up to 18 yrs |

---

### **Clinical Relevance in Practice**
*   **Sickness Certification:** As a treating physician in an ESI dispensary or an Insurance Medical Practitioner (IMP), you hold the legal authority to grant certified sick leaves. Your accurate certification directly controls the payout of sickness benefits.
*   **Early Detection of Occupational Hazards:** Spotting diseases like Silicosis or Byssinosis early not only helps halt progression but also triggers the worker's right to receive Extended Sickness and Disablement benefits under ESI guidelines.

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
