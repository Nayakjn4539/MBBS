---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 69
---

# Energy

### Energy in Nutrition

Energy is essential for maintaining constant body weight and physiological functions, as well as for promoting and supporting optimal growth and development in infants and children. The total daily energy requirement is calculated as the sum of the total energy expenditure (TEE) and the allowance for energy deposition in tissues during growth.

#### Critical Phases of Energy Requirement
Energy requirements vary throughout childhood because of physiological variations in the growth rate, metabolic rate, and physical activity. There are three critical periods in the early life of a child concerning energy demands:
1. **At 6 months of age:** When complementary feeding must be initiated alongside breastfeeding to meet widening energy and nutrient gaps.
2. **Between 1 and 2 years of age:** When physical activity significantly increases.
3. **During puberty (10-12 years for girls and 15-18 years for boys):** When the pubertal growth spurt triggers vastly increased nutritional requirements.

#### Components of Energy Requirement in Infants
The energy requirement for infants is broadly distributed among three physiological needs:
*   **Basal metabolism:** 50 kcal/kg/day
*   **Growth:** 25 kcal/kg/day
*   **Energy thermogenesis (heat production):** 45 kcal/kg/day
*   **Total:** ~120 kcal/kg/day 

#### Calculation of Daily Energy Requirements
For children with normal body weights, a simple method (adapted from the Holliday-Segar formula) is used to estimate basic daily energy and maintenance fluid requirements:
*   **Weight up to 10 kg:** 100 kcal/kg/day (or 1,000 kcal for a 10 kg child)
*   **Weight > 10 to 20 kg:** 1,000 kcal + 50 kcal for every kg above 10 kg
*   **Weight > 20 kg:** 1,500 kcal + 20 kcal for every kg above 20 kg

*Example: A 15 kg child requires 1000 + (5 Ã— 50) = 1250 kcal/day.*

**Age-Specific Energy Requirements (Approximate)**
Based on the Indian Council of Medical Research (ICMR) recommendations, the energy requirement per kilogram of body weight peaks in early infancy and gradually decreases towards adulthood:
*   **0-1 month:** ~120-125 kcal/kg/day
*   **6-12 months:** ~80 kcal/kg/day
*   **1-2 years:** ~85 kcal/kg/day
*   **17-18 years:** ~44-51 kcal/kg/day

#### Macronutrient Sources of Energy
Dietary energy is derived from three major macronutrients. A [[What is a balanced diet Enumerate different nutritional problems prevalent in India. How primary pre#Balanced Diet|balanced diet]] should distribute these calories appropriately to ensure structural growth and prevent metabolic disturbances:
*   **[[Carbohydrates]]:** Provide **4 kcal/g**. They are the body's primary fuel source, converted into [[glucose]] and stored as [[glycogen]] in the liver and muscles. They should contribute **55-60%** of the total energy intake.
*   **[[Fats]] (Lipids):** Provide **9 kcal/g**. They act as a concentrated source of energy, structural components of [[Cell Membrane|cell membranes]], and vehicles for [[Vitamins (Fat Soluble - A, D, E, K)\|fat-soluble vitamins]]. Fats should contribute **25-30%** of the total energy intake.
*   **[[Protein|Proteins]]:** Provide **4 kcal/g**. Essential for growth, [[tissue repair]], and the formation of body fluids and [[Enzyme|enzymes]]. They should contribute **10-12%** of the total energy intake.

*Mnemonic:* **C-P-F = 4-4-9** (Calories per gram for Carbohydrates, Proteins, Fats).

#### Enhancing Energy Density in Diets
Young children have a small stomach capacity, so it is vital to provide small, energy-dense feeds at frequent intervals to ensure adequate energy intake without increasing food bulk. Practical methods to increase the energy density of infant foods include:
*   Adding **oil** or **ghee**, which are highly concentrated sources of energy.
*   Adding **sugar** or **jaggery**.
*   Using **amylase-rich foods** (ARF, like malted foods). Malting yields food rich in amylase, which digests carbohydrates and reduces the viscosity of thick gruels. This allows the child to eat a larger quantity of energy-dense food at one time.

#### Energy Requirements in Disease States

**1. [[Severe Acute Malnutrition]] (SAM)**
Energy provision must be strictly controlled in SAM to prevent life-threatening metabolic shifts (like [[Nutrition and Fluid Therapy#Refeeding Syndrome|refeeding syndrome]]):
*   **Stabilization Phase (Initial feeding):** 80-100 kcal/kg/day. Feeds (like the F-75 diet) are initiated cautiously to fulfill basic needs without overwhelming the child's fragile physiological state.
*   **Rehabilitation Phase (Catch-up growth):** 150-220 kcal/kg/day. High-energy diets (like the F-100 diet or ready-to-use therapeutic food) are utilized to achieve rapid weight gain once the child's appetite returns.

**2. Critical Illness**
Critically ill children in the Pediatric Intensive Care Unit (PICU) often have *lower* initial energy requirements due to decreased physical activity, the use of [[sedation]] and [[analgesia]], and a lack of active growth during the acute stress phase. Overfeeding must be aggressively avoided, and the energy goal is initially set lower and revised regularly based on the child's clinical state.

**3. Burn Injuries**
Children with severe burns rapidly develop a hypermetabolic state and require a significant increase in caloric and protein intake for optimal wound healing and survival. Requirements are calculated based on [[Normal maintenance fluid and electrolyte requirements|body surface area]] (BSA) and the extent of the burn:
*   **Infants:** 2100 kcal/mÂ² BSA + 1000 kcal/mÂ² burn surface area
*   **Children:** 1800 kcal/mÂ² BSA + 1300 kcal/mÂ² burn surface area
*   **Adolescents:** 1500 kcal/mÂ² BSA + burn surface area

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
