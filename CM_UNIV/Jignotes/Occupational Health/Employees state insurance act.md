---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 531
---

# Employees state insurance act

### Employees' State Insurance (ESI) Act, 1948

The Employees' State Insurance (ESI) Act is a landmark piece of social security and health insurance legislation in India. It introduces the principle of pooling risks through contributions by both the employer and the employee to provide comprehensive medical care and cash benefits in contingencies like sickness, maternity, and employment injury. 

#### 1. Scope and Applicability
*   **Target Establishments:** Covers all non-seasonal factories using power that employ **10 or more persons**, and non-power-using factories employing **20 or more persons**. It has been extended to shops, hotels, restaurants, cinemas, newspaper establishments, and road-motor transport undertakings.
*   **Exceptions:** Does not apply to mines, railways, and defense establishments.
*   **Wage Ceiling:** Covers all employees (manual, clerical, supervisory, or technical) drawing wages up to **₹21,000 per month**.

#### 2. Administrative Structure
The scheme is administered by an autonomous body called the **Employees' State Insurance Corporation (ESIC)**.
*   **ESI Corporation:** The top policy-making body, chaired by the Union Minister for Labour.
*   **Standing Committee:** The executive body responsible for administering the scheme.
*   **Medical Benefit Council:** An advisory body on medical relief, headed by the Director General of Health Services (DGHS).

#### 3. Financial Contributions
The ESI is a self-financing scheme with the following contribution structure (revised w.e.f. 1.7.2019):
*   **Employer:** 3.25% of the total wage bill.
*   **Employee:** 0.75% of the wages. *(Note: Employees earning less than ₹176/day are exempted from paying their share)*.
*   **State & Central Government:** The State Government bears **1/8th** of the total cost of medical care, while the ESI Corporation bears the remaining **7/8th**.

---

#### 4. Benefits to the Employees Under the ESI Act

**Mnemonic to remember the 7 ESI Benefits:** 
*<u>M</u>y <u>S</u>ister <u>M</u>akes <u>D</u>elicious <u>D</u>esserts <u>F</u>or <u>R</u>elatives* 
(**M**edical, **S**ickness, **M**aternity, **D**isablement, **D**ependant's, **F**uneral, **R**ehabilitation)

| Benefit | Description and Key Provisions |
| :--- | :--- |
| **1. Medical Benefit** | • Provides **full medical care** (out-patient, in-patient, specialist services, drugs, imaging, ambulance) from day one for the insured person and their family.<br>• Care is delivered via *Direct System* (ESI hospitals/dispensaries) or *Indirect/Panel System* (Insurance Medical Practitioners).<br>• Includes free physical aids like spectacles, hearing aids, and artificial limbs. |
| **2. Sickness Benefit** | • **Standard:** Cash payment equal to **70% of wages** for up to **91 days** in any continuous 365-day period.<br>• **Extended:** For 34 specified long-term diseases (e.g., TB, Leprosy, Malignancy, AIDS), paid at **80% of wages** for up to 2 years.<br>• **Enhanced:** 100% of average daily wage given for family planning operations (**7 days for Vasectomy; 14 days for Tubectomy**). |
| **3. Maternity Benefit** | • Cash payment at **100% of wages** to an insured woman.<br>• **26 weeks** for confinement/delivery.<br>• **6 weeks** for miscarriage or medical termination of pregnancy.<br>• **30 days** for sickness arising out of pregnancy/confinement. |
| **4. Disablement Benefit** | • For employment injuries and occupational diseases.<br>• **Temporary:** Paid at **90% of wages** as long as the disablement lasts (till recovery).<br>• **Permanent (Partial/Total):** **90% of wages** disbursed as a life pension, proportioned according to the loss of earning capacity determined by a medical board. |
| **5. Dependant's Benefit** | • In case of death due to employment injury.<br>• Pension at the rate of **90% of wages** is paid to dependants.<br>• Widow gets it for life or until remarriage; children get it until 18 years of age. |
| **6. Funeral Expenses** | • Cash payment not exceeding **₹15,000** paid to the eldest surviving family member or the person incurring the expenditure on the funeral. |
| **7. Rehabilitation** | • On a nominal payment of ₹10/month, the insured person and their family continue to receive medical treatment even after permanent disablement or retirement. |

---

#### 5. Additional Key Scheme: Rajiv Gandhi Shramik Kalyan Yojana
Launched under the ESI Act for workers who lose their jobs involuntarily (due to factory closure, retrenchment, or permanent invalidity from a non-employment injury).
*   Provides an **unemployment allowance** equal to **50% of the wage** for a maximum of **2 years**.
*   The worker and their family continue to receive full ESI medical care during this period.

#### 6. Benefits to the Employers
1.  Exemption from liabilities under the *Workmen's Compensation Act, 1923* and the *Maternity Benefit Act, 1961*.
2.  Exemption from arranging separate, out-of-pocket medical care for employees.
3.  Rebate under the Income Tax Act on contributions deposited to the ESIC.
4.  Ensures a healthy and more productive workforce.

> [!warning] Diagram Alert
> Flowchart illustrating the 7 core benefits provided under the ESI Act branching out from the central ESIC scheme, mapping directly to Medical, Sickness, Maternity, Disablement, Dependant's, Funeral, and Rehabilitation categories

#### 💡 Clinical Relevance
As a treating physician or an **Insurance Medical Practitioner (IMP)** under the "Panel System", you are legally authorized to evaluate the worker's fitness. Accurate diagnosis of occupational illnesses (e.g., Silicosis, Lead Poisoning) and appropriate certification of "sickness days" are critical, because your clinical certification directly translates into the *Cash Sickness Benefits* the worker receives to feed their family during periods of incapacitation. Furthermore, you are responsible for initiating rapid referrals to ESI Super-Specialty hospitals for life-saving interventions.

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
