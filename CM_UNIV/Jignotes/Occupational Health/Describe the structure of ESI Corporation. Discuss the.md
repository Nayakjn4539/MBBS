---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 510
---

# Describe the structure of ESI Corporation. Discuss the

### **Structure of Employees State Insurance (ESI) Corporation**

The ESI scheme is administered by an autonomous body called the **Employees State Insurance Corporation (ESIC)** under the Ministry of Labour. 

> [!warning] Diagram Alert
> Organizational Flowchart of Employees State Insurance Corporation (ESIC) showing hierarchy from the Union Minister of Labour down to Regional Boards, Local Committees, and grass-root Inspection Offices

The organizational structure is hierarchically distributed as follows:

*   **Chairman:** Union Minister for Labour.
*   **Vice-Chairman:** Secretary to the Government of India, Ministry of Labour.
*   **Members:** The corporation consists of representatives from the Central and State Governments, employers, employees, the medical profession, and Members of Parliament.
*   **Standing Committee:** Acts as the *executive body* for the administration of the scheme, constituted from amongst the members of the Corporation.
*   **Medical Benefit Council:** Acts as an *advisory body* on matters relating to medical relief. It is headed by the Director General of Health Services (DGHS), Government of India, who is assisted by the Medical Commissioner.
*   **Chief Executive Officer (CEO):** The Director General acts as the CEO and is assisted by four Principal Officers:
    1.  Insurance Commissioner
    2.  Medical Commissioner
    3.  Financial Commissioner (Financial Adviser and Chief Accounts Officer)
    4.  Actuary
*   **Regional & Local Levels:** The corporation operates through a vast network of Regional Boards, Local Committees, Regional/Sub-regional offices, branch offices, and inspection offices across the states.

---

### **Benefits Under the ESI Act**

The ESI Act of 1948 provides comprehensive social security and health insurance to industrial workers and their dependents. The financing is done through employer contributions (3.25% of wages) and employee contributions (0.75% of wages).

**💡 *Mnemonic to remember the 7 main ESI Benefits:***
> *"**M**onkeys **S**teal **M**angoes, **D**ogs **D**evour **F**ried **R**ice"*
> **M**edical | **S**ickness | **M**aternity | **D**isablement | **D**ependent | **F**uneral | **R**ehabilitation

#### **Summary Table of ESI Cash and Medical Benefits**

| Benefit Type | Scale of Benefit / Wage % | Maximum Duration |
| :--- | :--- | :--- |
| **Medical Benefit** | Full medical care (Free) | From day 1 of entering insurable employment. |
| **Sickness Benefit** | 70% of average daily wages | Up to 91 days in any continuous 365-day period. |
| **Extended Sickness Benefit** | 80% of average daily wages | Up to 2 years (For 34 specified chronic diseases like TB, Leprosy, Malignancy). |
| **Enhanced Sickness Benefit** | 100% of average daily wages | 14 days for Tubectomy; 7 days for Vasectomy. |
| **Maternity Benefit** | 100% of average daily wages | 26 weeks for confinement/delivery; 6 weeks for miscarriage/MTP; 1 month for sickness arising out of pregnancy. |
| **Disablement Benefit** | 90% of average daily wages | Temporary: Till recovery. Permanent: Life pension. |
| **Dependent's Benefit** | 90% of average daily wages | Life pension to widow; till 18 years of age/marriage for children. |
| **Funeral Expenses** | Cash payment | Up to ₹15,000. |
| **Rehabilitation Benefit** | Artificial limbs + allowances | Duration of admission at the artificial limb center. |

#### **Detailed Breakdown of Key Benefits**

**1. Medical Benefit**
*   Consists of *full medical care* including out-patient care, in-patient treatment, specialist services, drugs, dressings, immunization, and family planning services.
*   Provided through two systems:
    *   *Direct Pattern:* Delivered via ESI hospitals and dispensaries manned by full-time medical officers.
    *   *Indirect (Panel) Pattern:* Delivered via private registered medical practitioners appointed as "Insurance Medical Practitioners".

**2. Sickness Benefit**
*   Periodical cash payment to compensate for the loss of wages during certified illness. To qualify, a worker must contribute for at least 78 days in a 6-month period.
*   *Extended Sickness Benefit:* Covers prolonged treatments for 34 specified diseases including Tuberculosis, Leprosy, AIDS, Malignant diseases, and Paraplegia.

**3. Maternity Benefit**
*   Paid in cash to an insured woman for confinement, miscarriage, or sickness arising out of pregnancy. 
*   Paid at roughly 100% (full wages) for 26 weeks for regular confinement.

**4. Disablement Benefit**
*   Applicable in the event of employment injury or occupational disease. 
*   *Temporary Disablement:* Paid at 90% wages as long as the disablement lasts.
*   *Permanent Disablement:* Assessed by a medical board; given as a life pension for total disablement, or a proportional pension for partial disablement.

**5. Dependant's Benefit**
*   If an insured person dies due to an employment injury, dependents receive periodical pension payments at 90% of wages. The widow receives it for life or until remarriage, and children receive it until 18 years of age.

**6. Funeral Expenses**
*   A lump-sum cash payment up to a maximum of ₹15,000 is given to the family member or person performing the last rites.

**7. Rajiv Gandhi Shramik Kalyan Yojana (Unemployment Allowance)**
*   Introduced in 2005 for insured persons who are involuntarily rendered unemployed (e.g., due to factory closure or retrenchment).
*   Provides an unemployment allowance equal to **50% of the wage for a maximum period of up to 2 years** during a lifetime, alongside continued medical care.

---
*Clinical Relevance:* 
As a future medical officer or panel practitioner, you will frequently evaluate ESI beneficiaries. Issuing a prompt and accurate *Sickness Certificate* is legally necessary for the worker to claim their 70% daily wage compensation. Additionally, recognizing occupational diseases (like Silicosis or Lead Poisoning) guarantees the worker their rightful **Disablement Benefits**, preventing families from facing catastrophic out-of-pocket healthcare expenses.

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
