---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 518
---

# ESI-ACT

The ESI Act is a unique and comprehensive piece of social legislation in India that provides for medical care and cash benefits in the contingencies of sickness, maternity, and employment injury. It operates on the principle of cooperative contribution by both the employer and the employee.

### **<u>Scope and Applicability</u>**
*   **Target Establishments:** The Act applies to all non-seasonal factories employing 10 or more persons. 
*   **Extensions:** It has been extended to shops, hotels, restaurants, cinemas, road motor transport undertakings, and newspaper establishments employing 20 or more persons. Recently, private medical and educational institutions in certain states are also covered.
*   **Exclusions:** It explicitly *excludes* mines, railways, and defence establishments.
*   **Wage Ceiling:** It covers all employees drawing wages up to **Rs. 21,000 per month**.

### **<u>Administration and Finance</u>**
*   **Administrative Body:** Governed by an autonomous body called the **ESI Corporation (ESIC)**. The Union Minister for Labour is the Chairman.
*   **Financial Contributions:** The scheme is self-financing, funded via contributions. 
*   **Medical Care Expenditure:** The State Government and the Central ESI Corporation share the cost of medical care in a **1:7 ratio** (State = 1/8th, ESIC = 7/8th).

| Contributor | Current Contribution Rate (w.e.f 1.7.2019) | Important Exemptions/Notes |
| :--- | :--- | :--- |
| **Employer** | 3.25% of the total wage bill | Reduced from the earlier 4.75%. |
| **Employee** | 0.75% of total wages | Employees earning < Rs. 176/day are *exempted* from paying their share. |

> [!warning] Diagram Alert
> Flowchart depicting the tripartite financing of the ESI Scheme showing arrows from Employer, Employee, and State/Central Governments pooling into the ESI Fund

---

### **<u>Benefits to Employees Under the ESI Act</u>**

*Mnemonic to remember the 7 main ESI benefits:*
💡 **<u>M</u>any <u>S</u>ick <u>M</u>en <u>D</u>emand <u>D</u>octors <u>F</u>or <u>R</u>elief** 
*   **M**edical Benefit
*   **S**ickness Benefit
*   **M**aternity Benefit
*   **D**isablement Benefit
*   **D**ependants' Benefit
*   **F**uneral Expenses
*   **R**ehabilitation Allowance

**1. Medical Benefit**
*   Consists of "full medical care" including hospitalization, absolutely free of cost.
*   Extended to the insured person and their dependent family members.
*   **Delivery Patterns:**
    *   *Direct Pattern:* Delivered through ESI hospitals, service dispensaries, and mobile dispensaries with full-time medical personnel.
    *   *Indirect Pattern (Panel System):* Delivered through private registered medical practitioners designated as "Insurance Medical Practitioners".
*   *Additional provisions:* Free supply of physical aids, dentures, spectacles, hearing aids, and artificial limbs.

**2. Sickness Benefit**
*   **Standard Sickness Benefit:** Periodical cash payment equal to **70% of average daily wages** for a maximum of **91 days** in any continuous period of 365 days.
*   **Extended Sickness Benefit:** Up to **80% wages for 2 years** for 34 specified long-term diseases requiring prolonged treatment (e.g., Tuberculosis, Leprosy, AIDS, Malignant diseases, Hemiplegia).
*   **Enhanced Sickness Benefit:** 100% of the average daily wage is provided as an incentive for family planning sterilizations: **7 days for Vasectomy** and **14 days for Tubectomy**.

**3. Maternity Benefit**
*   Cash payment at about **100% of average daily wages**.
*   **Confinement (Delivery):** 26 weeks.
*   **Miscarriage or MTP:** 6 weeks.
*   **Sickness arising from pregnancy:** 30 days.
*   *Confinement Expenses:* Rs. 7,500 per confinement is paid if delivery occurs where ESI medical facilities are not available.

**4. Disablement Benefit**
*   **Temporary Disablement:** Cash payment at **90% of average daily wages** for as long as the disablement lasts.
*   **Permanent Disablement:** Depending on the loss of earning capacity (assessed by a medical board), a life pension is granted at the rate of **90% of wages**.

**5. Dependants' Benefit**
*   In the event of death due to an employment injury, a pension at the rate of **90% of wages** is shared among dependants in a fixed ratio.

**6. Funeral Expenses**
*   A cash payment not exceeding **Rs. 15,000** is paid to the family member or person performing the last rites.

**7. Rehabilitation Allowance**
*   On a nominal payment of Rs. 10 per month, the insured person and family continue to receive medical treatment even after retirement or permanent disablement.

---

### **<u>Special Initiative: Rajiv Gandhi Shramik Kalyan Yojna</u>**
*   Introduced in 2005 as an **unemployment allowance**.
*   If an insured person loses their job involuntarily (due to factory closure, retrenchment, or permanent invalidity non-employment injury), they receive an allowance equal to **50% of their wage for up to 2 years**.
*   The worker and their family continue to receive full medical care during this unemployment period.

---

### **<u>Benefits to Employers</u>**
Complying with the ESI Act grants employers several systemic and financial advantages:
1.  Exemption from the applicability of the *Workmen’s Compensation Act, 1923*.
2.  Exemption from the *Maternity Benefit Act, 1961*.
3.  Relieved of the liability of arranging private medical care/medical allowances for employees.
4.  Contributions made to the ESI account are eligible for rebates under the Income Tax Act.
5.  Fosters a healthier, more productive, and financially secure workforce.

---

### **<u>Clinical Relevance in Practice</u>**
*   **Certification & Legal Responsibility:** As an Insurance Medical Officer (IMO) or an empanelled Insurance Medical Practitioner (IMP), a doctor’s certification is legally required for a worker to claim cash sickness benefits. 
*   **Occupational Disease Surveillance:** Diagnosing and notifying diseases listed under the ESI schedule directly prevents further workplace hazards and ensures the patient receives their rightful permanent disablement pensions and rehabilitation.
*   **Ethical Medical Practice:** Doctors serve as the gatekeepers of this massive social safety net. Understanding the exact leave allowances (like 91 days for sickness, 26 weeks for maternity, or 2 years for TB/Leprosy) enables the physician to advocate effectively for vulnerable industrial workers.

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
