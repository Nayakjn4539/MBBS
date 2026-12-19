---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 70
---

# Balanced diet for various Age groups

### **[[Balanced Diet and RDA|Balanced Diet]] and Nutritional Principles**

A balanced diet is defined as the nutritionally adequate and appropriate intake of food items that provide all essential nutrients in required amounts and proper proportions. It is vital for ensuring normal physical growth, cognitive development, and optimum health throughout childhood.

*   **Macronutrient distribution**: In an ideal normal diet, energy should be derived from [[carbohydrates]] (55-60%), [[fats]] (25-30%, including 10-15% invisible fat), and [[Protein|proteins]] (10-12%).
*   **Food Groups**: To plan a nutritionally adequate diet, items from five major groups must be included: (i) Cereals, millets, and cereal grains; (ii) pulses, legumes, and nuts; (iii) [[milk]], eggs, and flesh foods; (iv) vegetables and fruits; (v) fats and sugars.

> [!warning] Diagram Alert
> Healthy plate concept showing daily optimal proportions of cereals, pulses, milk, vegetables, fruits, and fats for a growing child

### **Dietary Recommendations by Age Groups**

| Age Group | Feeding Recommendations | Key Characteristics |
| :--- | :--- | :--- |
| **0 to 6 Months** | **Exclusive breastfeeding**. | Only [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]] should be given. No other foods or fluids, not even water (except for prescribed vitamin drops or medications). Feed on demand, day and night, at least 8 times in 24 hours. |
| **6 to 12 Months** | Initiation of **Complementary feeding** alongside breast milk. | *Frequency*: 3-4 times/day if breastfed; 5 times/day if not breastfed. <br>*Amount*: Start with 1-2 teaspoons, gradually increasing to 1 katori (bowl). <br>*Foods*: Mashed roti/rice in thick dal, khichri, boiled potatoes. |
| **12 Months to 2 Years** | **Family foods** alongside continued breastfeeding. | *Frequency*: 3-4 main meals plus 1-2 nutritious snacks (e.g., banana, biscuits). <br>*Amount*: At least 1.5 katori per serving. |
| **2 Years and Older** | Complete transition to **Family diet**. | 3 main meals from the family pot plus 2 extra nutritious snacks per day. Ensure the child finishes the serving. |
| **Adolescents (10-19 Years)** | High-calorie, nutrient-dense diet to support the **pubertal growth spurt**. | Focus on [[calcium]] (800 mg/day, ~500 mL milk) to build bone mass and [[iron]] to prevent [[iron deficiency anemia]]. Additional requirements of [[Vitamins\|micronutrients]] due to rapid growth. |

### **Strategies to Enhance Complementary Foods**

Because infants and young children have a small stomach capacity, their meals must be small in volume but highly nutritious. 

1.  **Increasing Energy density**: Add edible oil, ghee, or sugar/jaggery to the food. Fat is a concentrated source of energy that increases calories without adding bulk, which a young infant can easily digest from 6 months onwards.
2.  **Using Amylase-rich foods (ARF)**: Germinating (malting), drying, and grinding whole grain cereals or pulses produces amylase. Adding ARF to thick gruels reduces their viscosity, allowing the child to eat larger quantities without the meal becoming too watery and nutrient-poor.
3.  **Ensuring Nutrient density**: Include diverse food groups, such as animal source foods (milk, paneer, eggs, fish) and seasonal uncooked fruits/vegetables, to meet all micronutrient requirements.
4.  **Consistency**: Complementary foods must be a thick, smooth, and mashed liquid that does not flow readily out of a spoon; thin watery gruels (like *dal ka paani*) should be strictly avoided.

### **Foods and Practices to Avoid**

*   **Under 1 Year Restrictions**: Do not add extra salt or honey to home-based foods; natural sodium present in food is sufficient.
*   **Choking hazards**: Strictly avoid giving whole nuts, grapes, seeds, corn chips, raw carrots, or hard chunks of fruits/vegetables to young children.
*   **Junk foods and Processed foods**: Avoid commercially available ultra-processed foods, canned foods, sugary drinks, commercial fruit juices, and repeatedly fried foods. They are high in salt, sugar, and trans fats, leading to increased risks of childhood obesity.
*   **Feeding Environment Distractions**: Ensure meals are given in an environment free from distractions (avoid TV/mobile screens). 

*Mnemonic for Infant Feeding Principles: **F.A.C.T.S.***
*   **F**requency: Feed frequently based on age (e.g., 3-5 times/day).
*   **A**mount: Gradually increase the portion size.
*   **C**onsistency: Thick, semisolid, easily mashable (not watery).
*   **T**exture & Taste: Diverse food groups, no added salt/sugar initially.
*   **S**afety: Hygienic preparation, active feeding, and avoidance of choking hazards.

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
