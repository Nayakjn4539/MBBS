---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 230
---

# Mention the objectives of the integrated child development

### **Integrated Child Development Services (ICDS) Scheme**

#### **Objectives of the ICDS Scheme**
The ICDS scheme is one of the world's largest and most unique programs for early childhood care and development. Its primary objectives include:

1.  **Improve** the nutritional and health status of children in the age group of 0–6 years.
2.  **Psychological, physical, and social development:** To lay the foundation for the proper overall development of the child.
3.  **Reduce** the incidence of mortality, morbidity, malnutrition, and school dropouts.
4.  **Coordinate** policies and implementation effectively among the various government departments working to promote child development.
5.  **Enhance** the capability of the mother to look after the normal health and nutritional needs of her child through proper nutrition and health education.

> **Mnemonic to remember ICDS Objectives:** 
> **I** **P**repare **R**ice, **C**urry & **E**ggs!
> *   **I**mprove nutrition & health (0-6 yrs)
> *   **P**sychological & physical development
> *   **R**educe mortality & dropouts
> *   **C**oordination among departments
> *   **E**nhance mother's capability

---

#### **Services Provided by the Anganwadi Worker (AWW) at the Centre**
The Anganwadi Worker (AWW) is an honorary local community volunteer who acts as the focal point for the delivery of ICDS services. Her core responsibilities are tailored to different beneficiary groups:

##### **1. Services for Pre-School Children (3–6 Years)**
*   **Non-formal Pre-school Education:** The AWW provides early learning and pre-school education for about 3 hours a day. This ensures a joyful, stimulating environment that prepares children for primary schooling and reduces dropout rates.
*   **Supplementary Nutrition:** She organizes and distributes supplementary feeding (usually a hot cooked meal and a morning snack) to bridge the caloric and protein gap (providing around 500 kcal and 12–15g of protein per day).
*   **Growth Monitoring:** She weighs the children periodically (quarterly for 3-6 years) and plots the weight on the WHO *Road to Health* growth charts to detect growth faltering and malnutrition.
*   **Assisting in Health Services:** The AWW assists the Auxiliary Nurse Midwife (ANM) and Medical Officer (MO) in organizing immunization sessions and routine health check-ups at the center.
*   **Referral Services:** She identifies sick or severely malnourished children (in the red zone of the growth chart) and refers them to the Primary Health Centre (PHC) or Nutritional Rehabilitation Centres (NRCs).

##### **2. Services for Ante-Natal (Pregnant) Mothers**
*   **Supplementary Nutrition:** The AWW provides "Take Home Rations" (THR) delivering an additional 600 kcal and 18–20g of protein daily for 300 days a year to meet the increased demands of pregnancy.
*   **Nutrition and Health Education:** She counsels mothers during home visits and at the center regarding diet, rest, hygiene, the importance of institutional delivery, and exclusive breastfeeding.
*   **Assisting in Antenatal Care (ANC):** The AWW helps the ANM identify and register pregnant women, ensuring they receive their minimum ANC check-ups, Tetanus Toxoid (TT) immunizations, and Iron & Folic Acid (IFA) tablets.
*   **Referral Services:** Identifies high-risk pregnancies (e.g., severe anemia, short stature, pre-eclampsia) and ensures timely referral to the Medical Officer.

---

#### **Summary Table: ICDS Services by Beneficiary**

| Beneficiary Group | Specific Services Provided/Facilitated by AWW |
| :--- | :--- |
| **Pre-School Children (3–6 years)** | Non-formal pre-school education, Supplementary nutrition, Growth monitoring, Assisting in Immunization & Health check-ups, Referral services. |
| **Ante-Natal Mothers** | Supplementary nutrition (Take Home Ration), Health & Nutrition education, Assisting in ANC check-ups & TT Immunization, Referral of high-risk cases. |

---

*Clinical Relevance:*
The diligent tracking of child growth metrics and maternal health at the Anganwadi center is the backbone of combating **Protein-Energy Malnutrition (PEM)** and **Maternal Anemia** in rural India. Early detection of a flattening growth curve by the AWW allows for immediate nutritional intervention before severe malnutrition or immunodeficiency sets in, directly driving down the Under-5 Mortality Rate (U5MR). 

> [!warning] Diagram Alert
> Flowchart showing the service delivery structure of the ICDS scheme, starting from the Child Development Project Officer (CDPO) at the block level, down to the Mukhya Sevika (Supervisor), and finally branching out to the Anganwadi Worker (AWW) delivering specific health and nutrition services to mothers and children at the village level.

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
