---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 432
---

# Name two social security schemes implemented in Tami Nadu

### **Social Security Schemes Implemented in Tamil Nadu**

Here are the prominent social security and welfare schemes operating in Tamil Nadu, designed to protect vulnerable populations and promote health and well-being:

| **Name of the Scheme** | **Target Beneficiaries** | **Key Benefits / Provisions** |
| :--- | :--- | :--- |
| **Dr. Muthulakshmi Reddy Scheme** | Pregnant Women & Newborns | Financial assistance of **₹ 18,000** provided in 4 installments, starting from pregnancy registration up to the 9-month vaccination of the baby. |
| **Chief Minister’s Noon Meal Program** | School-going Children | Provides at least one nourishing meal per day to improve nutrition, enhance school admissions, and retain students. |
| **Employees' State Insurance (ESI) Scheme** | Industrial Workers & their Dependents | Comprehensive social security providing full medical care, sickness benefits, maternity benefits, and disablement benefits. |

#### **1. Dr. Muthulakshmi Reddy Maternity Benefit Scheme**
*   **Core Objective:** Aims to reduce maternal and neonatal mortality by providing financial support to pregnant women, ensuring they receive adequate rest, nutrition, and timely medical interventions.
*   **Service Delivery:** The cash assistance of ₹ 18,000 is systematically disbursed in four phases to encourage institutional tracking—from the initial registration of the pregnancy right up to the completion of the 9-month vaccination schedule for the infant.

#### **2. Chief Minister’s Noon Meal Program (Mid-Day Meal Programme)**
*   **Core Objective:** Originally launched to combat classroom hunger, improve the nutritional status of children, and simultaneously increase school enrolment and literacy rates.
*   **Historical Significance:** This highly successful nutritional and social security intervention was **first started in Tamil Nadu** before being adapted nationwide as the Mid-Day Meal Programme.

#### **3. Employees' State Insurance (ESI) Scheme**
*   **Core Objective:** To protect employees against the fear of economic, physical, or social ruin during times of illness, maternity, or employment injury. 
*   **Implementation:** While enacted by the Central Government, it is implemented across 35 States and Union Territories, effectively functioning as a major social security net for industrial and commercial workers in Tamil Nadu.

---

### **Mnemonic to Remember!**

To easily recall the major social security schemes operating in Tamil Nadu, just remember that the government provides **M.E.D.**ical and social support:

👉 **M.E.D.**
*   **M** = **M**id-Day Meal Programme (*Chief Minister's Noon Meal*)
*   **E** = **E**mployees' State Insurance (*ESI*) Scheme
*   **D** = **D**r. Muthulakshmi Reddy Scheme

---

### **Clinical & Social Relevance**
The implementation of social security schemes forms the fundamental bedrock of a **_Welfare State_**. In Community Medicine, these schemes are practical applications of *Social Therapy* and *Primary Prevention*. 
*   By preventing catastrophic health expenditures and compensating for wage loss, schemes like the *Dr. Muthulakshmi Reddy Scheme* directly combat the "three enemies of man—poverty, ignorance, and ill-health". 
*   Ensuring maternal nutrition and institutional monitoring drastically cuts down the incidence of Low Birth Weight (LBW), Maternal Mortality Ratio (MMR), and Infant Mortality Rate (IMR).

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
