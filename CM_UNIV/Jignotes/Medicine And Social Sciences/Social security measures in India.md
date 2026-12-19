---
status: Exam2
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 416
---

# Social Security Measures in India

**Social security** is defined as the *"security that society furnishes through appropriate organization, against certain risks to which its members are exposed"*. These risks generally include sickness, invalidity, maternity, old age, and death. 

In India, a welfare state, social security is a fundamental aspect of the Directive Principles of State Policy, which mandates the state to provide public assistance in cases of unemployment, old age, sickness, and disablement.

### Approaches to Social Security
Social security is broadly achieved through two distinct approaches:
1. **Social Assistance:** A *non-contributory* benefit extended to vulnerable groups (e.g., Old age pensions, Annapurna scheme).
2. **Social Insurance:** A *contributory* benefit extended to individuals as a matter of right, where the beneficiary, the employer, and the state contribute (e.g., ESI Scheme).

> **Mnemonic:** 
> **A**ssistance = **A**lms (Free/Non-contributory)
> **I**nsurance = **I**nvestment (Paid/Contributory)

> [!warning] Diagram Alert
> A flowchart classifying Social Security into "Social Assistance" and "Social Insurance", further branching down into specific schemes for Industrial Workers, Civil Servants, and the General Public.

### Classification of Social Security Measures in India

| Target Group | Key Social Security Legislations & Schemes |
| :--- | :--- |
| **Industrial Workers** | • **Employees' State Insurance (ESI) Act, 1948**<br>• **Workmen's Compensation Act, 1923**<br>• **Central Maternity Benefit Act, 1961**<br>• **The Family Pension Scheme, 1971** |
| **Civil Servants** | • **Central Government Health Scheme (CGHS)**<br>• **Pension, Gratuity, and Provident Fund** |
| **General Public** | • **Ayushman Bharat - PMJAY** (Health insurance up to Rs. 5 Lakhs)<br>• **Rashtriya Swasthya Bima Yojana (RSBY)**<br>• **National Old Age Pension Scheme (NOAPS)**<br>• **Life Insurance (LIC) & Public Provident Fund (PPF)** |

---

### The Employees' State Insurance (ESI) Act, 1948
The ESI Act is the flagship social security and health insurance legislation in India for industrial workers. It protects workers against employment injuries, occupational diseases, maternity, and sickness. 

*   **Finance:** It is a self-financing scheme. The employer contributes **3.25%** (revised from earlier 4.75%) of the total wage bill, and the employee contributes **0.75%** of wages. State and Central Governments share medical care expenditure in a **1:7** ratio.
*   **Coverage:** Covers employees drawing wages up to **Rs. 21,000 per month**.

#### Benefits Under the ESI Act
The ESI Scheme offers a comprehensive package of benefits. 

> **Mnemonic to remember ESI Benefits:** 
> **M**edical **S**tudents **M**ust **D**o **D**issection **F**or **R**ewards
> *(**M**edical, **S**ickness, **M**aternity, **D**isablement, **D**ependents', **F**uneral, **R**ehabilitation)*

1. **<u>M</u>edical Benefit:** Provides full medical care (out-patient, in-patient, specialist, and super-specialty services) to the insured person and their family from day one, free of cost.
2. **<u>S</u>ickness Benefit:** Cash payment equal to **70% of average daily wages** for up to **91 days** in a 365-day period. 
   * *Extended Sickness Benefit:* Up to 2 years (at 80% wages) for 34 specified long-term diseases like TB, Leprosy, and Malignancy.
   * *Enhanced Sickness Benefit:* 100% wages for 7 days for Vasectomy and 14 days for Tubectomy to promote family planning.
3. **<u>M</u>aternity Benefit:** Payable in cash for **26 weeks** for confinement (at 100% wages), 6 weeks for miscarriage/MTP, and 30 days for sickness arising out of pregnancy.
4. **<u>D</u>isablement Benefit:** 
   * *Temporary:* 90% of wages paid as long as the disablement lasts.
   * *Permanent:* Life pension based on the loss of earning capacity determined by a medical board.
5. **<u>D</u>ependent's Benefit:** Pension at the rate of **90% of wages** shared by dependents if the insured person dies due to an employment injury.
6. **<u>F</u>uneral Expenses:** A cash payment not exceeding **Rs. 15,000/-** payable to the family upon the death of the insured person.
7. **<u>R</u>ehabilitation Benefit:** Free supply of physical aids, artificial limbs, and appliances (crutches, wheelchairs, spectacles, hearing aids).

---

### Other Important Social Security Legislations

#### 1. Workmen's Compensation Act, 1923
This act provides financial compensation to workers (or their dependents) who suffer injuries or die due to accidents arising out of and in the course of employment. *Note: Employers covered under the ESI Act are exempted from liabilities under this Act.*

#### 2. Central Maternity Benefit Act, 1961
Regulates the employment of women in certain establishments for specific periods before and after childbirth. It protects maternal health by mandating **26 weeks** of paid maternity leave (8 weeks pre-delivery and 18 weeks post-delivery) for the first two children. It also mandates the provision of crèches in factories employing more than 50 women workers.

#### 3. Social Security for the Unorganized Sector and Poor
*   **Ayushman Bharat - PMJAY:** World's largest government-funded healthcare program providing cashless secondary and tertiary care hospitalization cover of up to **Rs. 5,00,000 per family per year** for poor and vulnerable populations.
*   **Rajiv Gandhi Shramik Kalyan Yojana:** An unemployment allowance provided under ESI for up to 2 years at 50% wages if a worker is involuntarily retrenched or the factory closes.
*   **National Social Assistance Programme (NSAP):** Includes the *Indira Gandhi National Old Age Pension Scheme* providing monthly pensions to destitute elderly citizens living below the poverty line.

### 👨‍⚕️ Clinical & Public Health Relevance
Disease and poverty form a vicious cycle. An illness can push a working individual into severe debt and job loss—a phenomenon known as **"social drift"**. By understanding social security measures, a community physician can actively prescribe not just medicines, but also direct vulnerable patients toward applicable sickness benefits, disability pensions, and maternity leaves. This ensures total rehabilitation and prevents the catastrophic out-of-pocket health expenditures that undermine community health.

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
