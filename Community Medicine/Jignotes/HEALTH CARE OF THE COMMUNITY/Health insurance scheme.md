---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH CARE OF THE COMMUNITY
up: 444
---

# Health insurance scheme

### **Health Insurance Schemes in India**

Health insurance is a mechanism to finance health care where the risk of incurring medical expenses is shared among a group of people. In India, the health insurance sector consists of State-run schemes, private insurance, and community-based insurance.

The major state-sponsored Health Insurance Schemes in India are:

---

### **1. Employees State Insurance Scheme (ESI Scheme)**
An integrated measure of **Social Security** embodied in the **ESI Act, 1948**. It provides protection to employees against contingencies like sickness, maternity, disablement, and death due to employment injury.

#### **Scope and Applicability**
*   **Coverage:** Non-seasonal factories employing **10 or more persons**. Extended to shops, hotels, cinemas, road-motor transport, and private medical/educational institutions in some states.
*   **Wage Ceiling:** Employees drawing wages up to **₹ 21,000 per month** (w.e.f 2016).
*   **Exclusions:** Mines, Railways, and Defense establishments.

#### **Finance (Contribution)**
The scheme is contributory and self-financing.
*   **Employees:** Contribute **0.75%** of wages (Employees earning < ₹176/day are exempted).
*   **Employers:** Contribute **3.25%** of total wage bill.
*   **State Govt:** Shares 1/8th of the expenditure on medical care.

#### **Benefits of ESI Scheme**
There are **7 types of benefits** provided to insured persons:

1.  **Medical Benefit:** Full medical care (outpatient, inpatient, specialist) for the insured and family from day one. No ceiling on expenditure.
2.  **Sickness Benefit:** Periodical cash payment for certified sickness. Rate is ~70% of wages for up to **91 days** in a year.
    *   *Extended Sickness Benefit:* For 34 specific long-term diseases (e.g., TB, Cancer, AIDS), cash benefit at 80% of wages for up to 2 years.
3.  **Maternity Benefit:** Full wages for **26 weeks** (extended from 12 weeks) for confinement.
4.  **Disablement Benefit:**
    *   *Temporary:* 90% of wages as long as disability lasts.
    *   *Permanent:* Life pension based on loss of earning capacity.
5.  **Dependant’s Benefit:** Pension (90% of wages) to dependants in case of death due to employment injury.
6.  **Funeral Expenses:** Cash payment up to **₹ 15,000** towards funeral of insured person.
7.  **Rehabilitation Allowance:** Vocational rehabilitation for permanently disabled insured persons.

> **Mnemonic for ESI Benefits:** **M**edical **S**tudents **M**ake **D**ead **D**ependants **F**eel **R**ehabilitated
> *   **M**edical
> *   **S**ickness
> *   **M**aternity
> *   **D**isablement
> *   **D**ependents
> *   **F**uneral
> *   **R**ehabilitation

---

### **2. Central Government Health Scheme (CGHS)**
Introduced in **1954**, this scheme provides comprehensive medical care to Central Government employees and pensioners.

*   **Basis:** Cooperative effort by employee and employer.
*   **Beneficiaries:** Central Govt employees, pensioners, MPs, Supreme Court Judges, Freedom fighters, etc.
*   **Facilities:** Outpatient care, supply of drugs, hospitalization in Govt/Private empanelled hospitals, specialist consultation, and **AYUSH** services (Ayurveda, Yoga, Unani, Siddha, Homeopathy).
*   **Contribution:** Monthly contribution by employees based on pay scale.

---

### **3. Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)**
Launched on **23rd September 2018**, this is the world's largest government-funded healthcare program.

*   **Goal:** To provide financial risk protection against catastrophic health expenditure.
*   **Coverage:** Health cover of **₹ 5 Lakhs per family per year** for secondary and tertiary care hospitalization.
*   **Beneficiaries:** Approximately **50 Crore** people (10.74 Crore families). Targets poor and vulnerable families based on **SECC 2011** (Socio-Economic Caste Census) data.
*   **Key Features:**
    *   **Cashless and Paperless** access to services.
    *   **No Cap** on family size, age, or gender.
    *   **Portability:** Benefits can be availed across the country in any empanelled hospital.
    *   **Pre-existing diseases** are covered from day one.
    *   **Subsumed Scheme:** The earlier **Rashtriya Swasthya Bima Yojana (RSBY)** has been subsumed under PMJAY.

---

### **4. Rashtriya Swasthya Bima Yojana (RSBY)**
*(Note: Now subsumed under PMJAY, but historically important for exams)*
*   **Launched:** 2008 by Ministry of Labour and Employment.
*   **Objective:** Protection for **Below Poverty Line (BPL)** families and unorganized workers.
*   **Benefit:** Hospitalization cover up to **₹ 30,000** per annum on a family floater basis (up to 5 members).
*   **Smart Card:** Biometric smart card enabled cashless transaction.

---

### **Comparison: ESI vs. CGHS**

| Feature | Employees State Insurance (ESI) | [[Central Government Health Scheme]] (CGHS) |
| :--- | :--- | :--- |
| **Applicability** | Industrial workers/Factories/Estt. | Central Govt. Employees/Pensioners |
| **Coverage** | Includes cash benefits & medical care | primarily comprehensive medical care |
| **Wage Limit** | Up to ₹ 21,000/month | No limit (Applicable to all pay grades) |
| **Funding** | Employee + Employer + State Govt | Employee Contribution + Central Govt |
| **Administration**| ESI Corporation (Autonomous) | Directorate General of Health Services (Ministry of Health) |

---

### **Clinical Relevance**
*   **Patient Status:** Doctors must ascertain if a patient is an ESI/CGHS/PMJAY beneficiary to follow specific referral protocols and ensure cashless treatment.
*   **Certification:** ESI doctors have statutory powers to issue sickness certificates which legally entitle workers to paid leave; identifying malingering is a key responsibility.
*   **Documentation:** Accurate documentation of employment injuries is crucial for patients claiming Disablement Benefits.

> [!warning] Diagram Alert
> Flowchart depicting the 3-tier structure of ESI administration (Corporation -> Standing Committee -> Medical Benefit Council)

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
