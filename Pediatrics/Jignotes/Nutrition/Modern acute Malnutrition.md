---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 74
---

# Modern acute Malnutrition

### Moderate Acute Malnutrition (MAM)

Moderate Acute Malnutrition (MAM) is a critical stage of [[undernutrition]] that makes up the greatest portion of malnourished children globally. It accounts for greater than 80% of malnutrition-associated deaths. Intervening at this stage at the community level is vital to prevent the child from deteriorating into the life-threatening state of [[Severe Acute Malnutrition]] (SAM).

#### Definition and Diagnostic Criteria
In children aged 6 to 60 months, Moderate Acute Malnutrition is defined using age-independent [[Assesment of Physical Growth#Anthropometric Parameters|anthropometric parameters]] compared to WHO growth standards:
*   **Weight for height (or length):** Between âˆ’2 and âˆ’3 [[Community Medicine/Jignotes/HEALTH INFORMATION & BASIC MEDICAL STATISTICS/Standard deviation]] scores (Z-score), OR 70-79% of the expected weight for height.
*   **[[Normal Growth\|Mid-Upper Arm Circumference]] (MUAC):** Between 11.5 cm and 12.5 cm (115 mm to 125 mm).
*   **Absence of bipedal edema:** There must be no [[edema]] (if edema is present, it is automatically classified as SAM).

#### Difference Between MAM and SAM
It is essential to distinguish between MAM and SAM to determine the need for hospitalization versus home-based management. 

| Features | Moderate Acute Malnutrition (MAM) | Severe Acute Malnutrition (SAM) |
| :--- | :--- | :--- |
| **Edema** | Absent | Present |
| **Weight for height** | 70-79% (Z score between âˆ’2 SD and âˆ’3 SD) | <70% (Z score <âˆ’3 SD) |
| **Mid-Upper Arm Circumference** (6-60 months) | 11.5 cm - 12.5 cm | <11.5 cm |

#### Management of Moderate Acute Malnutrition
Unlike SAM which often requires inpatient stabilization, children with MAM can be effectively managed at home with targeted nutritional rehabilitation and active monitoring.

**1. Nutritional Therapy and Dietary Modifications**
The mainstay of treatment is the provision of adequate amounts of [[Protein|protein]] and [[energy]] using locally available, nutrient-rich home foods.
*   **Caloric requirement:** Approximately 150 kcal/kg/day should be provided. Alternatively, an additional 25 kcal/kg/day over the baseline maintenance can be given.
*   **Protein requirement:** Provide 3 g/kg/day of high-quality protein.
*   **Frequency of feeding:** Because [[Carbohydrates|carbohydrate]] energy sources can be bulky, frequent feeding (6 to 7 times per day) is required to meet the high energy intakes.
*   **Enhancing Energy Density:** The nutrient value and energy density of home food should be increased by adding oil or ghee (fat). 
*   **Food Preparation Techniques:** Utilizing amylase-rich food (ARF), sprouting, and malting (overnight soaking of grains) helps make the food easily digestible and nutrient-dense. 
*   **Food Sources:** Animal-source foods (like [[milk]] and eggs) are excellent for providing essential [[amino acids]]. For plant-source foods, a combination of cereals and legumes provides good quality proteins, though anti-nutrients (like phytates and tannins) should be minimized as they limit the absorption of [[Vitamins|micronutrients]].

**2. Micronutrient Supplementation**
Adequate vitamins and minerals must be provided for the proper duration to support catch-up growth and immune function.

**3. Government Interventions**
In India, the [[Integrated Child Development Services]] ([[ICDS Scheme|ICDS]]) program plays a crucial role by providing an extra ration (supplementary nutrition) for children identified with MAM. 

> [!warning] Diagram Alert
> Flowchart detailing the community-based screening, dietary intervention, and follow-up protocol for a child diagnosed with Moderate Acute Malnutrition

#### Follow-Up and Monitoring
Regular follow-up is necessary to ensure the child is gaining weight and responding to the dietary interventions.
*   **Timing:** Follow-up is typically scheduled after 30 days.
*   **Assessment at Follow-up:** 
    *   Assess the child's feeding practices again and counsel the mother or caregiver accordingly.
    *   Measure the weight and MUAC to evaluate if the child is feeding well and gaining weight regularly.
    *   Continue monitoring until the child's weight for height reaches âˆ’2 Z-scores or more, or the MUAC is 12.5 cm (125 mm) or more. 

> **Mnemonic Tip:** To remember the parameters for MAM, think of the **"In-Between" State**: 
> *   **M**UAC: **11.5 to 12.5** (In between severe and normal)
> *   **A**ssessment: Z-score **-2 to -3** (In between severe and normal)
> *   **M**anagement: At home with **150** kcal/kg & **3**g protein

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
