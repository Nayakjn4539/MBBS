---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 340
---

# Principles of artificial feeding

### <u>**Principles of Artificial Feeding**</u>

Artificial feeding is indicated mainly in cases of failure of breast milk, prolonged illness, or the death of the mother. When planning an artificial feed, the precise nutritional and physiological needs of the infant must be the core focus. 

Here are the cardinal principles of artificial feeding:

1. **Energy Requirement:** Infants require an average of **<u>100 kcal of energy per kg of body weight per day</u>**. This roughly translates to about 150 ml of milk per kg of body weight each day.
2. **Protein Requirement:** The estimated protein need is **<u>2 g/kg/day</u>** during the first 6 months, which gradually declines to about 1.5 g/kg/day by the end of one year. In terms of total diet, this works out to 13–14 grams of protein daily in the first year, providing 8 to 10% of total calories.
3. **Carbohydrate Requirement:** Infants require about **<u>10 g/kg/day</u>** of carbohydrates.
4. **Dilution Guidelines:** During the first two months, cow's milk must be diluted to reduce the solute load on the neonatal kidneys. However, **<u>after 4 months of age</u>**, undiluted boiled and cooled milk should be given.
5. **Feeding Frequency:** Infants have small stomach capacities and need feeding at frequent intervals—usually **<u>6 to 8 times a day</u>** for young infants, reducing to 5 times a day for older babies.
6. **Adjustments During Illness:** During periods of physiological stress or illness (*e.g., fevers*), the infant's caloric needs increase significantly and must be met through the feed.

> **💡 Funny Mnemonic to Remember the Principles:**
> **E**very **P**enguin **C**an **D**rink **F**lavored **I**ce
> * **E**nergy (100 kcal/kg)
> * **P**rotein (2 g/kg)
> * **C**arbohydrates (10 g/kg)
> * **D**ilution (Undiluted after 4 months)
> * **F**requency (6-8 times/day)
> * **I**llness (Increase calories)

---

### <u>**Common Breast Milk Substitutes**</u>

| Feature | Dried Whole Milk Powder | Fresh Cow's Milk |
| :--- | :--- | :--- |
| **Safety & Hygiene** | Safest; scientifically prepared and free from bacteria. | High risk of contamination if not boiled and handled properly. |
| **Nutritional Profile** | Usually fortified with essential vitamins. | Naturally rich in fat, protein, and calcium, but requires dilution initially. |
| **Preparation** | Simple to reconstitute and does not quickly turn sour. | Needs precise boiling, cooling, and dilution (in the first 2 months). |
| **Affordability** | **Expensive**; often beyond the reach of poor families. | **Cheaper**; well within the reach of most families and widely used. |

---

### <u>**Clinical Relevance & Hazards**</u>

* **High Renal Solute Load:** Undiluted cow's milk contains three times the protein of human milk. Giving undiluted cow's milk right from birth places a massive and dangerous solute load on the immature neonatal kidneys, which is why proper dilution is critical in the first two months of life.
* **The "Twin Dangers" in Developing Countries:** Artificial feeding in low socioeconomic settings is fraught with two major hazards:
  1. **Over-dilution:** Mothers often add too much water to make the milk "last longer", drastically reducing its nutritional value and directly leading to *Marasmus* (severe protein-energy malnutrition).
  2. **Contamination:** Unhygienic preparation using contaminated water or unsterilized bottles introduces severe enteric pathogens, precipitating lethal acute diarrheal diseases. 

> [!warning] Diagram Alert
> Flowchart illustrating the steps of safe preparation, proper age-specific dilution ratios, and hygienic administration of artificial feeds using a sterile cup and spoon instead of a feeding bottle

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
