---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 222
---

# Artifical Feeding

# Artificial Feeding in Term Newborns

### Overview and Associated Risks
While [[breast feeding]] remains the gold standard for infant nutrition, artificial feeding may occasionally be required in rare situations where maternal nursing is contraindicated or impossible. However, there is no perfect substitute for [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]. In tropical countries, a lack of maternal knowledge regarding the technical details and preparation of artificial feeds frequently leads to severe complications. Bottle-fed infants face a significantly higher risk of developing gastroenteritis, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and subsequent [[Immunization during illness#Malnutrition|malnutrition]]. 

### Types of Artificial Food
When a substitute is required, the following options are commonly used:
*   Boiled diluted cow milk
*   Various dried milk formulas
*   Goat milk or buffalo milk (used in certain regions)

### Nutritional Comparison: Breast Milk vs. Cow Milk
Understanding the composition of human milk helps explain why artificial feeding with unmodified animal milk is suboptimal for the neonate. Breast milk possesses an ideal composition with easy digestion and a low osmotic load.

| Nutritional Component | Characteristics in Human Breast Milk | Characteristics in Cow Milk |
| :--- | :--- | :--- |
| **Carbohydrate** | Mainly [[lactose]]; stimulates the growth of [[Intestinal Bacterial Flora\|intestinal flora]] and produces organic acids for vitamin B synthesis. | Lower lactose concentration compared to human milk. |
| **Fat** | Smaller fat globules; better emulsified and digested by the infant gut. | Larger fat globules that are harder to digest. |
| **Protein** | Rich in lactalbumin and lactoglobulin; lower casein content. | Higher casein content. |
| **Minerals** | Low osmotic load ([[potassium]], [[calcium]], [[sodium]], chloride); places less burden on the neonatal kidney. | Higher osmotic load, increasing the excretory burden on the kidneys. |

### Principles of Bottle Feeding
When artificial feeding is unavoidable, specific technical principles must be followed to ensure the safety and proper nutrition of the newborn infant. 

*Mnemonic to remember the Rules of Bottle Feeding:* **P H B T S** (**P**repare **H**ot **B**ottles **T**o **S**erve)
*   **P - Position:** The baby must be held in a comfortable, inclined position during feeding.
*   **H - Hole size:** The hole of the teat should be sized accurately so that 20–30 drops of milk are suckled by the baby per minute.
*   **B - Burping:** Burping of the baby should be performed both in the middle and at the end of each feed to prevent regurgitation.
*   **T - Time:** Not more than 20 minutes should be spent for each feeding session.
*   **S - Sterilization:** All utensils, including the feeding bottle and teat, must be thoroughly cleaned before and after each feed and sterilized strictly by boiling.

> [!warning] Diagram Alert
> flowchart showing the stepwise preparation and sterilization of feeding bottles and teats to prevent neonatal gastroenteritis

### Indicators of Successful Feeding
The most reliable and satisfactory guide to assess whether the artificial feeding regimen is successful is the regular weight gain of the neonate. 
*   **Weight Gain Metric:** After the first 10 days of life, the baby should gain weight at a regular rate of **25 to 30 grams per day** up to 3 months of age.
*   **Clinical Evaluation:** If the baby fails to attain this expected weight gain (monitored by weekly weighing) or constantly appears unsatisfied, the volume of the feeding must be increased until proper weight gain is achieved.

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
