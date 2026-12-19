---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 80
---

# Preventing Undernutrition

[[Undernutrition]] is a multifactorial condition requiring a multisectoral approach for effective prevention. Preventive measures must be implemented at both the individual and societal levels, supported by robust national health programs.

> [!warning] Diagram Alert
> flowchart illustrating the multi-level determinants of undernutrition and corresponding preventive strategies at the individual, societal, and programmatic levels

#### 1. Individual Level Actions
Preventing undernutrition requires targeted actions across the entire life cycle, focusing primarily on mothers, infants, and adolescent girls.

**Actions for the Mother**
*   **Optimal Timing and Spacing:** Encourage childbirth after 20 years of age and ensure adequate spacing between pregnancies.
*   **Family Planning:** Limit family size (e.g., no more than 2 children) to ensure adequate resources and care per child.
*   **Antenatal Care:** Ensure regular antenatal checks as per national program guidelines.
*   **Maternal Nutrition:** Provide additional food and [[Vitamins|micronutrients]] during pregnancy, specifically iron and folic acid to maintain good [[hemoglobin]] levels and prevent maternal anemia.

**Actions for the Child**
*   **Optimal Breastfeeding:** 
    *   Initiate breastfeeding within one hour of birth.
    *   Ensure **exclusive breastfeeding** for the first 6 months of life.
    *   Continue breastfeeding alongside complementary foods until 2 years of age or beyond.
*   **Care for Vulnerable Infants:** Provide special support to low birth weight babies (LBW) through supported breastfeeding and [[kangaroo mother care]] (KMC).
*   **Complementary Feeding:** Introduce appropriate complementary feeding at exactly 6 months of age. Ensure the intake of food is balanced, energy-dense, and of high quality.
*   **Infection Control & Hygiene:** 
    *   Promote strict hygiene and handwashing.
    *   Ensure full [[Influenza#Immunization|immunization]], particularly against [[measles]], [[tuberculosis]] (BCG), rotavirus, *Hemophilus influenzae*, and pneumococcal disease.
    *   Promptly treat [[Epidemiology & control of acute diarrheal disease|diarrhea]] with [[Common homemade oral rehydration solution\|oral rehydration solution]] (ORS) and [[National Diarrhoeal Disease Control Programme#Zinc Supplementation|zinc supplementation]].
    *   Promptly treat [[pneumonia]] and other childhood illnesses to prevent the vicious cycle of infection and weight loss.
*   **Monitoring:** Regular [[Growth and Development#Growth Monitoring|growth monitoring]] and periodic health checks to detect early growth faltering.

**Actions for Adolescent Girls**
*   **Nutritional Support:** Ensure optimum nutrition during the adolescent growth spurt.
*   **Education:** Provide education on parenting and mothercraft.
*   **Delaying Marriage:** Advocate for marriage only after 18 years of age.

#### 2. Society Level Actions
Societal interventions aim to alter the basic and underlying determinants of poor health and malnutrition.
*   **Environmental Health:** Ensure access to safe drinking water and sanitation.
*   **Food Security:** Ensure food security at the household level and promote nutrition-promoting agriculture.
*   **Women's Empowerment & Education:** Promote the education of both women and men, leading to higher income, social equity, and general women empowerment.
*   **Maternal Support Systems:** 
    *   Provide maternity and childcare leave to enable women to adequately breastfeed and care for infants.
    *   Establish crèches for the children of working women.
    *   Promote breastfeeding support at the workplace.
    *   Provide cash support to pregnant and lactating women.

#### 3. National Health Programs for Prevention
A major pillar for the prevention of undernutrition in India is the **[[Integrated Child Development Services]] (ICDS)** scheme.

**Integrated Child Development Services (ICDS)**
The [[ICDS Scheme|ICDS]] program targets children below 6 years of age (especially from vulnerable groups and remote areas), pregnant women, and lactating mothers. Services are delivered at the community level through centers called the **Anganwadi**, managed by an Anganwadi worker (AWW).

*Mnemonic to remember the 6 core services of ICDS:* **SHRINE**
*   **S**upplementary nutrition
*   **H**ealth check-ups
*   **R**eferral services
*   **I**mmunization
*   **N**on-formal preschool education
*   **E**ducation on nutrition and health

**Details of ICDS Services:**
1.  **Supplementary nutrition**: Provided to mothers and children to bridge the caloric and protein gap.
2.  **Immunization**: Facilitation of vaccination for pregnant women and infants.
3.  **Nonformal preschool education**: Early childhood stimulation and learning.
4.  **Health check-ups**: Antenatal care for expectant mothers, postnatal care for nursing mothers, and healthcare for children <6 years (including regular health check-ups, growth monitoring, treatment of diarrhea, deworming, and distribution of simple medicines).
5.  **Referral services**: Sick or malnourished children identified during growth monitoring are referred to the primary health center (PHC).
6.  **Nutrition and health education**: Educating mothers on healthy behaviors, detection of sickness, and proper feeding practices.

**Norms for Supplementary Nutrition in ICDS**
| Beneficiaries | Energy (kcal/day) | Protein (g/day) |
| :--- | :--- | :--- |
| **Children (6 to 72 months)** | 500 | 12–15 |
| **[[Severe acute malnutrition]] (SAM) (6 to 72 months)** | 800 | 20–25 |
| **Pregnant women and lactating mothers** | 600 | 18–20 |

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
