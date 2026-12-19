---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 79
---

# SAM - under 6 months of age

### Severe Acute Malnutrition (SAM) in Children Under 6 Months of Age

[[Severe Acute Malnutrition]] (SAM) in infants under 6 months of age requires prompt recognition and a tailored management approach. Because of their physiological immaturity, specific criteria and feeding protocols differ slightly from those used for older children. 

#### Admission Criteria for Inpatient Care
Infants less than 6 months of age with SAM should be admitted for inpatient care if they present with any of the following features:
*   **Visible severe wasting** (especially in infants < 45 cm in length).
*   **Weight-for-length (W/L) < -3 Standard Deviations (SD)** (in infants > 45 cm).
*   Presence of **bipedal edema** (pitting edema).
*   The infant is **too weak to suck independently** or exhibits ineffective feeding (poor attachment, positioning, or suckling) directly observed for 15–20 minutes.
*   Recent weight loss or failure to gain weight.
*   Presence of any serious medical complication or danger sign (e.g., sepsis, [[pneumonia]], severe dehydration).
*   Any medical or social issue requiring detailed assessment or support (e.g., disability in the infant, depression of the caregiver, or adverse social circumstances).

*(Note: Mid-upper arm circumference (MUAC) is not used as a diagnostic criterion for SAM in infants under 6 months of age).*

#### General Medical Management
The general medical care for complications is similar to that of older children, with a strong emphasis on treating potential underlying infections.
*   **Inpatient Care:** Admitted infants should receive **parenteral antibiotics** to treat possible sepsis and targeted therapy for other identified complications (like [[tuberculosis]], [[HIV  AIDS|HIV]], or surgical conditions).
*   **Outpatient Care:** Infants with uncomplicated SAM who are not admitted should be prescribed a course of broad-spectrum oral antibiotics, such as **[[amoxicillin]]**.
*   Assessment and support for the physical and mental health of the mother or caregiver are crucial components of the care plan.

#### Feeding Management and Nutritional Rehabilitation
The absolute priority in this age group is to establish, re-establish, or augment effective **exclusive breastfeeding**. 

**1. Initial Refeeding (Acute Phase)**
*   Mothers must be supported to breastfeed. If the infant is not breastfed, active support should be provided for **relactation**.
*   Use the **supplemental sucking technique** to augment enteral breast milk intake. This technique encourages the infant to suckle at the breast while receiving supplementary milk via a fine tube, stimulating maternal milk production. This is withdrawn once breast milk output is adequate and the infant shows steady weight gain.
*   If supplementary feeds are required, **expressed breast milk** is the first choice. If unavailable, commercial infant formula or a starter diet like the **F-75 diet** (without cereals) can be used.
*   *Crucial Precaution:* **Never give undiluted catch-up diets (like the F-100 diet)** during this phase. Due to the infant's renal immaturity, it presents a high renal solute load and carries a significant risk of **hypernatremic dehydration**. If F-100 must be used, it must be further diluted by adding 30% extra water (e.g., diluted in 135 mL of water instead of the standard 100 mL).

**2. Rehabilitation Phase**
*   Continue to prioritize breastfeeding. 
*   If there is absolutely no prospect of breastfeeding, the infant should be provided with appropriate replacement feeds (e.g., generic infant formula) along with counseling to ensure safe and hygienic preparation.

#### Criteria for Discharge to Outpatient Care
An infant under 6 months admitted for SAM can be safely transferred to outpatient/home-based care when the following criteria are met:
*   All clinical conditions and medical complications, including bipedal edema, have completely resolved.
*   The infant is clinically well, alert, and has a good appetite.
*   **Satisfactory weight gain** is achieved on either exclusive breastfeeding or replacement feeding. This is defined as weight gain above the median of WHO growth velocity standards or **> 5 g/kg/day for at least 3 consecutive days**.
*   The infant has been checked for due immunizations and other routine interventions.

**Post-Discharge Advice:**
*   Continue exclusive breastfeeding. 
*   If formula or animal milk is the only option, advise giving it undiluted using a **cup and spoon** (avoid bottle feeding).
*   Ensure that the mother receives adequate nutritional supplements.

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
