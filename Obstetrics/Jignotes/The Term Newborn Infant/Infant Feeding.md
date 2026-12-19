---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 220
---

# Infant Feeding

### Methods of Infant Feeding

The two primary methods of nourishing a term newborn are [[breast feeding]] and artificial feeding. Exclusive breast feeding (giving nothing orally other than [[colostrum]] and [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]], except for medicines and vitamins) is universally recommended for the first 6 months of life. 

---

### Breast Feeding

Breast milk is the ideal food for the neonate, possessing a unique composition tailored for easy digestion and a low osmotic load. 

#### Advantages of Breast Milk Composition
*   **Carbohydrate**: Primarily [[lactose]], which stimulates the growth of normal [[Intestinal Bacterial Flora|intestinal flora]] and produces organic acids essential for the synthesis of vitamin B.
*   **Fat**: Contains smaller fat globules that are more efficiently emulsified and digested by the infant.
*   **Protein**: Rich in lactalbumin and lactoglobulin, with significantly less casein compared to animal milk, making it highly digestible.
*   **Minerals**: Features a lower osmotic load (lower concentrations of K⁺, Ca²⁺, Na⁺, Cl⁻), which places less excretory burden on the immature [[kidney]].
*   **Immunity**: Protects the infant from infections such as gastroenteritis and provides vital bioactive substances during critical periods of brain and immune system development.

#### Preparation and Technique
Preparations for breast feeding should ideally begin in the mid-pregnancy period. 
*   **Antenatal Care**: Any breast abnormality, such as a cracked nipple or depressed nipple, must be adequately treated prior to delivery. 
*   **Frequency**: Demand feeding is encouraged, usually amounting to 8–12 feeds per 24 hours.
*   **Attachment and Positioning**: Good attachment is vital for effective milk transfer. The infant's mouth should be wide open, with the chin touching the breast. The baby must suck on the areola (compressing the lactiferous sinuses) and not just the nipple. The infant's ear, shoulder, and hip should be aligned in a straight line with chest-to-chest contact between the mother and the baby.

> [!warning] Diagram Alert
> Illustration demonstrating the proper technique of breast feeding, contrasting poor attachment with good attachment (infant's mouth wide open, chin touching the breast, and latching onto the areola)

#### Contraindications to Breast Feeding

While breast feeding is universally encouraged, there are specific maternal and neonatal conditions where it is temporarily or permanently contraindicated.

**Maternal Contraindications:**
*   Puerperal psychosis
*   Active Herpes simplex lesion located directly on the breast
*   Use of highly toxic medications: anti-epileptic drugs, anti-thyroid drugs, antipsychotic drugs, and anti-cancer drugs
*   *Note on HIV*: In [[HIV  AIDS|HIV infection]], breastfeeding doubles the risk of mother-to-child transmission (from 14% to 28%). However, in resource-poor areas where alternative infant nutrition is unsafe, the risks of artificial feeding may outweigh the risks of HIV transmission, requiring an informed maternal choice.

**Neonatal Contraindications:**
*   Very low birth weight baby
*   Severe [[asphyxia]] and intracranial stress
*   Severe degree of cleft palate
*   [[Galactosemia]] (absolute contraindication)

*Mnemonic to remember absolute & relative contraindications for Breast Feeding:* **"CHAMP"**
*   **C**left palate (severe)
*   **H**erpes simplex on the breast
*   **A**nticancer / Antithyroid drugs
*   **M**etabolic disorders in the neonate (e.g., Galactosemia)
*   **P**sychosis / Prematurity (Very low birth weight)

#### Drugs and Breast Feeding
Most drugs ingested by the mother will appear in the breast milk. However, the drug level in the breastfed infant generally ranges from only 0.001% to 5% of the therapeutic dose, causing no toxicity in most cases. 
*   *Absolutely contraindicated drugs*: Anticancer drugs, [[chloramphenicol]], radioactive materials, phenylbutazone, and [[atropine]]. 

#### Maternal Nutrition During Lactation
*   A healthy nursing mother produces approximately 500–900 mL of breast milk daily, providing the infant with roughly 520 Kcal/day.
*   To sustain this, the mother requires an additional 700 Kcal/day, which can be derived from maternal diet supplementation or metabolized from body fat stores (about 5 kg of fat) accumulated during pregnancy.

---

### Artificial Feeding (Bottle Feeding)

Artificial feeding is utilized only when breast milk is unavailable or contraindicated. Improper knowledge of artificial feeding in tropical or developing regions frequently leads to neonatal gastroenteritis and [[Immunization during illness#Malnutrition|malnutrition]]. Substitutes generally include boiled diluted cow milk or various dried milk formulas.

#### Comparison of Human Milk and Cow Milk

| Component | Human Milk (g/100 mL) | Cow Milk (g/100 mL) |
| :--- | :--- | :--- |
| **Lactose** | 7.0 | 4.5 |
| **Fat** | 3.5 | 3.5 |
| **Protein** | 1.2 | 3.5 |
| **Sodium (mmol/L)** | 6.5 | 25.0 |
| **Water** | 87 | 87 |
| **Calories (Kcal/100 mL)**| 67 | 67 |

*(Data derived from established nutritional comparisons of human and cow milk)*

#### Principles of Bottle Feeding
When formula or artificial feeding is necessary, strict technical principles must be adhered to:
1.  **Positioning**: The baby must be held in a comfortable, inclined position.
2.  **Flow Rate**: The hole in the teat should be sized to allow exactly 20–30 drops of milk per minute.
3.  **Burping**: Must be performed in the middle and at the end of each feed to release swallowed air.
4.  **Duration**: A single feed should not exceed 20 minutes.
5.  **Hygiene**: Absolute sterilization by boiling is mandatory for all utensils, including the bottle and the teat, before and after every feed.

---

### Assessment of Successful Feeding

The most reliable indicator of adequate infant feeding (whether breast or artificial) is the regular weight gain of the neonate. 
*   After an initial physiological weight loss in the first 10 days, the infant should gain weight at a steady rate of **25–30 grams per day** up to 3 months of age. 
*   If the infant fails to achieve this weight gain (tracked via weekly weighing) or constantly appears unsatisfied, the feeding volume or frequency must be carefully increased until optimal weight gain is achieved.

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
