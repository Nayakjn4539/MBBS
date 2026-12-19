---
status: Done
tags: []
subject: Community medicine - kpark
topic: Occupational Health
up: 163
---

# ESI Act

### **Employees' State Insurance (ESI) Act, 1948**

The ESI Act is a pioneering measure of **Social Security** and **Health Insurance** in India. It provides protection to employees against contingencies like sickness, maternity, disablement, and death due to employment injury.

**Administered by:** Employees' State Insurance Corporation (ESIC), an autonomous body under the Ministry of Labour.

#### **Scope and Applicability**
*   **Coverage:** Non-seasonal factories employing **10 or more persons**. Extended to shops, hotels, cinemas, road transport, and educational/medical institutions in certain areas.
*   **Wage Ceiling:** Covers employees drawing wages up to **Rs. 21,000/- per month**.
*   **Financing (Contributory):**
    *   **Employee Contribution:** **0.75%** of wages (Employees earning < Rs. 176/day are exempted).
    *   **Employer Contribution:** **3.25%** of the wage bill.
    *   **State Government:** Shares 1/8th of the expenditure on medical care.

---

### **Benefits under the ESI Act**

**Mnemonic to Remember:** **M**edical **S**tudents **M**ust **D**o **D**aily **R**ounds **F**or **U**nemployed.
*(Medical, Sickness, Maternity, Disablement, Dependants, Rehabilitation, Funeral, Unemployment)*

#### **1. [[ESI Act\|Medical Benefit]]**
*   **Nature:** Benefit in **Kind** (Services).
*   **Eligibility:** From day one of entering insurable employment.
*   **Coverage:** Full medical care for the **insured person and their family members**.
*   **Scope:**
    *   Outpatient care, supply of drugs and dressings.
    *   Specialist consultation and diagnostic services.
    *   **In-patient treatment** (Hospitalization).
    *   Domiciliary visits and ambulance services.
    *   **Super-specialty treatment** is available through tie-ups with advanced medical institutions.
*   **Systems:** Provided through Direct System (ESI Hospitals/Dispensaries) or Indirect System (Panel Clinics/IMPs).

#### **2. Sickness Benefit**
*   **Nature:** Benefit in **Cash**.
*   **Purpose:** To compensate for loss of wages during certified sickness.
*   **Eligibility:** Contributed for at least **78 days** in a contribution period (6 months).
*   **Types:**
    *   **Standard Sickness Benefit:** Paid at **70% of average daily wages** for a maximum of **91 days** in a year.
    *   **Extended Sickness Benefit:** For 34 specified long-term diseases (e.g., TB, Leprosy, Cancer, AIDS). Paid at **80% of wages** for up to **2 years**.
    *   **Enhanced Sickness Benefit:** For sterilization operations.
        *   **Vasectomy:** Full wages for **7 days**.
        *   **Tubectomy:** Full wages for **14 days**.

#### **3. Maternity Benefit**
*   **Nature:** Benefit in **Cash**.
*   **Eligibility:** Payable to an insured woman for confinement, miscarriage, or sickness arising from pregnancy.
*   **Duration & Rate:**
    *   **Confinement:** Paid for **26 weeks** (extended from 12 weeks) at **100% of average daily wages**.
    *   **Miscarriage:** Paid for **6 weeks**.
    *   **Sickness related to pregnancy:** Paid for up to **1 month**.

#### **4. Disablement Benefit**
*   **Nature:** Benefit in **Cash** (plus free medical treatment).
*   **Cause:** Must be due to **employment injury** or **occupational disease**. No contributory condition applies (available from day one).
*   **Types:**
    *   **Temporary Disablement Benefit:** **90% of wages** paid as long as the temporary disability lasts and is certified.
    *   **Permanent Disablement Benefit:**
        *   **Total:** Life pension at **90% of wages**.
        *   **Partial:** Proportional to the loss of earning capacity as determined by a Medical Board.

#### **5. Dependants' Benefit**
*   **Nature:** Benefit in **Cash**.
*   **Condition:** Paid to dependants of an insured person who **dies** as a result of employment injury or occupational disease.
*   **Rate:** Pension at the rate of **90% of wages**.
*   **Beneficiaries:** Widow (for life/remarriage) and children (up to 25 years/marriage).

#### **6. Funeral Expenses**
*   **Nature:** Benefit in **Cash**.
*   **Amount:** A lump sum amount not exceeding **Rs. 15,000/-** is paid to the eldest surviving member or the person who incurs the funeral expenditure.

#### **7. Rehabilitation Allowance**
*   **Nature:** Benefit in **Cash** and Kind.
*   **Details:**
    *   Granted to insured persons for **artificial limbs** or appliances.
    *   Cash allowance is paid for each day of admission at an artificial limb center at the **sickness benefit rate**.

#### **8. Rajiv Gandhi Shramik Kalyan Yojana (Unemployment Allowance)**
*   **Purpose:** Unemployment allowance for employees who lose jobs involuntarily (retrenchment, closure of factory, permanent invalidity).
*   **Benefit:** **50% of the wage** for a maximum of **2 years**.
*   **Additional:** Medical care for self and family is provided during this period.

---

### **Summary Table for Exam Revision**

| Benefit | Nature | Rate/Amount | Duration/Condition |
| :--- | :--- | :--- | :--- |
| **Medical** | Kind | Full Care | Self & Family (Day 1 onwards) |
| **Sickness** | Cash | 70% of Wages | Max 91 days/year |
| **Extended Sickness** | Cash | 80% of Wages | Max 2 years (34 Diseases) |
| **Maternity** | Cash | 100% of Wages | 26 Weeks (Confinement) |
| **Temp. Disablement** | Cash | 90% of Wages | Till recovery |
| **Perm. Disablement** | Cash | Life Pension | Based on loss of capacity |
| **Dependants'** | Cash | 90% of Wages | Death due to Emp. Injury |
| **Funeral** | Cash | Max Rs. 15,000 | One-time payment |

---

### **Clinical Relevance**
*   **Certification:** Doctors (Insurance Medical Officers) play a crucial role. Sickness, maternity, and disablement benefits are entirely dependent on the **medical certificate** issued by the doctor. Improper certification can lead to legal issues.
*   **Occupational Diseases:** Doctors must recognize diseases listed in **Schedule III** of the Act (e.g., Silicosis, Lead poisoning) to enable workers to claim disablement benefits.
*   **[[Levels of Prevention|Rehabilitation]]:** Physicians should actively refer disabled workers for physical and vocational rehabilitation provided under the scheme.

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
