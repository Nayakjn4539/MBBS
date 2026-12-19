---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Care, Preconceptional Counseling And Care
up: 70
---
# Advice to the Patient
### Preconceptional Counseling and Advice
The primary goal of preconceptional care is to optimize the health of the mother before pregnancy to ensure improved reproductive outcomes and minimize maternal and fetal complications. The counseling should be provided by primary health care providers, and if necessary, a multidisciplinary team involving an obstetrician, physician, and geneticist.
#### General Health and Lifestyle Optimization
*   **Weight Management**: Optimizing weight in overweight and obese women significantly reduces the risks of [[neural tube defects]], preterm delivery, gestational diabetes mellitus, [[cesarean section]], and hypertensive disease.
*   **Smoking Cessation**: Patients must be strictly advised to stop smoking, as it prevents smoking-associated preterm birth and low birth weight.
*   **Alcohol Elimination**: Complete cessation of alcohol use before and during pregnancy is essential to prevent fetal alcohol syndrome and other alcohol-related birth defects. 
#### Immunization and Supplements
*   **Vaccinations**: Offer rubella vaccination and hepatitis B immunization in non-immune women. This effectively protects the fetus against [[congenital rubella syndrome]].
*   **Folic Acid Supplementation**: Advise the patient to take 400 mcg to 1 mg of [[Folic Acid|folic acid]] daily. In high-risk women (e.g., previous history of affected child, or taking specific antiepileptic drugs), a higher dose of 4 mg per day should be started 4 weeks prior to conception and continued up to 12 weeks of pregnancy to prevent neural tube defects.
#### Medication Review
*   Assess all prescribed and over-the-counter medications using the FDA safety rating system (Categories A, B, C, D, and X). 
*   If a woman intends to conceive while taking [[teratogenic drugs]] for a known medical disorder, the medication must be switched to a safer alternative that is either non-teratogenic or poses a lesser degree of risk.

> [!warning] Diagram Alert
> Flowchart depicting the stepwise approach to preconceptional counseling, evaluating lifestyle, immunizations, and teratogenic drug review

---
### Antenatal Advice to the Patient
Antenatal advice is aimed at maintaining maternal health, supporting optimal fetal growth, and preparing the mother for a safe delivery. At the first and subsequent antenatal visits, comprehensive guidance must be provided both verbally and supported by written information (leaflets, brochures).
#### Dietary and Nutritional Advice
A balanced maternal diet is crucial. The daily nutritional requirements increase to meet the metabolic demands of the growing fetus, placenta, and maternal tissues. 
*   **Caloric Intake**: An additional 350 kcal/day is recommended throughout the pregnancy for a woman with a sedentary lifestyle.
*   **Dietary Composition**: The diet should be rich in fiber, with approximately 50% carbohydrates, 20% protein, and 30% fat (saturated fat <10%).
*   **Symptom Management**: To manage morning sickness or [[hyperemesis gravidarum]], the patient is advised to consume dry snacks, low-fat and bland meals, and oral fluids containing lemon or mint in small quantities at frequent intervals. Spicy and fatty foods should be avoided.

| Nutritional Component | Daily Requirement in Pregnancy |
| :--- | :--- |
| **Total Weight Gain** | Approximately 11 kg |
| **[[Calcium]]** | 1000 mg/day |
| **[[Iodine]]** | 250 mcg/day |
| **[[Iron]]** | 40 mg/day (routine); 60-120 mg/day elemental iron for [[Definition and Classification of Anemia\|anemia]] treatment/prophylaxis |
| **Folic Acid** | 400 - 500 mcg/day |

#### Routine Lifestyle modifications
*   **Exercise and Work**: Moderate physical exercise is encouraged. Women with uncomplicated pregnancies can continue their routine work, provided it does not involve heavy physical exertion or exposure to teratogens. 
*   **Travel**: Pregnant women can travel but should take precautions against prolonged immobilization.
*   **Intercourse**: Sexual intercourse is generally safe but should be avoided if there are complications like threatened abortion, [[placenta previa]], or [[premature rupture of membranes]].
#### Management of Minor Ailments
*   **[[Minor Ailments During Pregnancy#Pedal Edema|Pedal Edema]]**: It is a common physiological change. The patient should be reassured that it requires no medical treatment and subsides with adequate rest. Diuretics must never be prescribed for physiological edema.
*   **[[Sexually Transmitted Diseases|Vaginal Discharge]]**: For physiological leukorrhea, the patient is advised to maintain local cleanliness. If the discharge is associated with infection (e.g., [[Trichomonas vaginalis]] or [[Candida albicans]]), appropriate antimicrobial therapy is prescribed.
#### Warning Signs to Report
Patients must be explicitly counseled to immediately report the occurrence of:
*   Vaginal bleeding ([[Antepartum hemorrhage]])
*   Reduced or absent fetal movements
*   Leakage of watery fluid per vagina (Premature rupture of membranes)
*   Severe headache, blurring of vision, or epigastric pain (signs of severe [[pre-eclampsia]])

> **Mnemonic for Antenatal Advice: "A B C D E"**
> **A** - Avoid alcohol, smoking, and teratogenic drugs
> **B** - Balanced Diet and Breast care
> **C** - Calcium and Counseling
> **D** - Danger signs to report (bleeding, reduced fetal movements)
> **E** - Exercise, Elevation of legs (for edema)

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
