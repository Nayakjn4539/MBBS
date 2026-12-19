---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 698
---

# Prescription of Diet

### General Principles of Diet Prescription

The prescription of a diet must be highly individualized, carefully balancing [[Nonexercise Activity Thermogenesis|energy expenditure]] with the intake of essential nutrients. The foundation of a prescribed diet relies on establishing the optimal caloric and macronutrient needs based on physical and physiological parameters.

*   **Ideal Body Weight (IBW):**
    *   **Adult Male:** 48 kg for a height of 153 cm, ± 1.25 kg for every additional cm.
    *   **Adult Female:** 45 kg for a height of 153 cm, ± 1.0 kg for every additional cm.
    *   *Clinical Application:* Underweight patients require a positive calorie balance, while overweight patients require a negative calorie balance.
*   **Protein Requirement:** 
    *   Adults: 1 g/kg of IBW.
    *   Children: 2 g/kg of IBW.
    *   Pregnancy and Lactation: 2.5 g/kg of IBW.
*   **Calorie Requirement:**
    *   Derived from age, sex, height, weight, health status, and physical activity.
    *   **Sedentary lifestyle:** ~30 kcal/kg IBW.
    *   **Moderate muscular activity:** ~35 kcal/kg IBW.
    *   **Additional allowances:** +300 kcal/day for pregnancy and convalescence; +500 kcal/day for lactation.
*   **Specific Dynamic Action (SDA):** Extra energy must be added to the baseline requirement to account for the [[thermogenic effect of food]] (diet-induced thermogenesis). This is generally calculated as an additional 10% of the total caloric requirement.
*   **Macronutrient Ratio:** A [[What is a balanced diet Enumerate different nutritional problems prevalent in India. How primary pre#Balanced Diet|balanced diet]] should distribute total calories among the proximate principles in an approximate ratio of:
    *   **[[Carbohydrates]]:** 60%
    *   **[[Protein|Proteins]]:** 20%
    *   **[[Fats]]:** 20%

### Steps in Prescribing a Diet

> [!warning] Diagram Alert
> Flowchart demonstrating the sequential steps of prescribing a clinical diet, starting from caloric calculation to the final meal division.

**Mnemonic:** **C**lever **P**hysicians **C**reate **I**deal **M**eals.
1. **C**alculate Calorie Requirement
2. **P**roximate Principles Calculation
3. **C**omposition of Food Selection
4. **I**tems of Food (Food Exchange)
5. **M**eals Division 

#### 1. Calculate Calorie Requirement
Calculate the [[Basal Metabolic Rate]] (BMR) utilizing the IBW, add the physical activity expenditure, and then add the 10% Specific Dynamic Action. 
*Example for a 60 kg sedentary man:*
*   Basic need: 60 kg × 30 kcal/kg = 1800 kcal.
*   SDA: 10% of 1800 = 180 kcal.
*   Total requirement = 1980 kcal (rounded to 2000 kcal).

#### 2. Proximate Principles Calculation
Convert the total caloric requirement into grams of macronutrients.
*(Note: Carbohydrates = 4 kcal/g, Proteins = 4 kcal/g, Fats = 9 kcal/g)*

| Macronutrient | Calculation (for 2000 kcal diet) | Grams Required |
| :--- | :--- | :--- |
| **Proteins** | 60 kg × 1 g/kg = 60 g (yields 240 kcal) | 60 g |
| **Fats** | 20% of remaining 1760 kcal = 352 kcal | ~35 g (352 ÷ 9) |
| **Carbohydrates** | Remaining calories: 1760 - 352 = 1408 kcal | 352 g (1408 ÷ 4) |

#### 3. General Composition of Food
Determine how these proximate principles translate into actual food choices by utilizing standard tables for the nutritive value of foodstuffs (e.g., knowing the exact protein and carbohydrate yield of cereals vs. pulses).

#### 4. Determine the Items of Food (Food Exchange)
Group foods with similar nutrient compositions together using the food exchange principle. This allows for variety in the diet while strictly maintaining the prescribed macronutrient limits. 

#### 5. Division into Meals
Distribute the total calculated daily quantities of food across multiple meals (e.g., breakfast, lunch, and dinner) at convenient intervals to avoid metabolic spikes and optimize nutrient absorption.

### Important Considerations for a Balanced Diet
*   The diet must be simple, palatable, digestible, and utilize locally available foods.
*   It should not drastically deviate from the patient's habitual diet.
*   Provide adequate dietary fiber (roughage).
*   Ensure the supply of [[proteins#Essential Amino Acids|essential amino acids]] by mixing protein sources (e.g., a cereal-pulse mixture).
*   Special attention must be given to [[Vitamins|micronutrients]] like [[calcium]] and [[iron]], as certain factors in diets (like phytates in Indian diets) can reduce their absorption.

### Prescription of Diet in Specific Clinical Conditions

#### Diet for Diabetes Mellitus
The primary goal in [[diabetes mellitus]] management is to prevent steep rises in [[Blood glucose homeostasis|blood glucose]] and maintain normoglycemia to minimize post-prandial hyperglycemia.

*   **[[Glycemic Index]] (GI):** Prescribe foods with a low GI. The GI evaluates the glucose tolerance curve following a test meal compared to a 50g reference [[glucose]] load.
    *   *Note:* Combining carbohydrates with proteins, fats, or fiber lowers the overall GI of the meal. (e.g., Ice cream has a low GI due to its high fat content delaying absorption).
*   **Carbohydrate Restriction:** Avoid simple sugars and refined carbohydrates. Restrict tubers and increase the intake of leafy vegetables.
*   **Macronutrient Distribution:**
    *   Carbohydrates: 60–70%
    *   Fats: 15–25%
    *   Proteins: 15–20%
*   **Meal Distribution:** Divide the total caloric intake into multiple small, frequent meals to avoid metabolic overload. 
    *   *Recommended Split:* Breakfast 15%, Mid-morning snack 5%, Lunch 30%, Evening tea 10%, Dinner 35%, Bedtime snack 5%.

#### Nutrition in the Elderly
As humans age, the Basal Metabolic Rate and lean body mass progressively decrease, meaning that overall energy requirements are lower compared to young adults.
*   **Risk:** The elderly are highly vulnerable to [[Immunization during illness#Malnutrition|malnutrition]] and [[Kwashiorkor|muscle wasting]].
*   **Requirements:** While total calorie needs decrease, the requirement for specific micronutrients (such as [[Vitamin D]], Calcium, and certain antioxidants) either remains high or increases to counteract diseases like [[osteoporosis]] and [[Vascular Dementia|dementia]].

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
