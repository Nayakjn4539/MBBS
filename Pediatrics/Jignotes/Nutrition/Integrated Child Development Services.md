---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 81
---

# Integrated Child Development Services

### Integrated Child Development Services (ICDS)

The Integrated Child Development Services (ICDS) is a flagship community-based program implemented by the Government of India that seeks to directly reach out to children below 6 years of age, pregnant women, and lactating mothers. It focuses heavily on vulnerable groups and remote areas to combat childhood undernutrition, morbidity, and mortality.

The scheme provides a converged, integrated approach to basic services delivered through community-based workers and helpers at a grassroots-level center called the Anganwadi. 

#### Core Objectives
*   To improve the nutritional and health status of children in the age group of 0–6 years.
*   To lay the foundation for proper psychological, physical, and social development of the child.
*   To reduce the incidence of mortality, morbidity, [[Immunization during illness#Malnutrition|malnutrition]], and school dropout.
*   To enhance the capability of the mother to look after the normal health and nutritional needs of the child through proper nutrition and health education.

> [!warning] Diagram Alert
> flowchart showing the delivery of the six core services of the integrated child development services program through the anganwadi center

#### The Package of Six Services
The ICDS scheme delivers a comprehensive package of six core services. 

**Mnemonic to remember the 6 services:** **ICDS ER**
*   **I** - Immunization
*   **C** - Check-ups (Health)
*   **D** - Dietary supplementation (Supplementary nutrition)
*   **S** - Schooling (Non-formal pre-school education)
*   **E** - Education (Nutrition and health)
*   **R** - Referral services

**1. Supplementary Nutrition**
*   Provided to children below 6 years of age, pregnant women, and nursing mothers to bridge the gap between the national Recommended Dietary Allowance (RDA) and actual dietary intake. 
*   Includes take-home rations and hot cooked meals provided at the Anganwadi center.
*   Provides extra rations specifically for children diagnosed with moderate acute malnutrition (MAM) to prevent them from slipping into severe malnutrition.

**2. Immunization**
*   Facilitates the immunization of pregnant women (e.g., tetanus toxoid) and infants/children against preventable diseases.
*   Operates in coordination with the [[Universal Immunization Program and NIS|Universal Immunization Program]] (UIP).

**3. Health Check-ups**
*   Includes routine healthcare for children under 6 years of age, [[antenatal care]] for expectant mothers, and [[postnatal care]] for nursing mothers.
*   Services are provided by the Auxiliary Nurse Midwife (ANM) and medical officers under the Reproductive and Child Health program.
*   Involves regular health evaluations, [[Growth and Development#Growth Monitoring|growth monitoring]], management of malnutrition, treatment of diarrhea (with ORS and zinc), deworming, and distribution of simple medicines.

**4. Non-formal Pre-school Education**
*   Directed at children aged 3 to 6 years.
*   Focuses on early childhood stimulation, joyful learning, and preparing the child for formal schooling.

**5. Nutrition and Health Education**
*   Directed towards women in the age group of 15–45 years, especially mothers.
*   Aims to promote healthy behaviors, detection and treatment of early sickness, and optimal infant and young child feeding (IYCF) practices.

**6. Referral Services**
*   During regular health check-ups and growth monitoring, sick or malnourished children are identified.
*   Children requiring advanced medical attention, such as those with complicated [[severe acute malnutrition]] (SAM), are promptly referred to the Primary Health Center (PHC) or its subcenters.

#### Norms for Supplementary Nutrition under ICDS
The nutritional norms provided under the scheme are carefully calibrated to meet the energy and protein needs of different beneficiary groups.

| Beneficiary Group | Energy (kcal/day) | Protein (g/day) |
| :--- | :--- | :--- |
| **Children (6 to 72 months)** | 500 | 12–15 |
| **Severely Malnourished Children (SAM) (6 to 72 months)** | 800 | 20–25 |
| **Pregnant women and lactating mothers** | 600 | 18–20 |

#### Role of the [[ICDS Scheme|Anganwadi Worker]] (AWW)
The Anganwadi worker is the cornerstone of the ICDS program, operating at the village level. Her key responsibilities in maternal, newborn, and child health include:
*   Providing nutrition supplements to pregnant mothers, lactating mothers, and children.
*   Facilitating antenatal checks and tracking immunization schedules.
*   Promoting optimal infant and young child feeding practices, including exclusive breastfeeding and timely complementary feeding.
*   Conducting regular growth monitoring of children by plotting their weight and height/length on standardized growth charts.
*   Managing malnourished children by identifying MAM and SAM cases, providing targeted supplementary nutrition, and arranging referrals when complications exist.
*   Conducting home visits for children aged 0–3 years (who do not actively attend the center) to provide health, nutrition, and early childhood development (ECD) counseling using specific tools.
*   Delivering non-formal pre-school education to children.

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
