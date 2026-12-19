---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.6
Date: 2026-06-19
Time: 20:38
video link:
---
# Janani Suraksha Yojana (JSY)
**Launch Date:** 12th April 2005. **Ministry/Sponsor:** 100% Centrally Sponsored Scheme operating under the National Rural Health Mission (NRHM). It is a modification of the former _National Maternity Benefit Scheme_.

### **Aims and Objectives**
- To reduce **Maternal Mortality Ratio (MMR)** and **Neonatal/Infant Mortality Rate (NNMR/IMR)**.
- To promote and increase **institutional deliveries** among pregnant women, with a special focus on women from Below Poverty Line (BPL) families.

> **Mnemonic for Key Features of JSY: "CASH"**
> - **C**entrally sponsored (100% funded)
> - **A**SHA acts as the vital link
> - **S**afe institutional delivery is the main goal
> - **H**igh and Low performing states have different eligibility criteria

### **Target Beneficiaries and Eligibility Criteria**

The scheme categorizes states into **Low Performing States (LPS)** (states with low institutional delivery rates, such as UP, Uttarakhand, MP, Jharkhand, Bihar, Rajasthan, Chhattisgarh, Odisha, Assam, and J&K) and **High Performing States (HPS)** (all remaining states).

- **In Low Performing States (LPS):**
    - **All pregnant women**, including those from SC/ST families, delivering in government health centres or accredited private institutions.
    - There is **no restriction** regarding age or the number of children/birth order.
    - The benefit is extended up to the 3rd child if the mother voluntarily chooses to undergo sterilization immediately after delivery in the same health facility.
- **In High Performing States (HPS):**
    - Benefits are restricted to **BPL pregnant women** (aged 19 years and above) and **SC/ST pregnant women**.
    - Benefits are limited to the first **two live births** only.

### **Cash Assistance and Incentives Package**
Cash assistance is provided to both the mother and the ASHA worker. Payments are securely disbursed via **Direct Benefit Transfer (DBT)** into Aadhaar-linked bank accounts.

|Category|Area|Mother's Package (₹)|ASHA's Package (₹)|Total Package (₹)|
|:--|:--|:--|:--|:--|
|**LPS**|Rural|1400|600|2000|
|**LPS**|Urban|1000|400|1400|
|**HPS**|Rural|700|600|1300|
|**HPS**|Urban|600|400|1000|
**Breakdown of the ASHA Incentive:**
- **Rural (₹600):** ₹300 for the Antenatal Care (ANC) component + ₹300 for accompanying the pregnant woman to the institution for delivery.
- **Urban (₹400):** ₹200 for the ANC component + ₹200 for accompanying the pregnant woman to the institution for delivery.

### **Role of ASHA**
The Accredited Social Health Activist (ASHA) operates as the vital link between poor pregnant women and the public health sector. Her duties under JSY include:
1. **Tracking and Escorting:** She is responsible for mobilizing pregnant women, making institutional ANC and PNC available, and physically escorting them to the health centre for delivery.
2. **Incentive Milestone:** The ASHA receives her financial incentive only _after_ completing her postnatal visit and ensuring that the newborn has received BCG immunization.

### **Other Important Provisions**
- **Home Deliveries:** BPL pregnant women who prefer to deliver at home (in both LPS and HPS) are entitled to a flat cash assistance of **₹500 per delivery**, regardless of their age or the number of children.
- **Caesarean Section & Obstetric Complications:** The scheme subsidizes the cost of Caesarean sections and the management of obstetric complications by providing up to **₹1500 per delivery** to government institutions that do not have government specialists in position.

### **Clinical & Public Health Relevance**
JSY tackles the "Three Delays" of maternal mortality by eliminating financial barriers to seeking care. By incentivizing institutional deliveries, the scheme ensures that deliveries are conducted by **Skilled Birth Attendants (SBAs)** in facilities equipped with **Essential Obstetric Care (EmOC)**. This dramatically cuts down deaths due to leading intrapartum complications such as postpartum hemorrhage, obstructed labor, and perinatal asphyxia.

---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
