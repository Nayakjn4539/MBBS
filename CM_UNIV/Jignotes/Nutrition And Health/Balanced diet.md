---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 397
---

# Balanced diet

### **Concept and Definition**
A balanced diet is defined as one which contains a variety of foods in such quantities and proportions that the need for energy, amino acids, vitamins, minerals, fats, carbohydrates, and other nutrients is adequately met for maintaining health, vitality, and general well-being. It also makes a small provision for extra nutrients to withstand short durations of leanness. 

### **Principles of Constructing a Balanced Diet**
Achieving a balanced diet requires eating a variety of foods to meet the physiological requirements of the body. The energy distribution among the macronutrients should strictly follow these proportions:

| Macronutrient | Recommended Proportion of Daily Energy Intake |
| :--- | :--- |
| **Proteins** | 10% – 15% (up to 20% can be acceptable) |
| **Fats** | 15% – 30% |
| **Carbohydrates** | 50% – 70% (Should be rich in natural dietary fibres) |

*Note: In addition to macronutrients, the daily requirements of all essential micronutrients (vitamins and minerals) must be adequately met based on age, sex, and physiological status (e.g., pregnancy, lactation)*.

---

### **Dietary Goals (The "Prudent Diet")**
National food and nutrition policies establish "dietary goals" to safeguard populations from nutritional deficiencies and diet-related chronic diseases. The WHO Expert Committees recommend the following dietary goals:

**Mnemonic to remember Dietary Goals:** 
*<u>**F**</u>at <u>**S**</u>quirrels <u>**C**</u>an <u>**A**</u>lways <u>**S**</u>teal <u>**P**</u>eople's <u>**J**</u>ellybeans!*

1. **<u>F</u>at:** Dietary fat should be limited to approximately 15–30% of the total daily energy intake.
2. **<u>S</u>aturated fat:** Should contribute no more than 10% of the total energy intake. Unsaturated vegetable oils should be substituted for the remaining fat requirement.
3. **<u>C</u>arbohydrates:** Excessive consumption of refined carbohydrates should be avoided; some amount of complex carbohydrates rich in natural fibre should be taken.
4. **<u>A</u>lcohol & Energy-rich foods:** Sources excessively rich in energy (like fats and alcohol) should be heavily restricted.
5. **<u>S</u>alt:** Intake should be reduced to an average of *not more than 5 grams per day*.
6. **<u>P</u>rotein:** Should account for approximately 10–15% of the daily intake.
7. **<u>J</u>unk food:** Foods supplying "empty calories" (e.g., colas, ketchups) must be reduced.

---

### **The Food Guide Pyramid**
The Food Guide Pyramid is a nutritional education tool that emphasizes foods from five major food groups. Foods in one group cannot replace those in another, as no single group is more important than another—all are needed for good health.

> [!warning] Diagram Alert
> A triangular Food Guide Pyramid showing 4 tiers of food groups from the broad base to the narrow tip, indicating relative consumption quantities

*   **Base Tier (Consume Maximally):** Bread, cereal, rice, and pasta group (6–11 servings).
*   **Second Tier:** Vegetable group (3–5 servings) and Fruit group (2–4 servings).
*   **Third Tier (Consume Moderately):** Milk, yoghurt, and cheese group (2–3 servings) AND Meat, poultry, fish, dry beans, eggs, and nuts group (2–3 servings).
*   **Apex Tier (Use Sparingly):** Fats, oils, and sweets (added sugars).

---

### **My Plate for the Day (ICMR-NIN Guidelines)**
The Indian Council of Medical Research - National Institute of Nutrition (ICMR-NIN) designed "My Plate for the Day" to represent the ideal proportions of different food groups for meeting a ~2000 Kcal requirement. 

**Key Benefits of following the Model Plate:**
*   **Prevents Hidden Hunger:** Ensures adequate intake of all micronutrients (vitamins, minerals), bioactive compounds, and antioxidants, eliminating the need for artificial supplements.
*   **Boosts Immunity:** Improves immunity and resistance to infections.
*   **Gut Health:** Maintains beneficial microbial flora in the intestine.
*   **Metabolic Health:** Prevents insulin resistance, maintains appropriate insulin sensitivity, and balances the glycaemic index.
*   **Detoxification:** Ensures adequate fibre intake, preventing constipation and working as a detoxifying diet.

*Important dietary instructions under this model:*
*   Sugar must be strictly restricted to **25 to 30 grams per day**.
*   All raw vegetables and fruits should be thoroughly washed before cutting or peeling.

---

### **Clinical Relevance**
*   **Double Burden of Malnutrition:** Failure to consume a balanced diet leads to either undernutrition (manifesting as Protein-Energy Malnutrition, nutritional anemias, iodine deficiency, and xerophthalmia) or overnutrition (obesity, hypervitaminosis).
*   **Cardiovascular Risk:** High consumption of saturated fats, salt, and refined carbohydrates, coupled with a low intake of fruits and vegetables, is a major modifiable risk factor for Coronary Heart Disease (CHD) and hypertension. 
*   **Lipid Profile Modification:** Replacing saturated fatty acids (SFAs) with polyunsaturated fatty acids (PUFAs) in a balanced diet effectively decreases LDL cholesterol concentrations and the total/HDL cholesterol ratio, drastically reducing the risk of atheroma and ischemic events.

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
