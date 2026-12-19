---
status: pending
tags: []
subject: Obstetrics
topic: Population Dynamics And Control Of Conception
up: 258
---

# Perinatal Mortality

### Definition and Criteria of Perinatal Mortality

Perinatal mortality refers to the death of fetuses or newborns during the late stages of pregnancy, during the process of labor, or within the first week of life. 

The precise parameters defining this period include:
*   **Standard Definition (International Comparison):** Deaths among fetuses weighing **1000 g or more** at birth (which generally corresponds to a Gestational age of 28 weeks) who die before or during delivery, or within the first 7 days following delivery.
*   **[[World Health Organization#World Health Organization|World Health Organization]] (WHO) Extended Limit:** The WHO has lowered the limit of viability to a fetus weighing **500 g** (corresponding to a Gestational age of 22 weeks) or a body length of 25 cm crown-heel. However, to maintain accuracy in developing countries where extreme prematurity is under-reported, the 1000 g limit is predominantly used for international comparisons.

### Calculation of Perinatal Mortality Rate (PMR)

The Perinatal mortality rate is a vital demographic and health index, expressed as the number of perinatal deaths per 1000 total births. 

The standard formula for calculating PMR is:
**PMR** = [ (Late fetal deaths â‰¥ 28 weeks gestation) + (Early [[Still births and Neonatal deaths#Neonatal Deaths|neonatal deaths]] within first 7 days) ] / [ (Total live births) + (Late fetal deaths â‰¥ 28 weeks gestation) ] Ã— 1000.

> [!warning] Diagram Alert
> flowchart illustrating the components and formula of the perinatal mortality rate calculation including fetal deaths and early neonatal deaths divided by total births

### Epidemiological Significance

The Perinatal mortality rate closely mirrors the overall quality, standard of medical care, and effectiveness of social and public health measures within a society. 
*   In developing countries, high perinatal deaths are primarily driven by factors such as unregulated fertility, lack of trained birth attendants, inadequate [[Antenatal care]], and unsafe abortion practices.
*   Global socio-demographic goals, such as the Millennium Development Goals (MDG 4 & 5), specifically target the reduction of the perinatal death rate to **below 30 per 1000 births**, coupled with achieving 100% deliveries conducted by a skilled birth attendant.

### Major Causes and Proven Interventions

Understanding the primary etiologies behind Perinatal mortality is crucial for implementing life-saving interventions. 

| Etiology / Cause | Percentage (%) | Proven Interventions and Management |
| :--- | :--- | :--- |
| **Infection** | 33% | Strict infection control, promotion of exclusive breastfeeding, ensuring neonatal warmth, and timely referral to a special care unit. |
| **Birth asphyxia and Trauma** | 28% | Delivery conducted by a skilled birth attendant, effective management of obstetric complications, and immediate neonatal resuscitation. |
| **Preterm birth and Low birth weight** | 24% | Effective antenatal screening, use of antenatal corticosteroids for lung maturity, and intensive neonatal care. |
| **Congenital malformations** | 15% | [[Anencephaly#Prenatal Diagnosis\|Prenatal diagnosis]], detailed anomaly screening, and genetic counseling. |

*Mnemonic to remember the major causes of Perinatal Mortality:*
**I B**et **P**remature **C**hildren cry 
(**I**nfection, **B**irth asphyxia/trauma, **P**reterm/LBW, **C**ongenital malformations).

### Specific Obstetric Conditions Increasing Perinatal Risk

Several high-risk maternal and placental conditions drastically elevate the risk of perinatal death:
*   **Twin-to-twin transfusion syndrome (TTTS):** Associated with a massive perinatal mortality rate of about **70%** due to vascular anastomoses causing severe volume imbalances (congestive heart failure in the recipient, hypoxia in the donor).
*   **[[Placenta previa]]:** Perinatal mortality ranges from **10-25%** in these cases. The primary causes of death are prematurity, [[hypoxia]]/asphyxia from maternal hemorrhage, and associated Congenital malformations.
*   **[[Diabetes Mellitus]]:** The overall perinatal mortality is increased 2 to 3 times in diabetic mothers. The neonatal deaths in these cases are principally triggered by [[Hypoglycemia in neonate|hypoglycemia]], [[respiratory distress syndrome]], [[polycythemia]], and severe [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] (jaundice).

### Prevention and Population Dynamics Strategies

Addressing Perinatal mortality requires an integrated approach focusing on Population dynamics and maternal-child health:
1.  **Family planning services:** Educating the community to utilize Control of conception and family planning methods prevents unwanted pregnancies, optimizes birth spacing, and directly lowers both maternal and perinatal mortality.
2.  **Community Education:** Encouraging the utilization of available maternity and Child health care services significantly impacts early detection of high-risk factors.
3.  **Institutional Deliveries:** Ensuring all women have access to emergency obstetric care and a skilled birth attendant during labor reduces asphyxia and trauma-related deaths.
4.  **Clinical Audits and Research:** Continued demographic studies, regular clinico-pathological interdepartmental meetings, and autopsy studies of all perinatal deaths help identify systemic failures and improve future care protocols.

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
---
