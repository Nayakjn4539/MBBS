---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 528
---

# Maternity leave under the ESI act – Discuss

### **Maternity Benefit Under the ESI Act, 1948**

The Employees' State Insurance (ESI) Act, 1948 is a unique piece of social legislation in India that provides health insurance and social security to industrial workers. The maternity benefit is a crucial component designed to protect the health and financial stability of working women during pregnancy and childbirth.

#### **Rationale for Maternity Protection in Occupational Health**
Women workers require special protection and support during pregnancy for several physiological and occupational reasons:
1. **Fetal Susceptibility:** The developing embryo is highly susceptible to noxious agents and physical hazards present in the occupational environment.
2. **Decreased Physical Capacity:** Pregnancy decreases a woman's capacity to cope with strenuous work factors and heavy physical workloads.
3. **Maternal Nutrition:** In difficult economic circumstances, women tend to restrict their nourishment. Paid leave ensures continuous income for proper dietary intake.
4. **Infant Health:** Infant mortality is significantly higher among children of women employed in industrial work if adequate rest and postnatal care are not provided.
5. **Job Security:** The ESI Act provides social security by protecting the female worker from dismissal or discharge from service by the employer during her period of maternity leave.

#### **Eligibility Criteria**
To avail of the maternity benefits under the ESI Act, the following criteria must be met:
*   **Wage Limit:** The female employee must be working in a covered establishment and drawing wages not exceeding **Rs. 21,000 per month** [as per recent ESI amendments].
*   **Insured Person:** She must be registered as an "Insured Woman" (IW) under the ESI scheme and must have paid her contributions for the required minimum number of days during the corresponding contribution period.

#### **Benefits Provided**
The maternity benefit is payable in **cash** to an insured woman to compensate for the loss of wages during her absence from work. It is allowed at **100% of the average daily wages**. 

The durations and specifics of the leave depend on the obstetric event:

1. **For Confinement (Delivery):** 
   *   **Up to 2 surviving children:** The duration of the paid benefit is **26 weeks**. Out of this, up to **8 weeks** can precede the expected date of confinement (pre-natal leave), and the remainder is taken post-delivery.
   *   **For the 3rd child onwards:** The duration of paid maternity leave is restricted to **12 weeks** (6 weeks pre-delivery and 6 weeks post-delivery).
2. **For Miscarriage or Medical Termination of Pregnancy (MTP):**
   *   The benefit is payable for **6 weeks (42 days)** from the date following the miscarriage or MTP.
3. **For Sickness Arising out of Pregnancy/Confinement:**
   *   If the woman suffers from sickness arising out of pregnancy, confinement, or premature birth, she is entitled to an extended paid leave for a period not exceeding **30 days (1 month)**.
4. **Confinement Expenses (Maternity Bonus):**
   *   A cash bonus of **Rs. 7,500** per confinement is paid to the insured woman or the wife of an insured person if the delivery occurs in a place where necessary medical facilities under the ESI scheme are not available.

#### **Summary of ESI Maternity Leave Durations**

| Obstetric Event | Duration of Paid Leave | Remarks |
| :--- | :--- | :--- |
| **Normal / Operative Delivery (Up to 2 children)** | **26 weeks** | Max 8 weeks before expected delivery date |
| **Normal / Operative Delivery (3rd child onwards)** | **12 weeks** | 6 weeks pre-delivery & 6 weeks post-delivery |
| **Miscarriage / MTP** | **6 weeks** | Calculated from the day following the event |
| **Pregnancy-related Sickness** | **30 days (1 month)** | Additional leave on medical certification |

---

### **Mnemonic to Remember ESI Maternity Durations**
**"<u>C</u>atch <u>M</u>y <u>S</u>ix!" (C-M-S)**
*   **<u>C</u>**onfinement = **26** weeks
*   **<u>M</u>**iscarriage = **6** weeks
*   **<u>S</u>**ickness = **1** month

*(Alternatively, remember the descending numbers: **26** weeks → **6** weeks → **1** month)*

---

### **Clinical & Public Health Relevance**
*   **Exclusive Breastfeeding:** The extension of maternity leave to 26 weeks (which is exactly 6 months) perfectly aligns with the WHO and National guidelines recommending **exclusive breastfeeding for the first 6 months** of life. This drastically reduces the Infant Mortality Rate (IMR) by preventing neonatal infections and malnutrition.
*   **Reduction in MMR & PNMR:** By providing paid leave and a confinement bonus (Rs. 7,500), the ESI scheme acts as a financial incentive promoting **safe institutional deliveries**, thereby directly reducing the Maternal Mortality Ratio (MMR) and Perinatal Mortality Rate (PNMR).
*   **Prevention of LBW:** Adequate rest and continuous income for nutrition during the third trimester prevent Intrauterine Growth Restriction (IUGR) and Low Birth Weight (LBW).

> [!warning] Diagram Alert
> A flowchart showing the bifurcation of the 26-week maternity leave (Max 8 weeks pre-natal and remaining post-natal) for the first two children versus the 12-week leave for the third child onwards under the ESI Act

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
