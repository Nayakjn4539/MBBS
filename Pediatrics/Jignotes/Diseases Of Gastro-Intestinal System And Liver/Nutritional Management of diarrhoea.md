---
status: pending
tags: []
subject: Pediatrics
topic: Diseases Of Gastro-Intestinal System And Liver
up: 269
---

# Nutritional Management of diarrhoea

### Nutritional Management of Diarrhea

The cornerstone of treating both acute diarrhea and persistent diarrhea is the prevention of dehydration alongside the maintenance of adequate enteral feeding. Continued feeding during a diarrheal episode aids in the recovery of the [[intestinal mucosa]], prevents [[Immunization during illness#Malnutrition|malnutrition]], and supports normal weight gain. 

#### General Principles of Nutritional Management
*   **Continued Feeding:** Fasting or bowel rest is contraindicated. Enteral feeding should be resumed as soon as rehydration is completed (usually within 4 hours). 
*   **Energy and Protein Requirements:** The diet should aim to provide an energy density of approximately **1 kcal/g**, targeting a minimum energy intake of **100 kcal/kg/day** and a protein intake of **2–3 g/kg/day**.
*   **Catch-up Growth:** After the diarrhea stops, the child should be provided with **one extra meal than usual each day for at least 2 weeks** to compensate for nutrient losses and facilitate catch-up growth.
*   **Hydration:** [[Common homemade oral rehydration solution|Oral rehydration solution]] ([[Acute Diarrhoeal Diseases\|ORS]]) and other appropriate home fluids (soup, rice water, yoghurt drinks) must be given to replace ongoing losses.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise dietary approach for acute versus persistent diarrhea based on age and feeding status

#### Feeding Strategies Based on Age and Diet

**1. Exclusively Breastfed Infants**
*   **Breastfeeding** must never be interrupted. The mother should be encouraged to breastfeed more frequently and for longer durations at each feed.
*   Breast milk provides superior nutrition, enhances the immune response, and helps repair the gut epithelium.
*   If the infant requires ORS, it should be given between breastfeeds.

**2. Formula-Fed or Animal-Milk-Fed Infants**
*   Infants who are not breastfed should receive their usual milk feed or infant formula at least every 3 hours.
*   In most cases, children tolerate [[lactose]]-containing diets well during acute episodes. 
*   Routine withdrawal of milk and replacement with expensive lactose-free formula is unnecessary and not recommended.

**3. Older Infants and Children (≥6 months)**
*   Children already taking solid or semi-solid foods should be given easily digestible, energy-rich foods.
*   Recommended foods include cereals, legumes, cooked vegetables, and mashed fruits like banana.
*   Mixing milk with cereals can help reduce the overall lactose load if lactose intolerance is suspected (lactose loads >5 g/kg/day may increase purging rates).

#### Nutritional Management of Persistent Diarrhea
Persistent diarrhea (lasting $\ge$ 14 days) requires specialized dietary adjustments because the prolonged illness often damages the brush border enzymes, causing secondary carbohydrate malabsorption (especially [[lactose intolerance]]).

**Dietary Modifications for Persistent Diarrhea:**
*   **Breastfeeding:** Increase frequency and duration.
*   **Animal Milk Modification:** 
    *   Limit animal milk intake to a maximum of **50 mL/kg/day** as greater amounts may aggravate the condition.
    *   Replace animal milk with fermented milk products such as yoghurt or curd, which contain less lactose and are better tolerated.
    *   Replace half of the milk feeds with nutrient-rich semi-solid foods.
    *   Do not dilute the milk; instead, mix it with the child's cereal.
*   **Special Additions:** The addition of green banana or pectin to the diet has proven effective in improving stool consistency and reducing duration in persistent diarrhea.
*   **Specialized Diets:** Rarely, if severe dietary intolerance precludes cow's milk, a comminuted chicken-based diet or an elemental formula may be required. 

#### Micronutrient Supplementation
Diarrheal diseases rapidly deplete essential micronutrients, which must be replenished to restore immune function and gut integrity.

| Micronutrient | Dosage & Duration | Clinical Rationale |
| :--- | :--- | :--- |
| **[[Zinc]]** | 10–20 mg/day for 10–14 days | Reduces the duration and severity of the current episode and prevents recurrent episodes in the following 2–3 months. Fortified ORS with zinc is highly effective. |
| **[[Vitamin A]]** | Single large dose (Age-dependent: <6 mo: 50,000 IU; 6-12 mo: 100,000 IU; >1 yr: 200,000 IU) | Essential for children presenting with severe malnutrition, persistent diarrhea, or measles-associated diarrhea to promote mucosal healing and prevent [[xerophthalmia]]. |
| **Multivitamins & Minerals** | Daily for 14 days | Children with persistent diarrhea or malnutrition require broad supplementation including [[copper]], [[magnesium]], and [[Folic Acid\|folic acid]]. |

#### Nutritional Management of Diarrhea in Severe Acute Malnutrition (SAM)
Children suffering from [[severe acute malnutrition]] with diarrhea are at high risk of mortality and refeeding syndrome, thus requiring a highly cautious nutritional approach.

*   **ReSoMal (Rehydration Solution for Malnourished):** Standard ORS contains too much sodium and too little potassium for SAM. ReSoMal is used to prevent hypernatremia and correct severe [[hypokalemia]].
*   **Starter Formula (F-75 diet):** Feeding must start cautiously with F-75 (75 kcal/100 mL and 0.9 g protein/100 mL) to fulfill metabolic needs without overloading the fragile liver and kidneys.
*   **Catch-up Formula (F-100 diet):** Once appetite returns and the child stabilizes, transition to F-100 (100 kcal/100 mL and 2.9 g protein/100 mL) to achieve rapid weight gain. 
*   **Iron Withheld Initially:** Iron supplementation should *not* be given during the initial acute/stabilization phase as it can promote bacterial proliferation and free radical damage. It is added only when the child regains appetite and starts gaining weight.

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
