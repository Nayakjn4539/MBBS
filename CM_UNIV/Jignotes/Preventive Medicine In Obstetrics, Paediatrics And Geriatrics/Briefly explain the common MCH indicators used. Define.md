---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 298
---

# Briefly explain the common MCH indicators used. Define

### Common Maternal and Child Health (MCH) Indicators

MCH indicators are vital statistical measures used to assess the health status of mothers and children, the socio-economic development of a community, and the effectiveness of health care delivery systems. 

**Mnemonic to remember common MCH Indicators:** 
*“**M**others **P**rotect **N**ewborn **I**nfants **U**ntil **C**hildhood”*
*   **M** = **M**aternal Mortality Ratio (MMR)
*   **P** = **P**erinatal Mortality Rate (PMR)
*   **N** = **N**eonatal Mortality Rate (NMR)
*   **I** = **I**nfant Mortality Rate (IMR)
*   **U** = **U**nder-5 Mortality Rate (U5MR)
*   **C** = **C**hild Survival Rate

| MCH Indicator | Description |
| :--- | :--- |
| **Maternal Mortality Ratio (MMR)** | Number of maternal deaths (during pregnancy, childbirth, or within 42 days of delivery) per 100,000 live births. |
| **Perinatal Mortality Rate (PMR)** | Late foetal deaths (≥28 weeks gestation) + early neonatal deaths (first 7 days of life) per 1,000 live births. |
| **Neonatal Mortality Rate (NMR)** | Deaths of children under 28 days of age per 1,000 live births. |
| **Post-Neonatal Mortality Rate** | Deaths of children between 28 days and 1 year of age per 1,000 live births. |
| **Infant Mortality Rate (IMR)** | Deaths of children under 1 year of age per 1,000 live births. |
| **Under-5 Mortality Rate (U5MR)** | Number of deaths of children under 5 years of age per 1,000 live births. |
| **Child Survival Rate/Index** | Calculated as (1000 - U5MR) / 10. Indicates the percentage of children who survive to the age of 5 years. |

---

### Definition of Perinatal Mortality

**Perinatal Mortality** includes both late foetal deaths (stillbirths) and early neonatal deaths. The perinatal period is anatomically and physiologically defined as the period lasting from the **28th week of gestation** (or foetus weighing >1000 grams) to the **7th completed day of life** after birth. 

**Formula:**
> ***Perinatal Mortality Rate (PMR)*** = *[(Late foetal deaths ≥ 28 weeks gestation) + (Early neonatal deaths in the first week)] / (Total live births in the same year) × 1000*

*Clinical Relevance:* PMR is considered a highly sensitive yardstick to evaluate the quality of combined obstetric (maternal) and paediatric (newborn) care before and around the time of birth. 

> [!warning] Diagram Alert
> A timeline flowchart illustrating the Perinatal Period: starting at 28 weeks of gestation, marking the event of Birth, and ending at 7 days of life, highlighting Late Foetal Deaths and Early Neonatal Deaths

---

### Services to be Strengthened to Bring Down Perinatal Mortality

To effectively reduce perinatal mortality, health services must be strengthened across the entire continuum of care—from pre-conception to the postnatal period.

**1. <u>Antenatal Services (Care During Pregnancy)</u>**
*   **Early Registration & Regular Check-ups:** Ensure minimum 4 ANC visits for early detection of complications.
*   **High-Risk Pregnancy Management:** Identify and promptly treat maternal conditions like pregnancy-induced hypertension (PIH), diabetes, and severe anaemia.
*   **Nutritional Supplementation:** Universal distribution of Iron and Folic Acid (IFA) and calcium tablets.
*   **Immunization:** Tetanus Toxoid (TT) immunization to prevent neonatal tetanus. 

**2. <u>Intranatal Services (Care During Childbirth)</u>**
*   **Institutional Deliveries:** Promote schemes like *Janani Suraksha Yojana (JSY)* and *Janani Shishu Suraksha Karyakram (JSSK)* to increase childbirths in equipped health facilities.
*   **Skilled Birth Attendance:** Ensure deliveries at home or institutions are conducted by trained personnel adhering to the "**5 Cleans**" (clean hands, clean surface, clean blade, clean cord tie, clean cord stump).
*   **Emergency Obstetric Care (EmOC):** Strengthen First Referral Units (FRUs) for surgical interventions (e.g., Caesarean sections) and prompt management of obstetric emergencies.

**3. <u>Neonatal Services (Care After Birth)</u>**
*   **<u>Essential Newborn Care (ENC)</u>:** Immediate clearing of the airway, delayed cord clamping, and prevention of hypothermia using the *Warm Chain*.
*   **Neonatal Resuscitation:** Train healthcare providers in basic newborn resuscitation under the *Navjaat Shishu Suraksha Karyakram (NSSK)*.
*   **Kangaroo Mother Care (KMC):** Promote skin-to-skin contact for low-birth-weight and premature infants to maintain body temperature and encourage bonding.
*   **Facility-Based Newborn Care:** Upgrade infrastructure by establishing Newborn Care Corners (NBCC) at all delivery points, Newborn Stabilization Units (NBSU) at CHCs, and Special Newborn Care Units (SNCU) at district hospitals.
*   **Home-Based Newborn Care (HBNC):** Empower ASHAs to conduct sequential home visits (on days 3, 7, 14, 21, 28, and 42 for institutional deliveries) to detect early danger signs like sepsis and ensure timely referral.

**4. <u>Family Planning & Education Services</u>**
*   **Birth Spacing:** Counsel couples to maintain a minimum inter-pregnancy interval of 2-3 years.
*   **Timing of Births:** Advise women with pre-existing medical problems or those in high-risk age groups (below 19 or above 35 years) to avoid or delay pregnancy until health improves.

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
