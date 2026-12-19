---
status: pending
tags: []
subject: Physiology
topic: Energetics And Metabolic Rate
up: 778
---

# Thermogenic Effect of Food

### Definition and Core Concept
The Thermogenic Effect of Food (TEF)—also historically referred to as specific dynamic action—is the extra [[Cellular Metabolism|metabolism]] required by the body for the digestion, absorption, processing, and storage of ingested nutrients. 

Because [[Thermal protection of newborn#Heat Production|heat production]] is a principal by-product of metabolism, the processing of food inherently increases the body's overall metabolic rate and heat generation. 

*(Note: Additional details regarding the specific percentages of energy expenditure attributed to different macronutrients—such as protein having a higher TEF than fats or carbohydrates—are not from the provided sources and should be independently verified.)*

### Role in Energy Balance and Output
In healthy adults maintaining a stable body weight, energy intake must be perfectly balanced with energy output. The Thermogenic Effect of Food constitutes one of the four primary, measurable components of total daily energy output. 

> [!warning] Diagram Alert
> Flowchart illustrating the four components of total daily energy output and how food ingestion contributes to overall metabolic rate and heat production

**Components of Energy Output**
| Component | Physiological Role |
| :--- | :--- |
| **[[Basal Metabolic Rate]] (BMR)** | Energy required for performing the essential, baseline metabolic functions of the body at rest. |
| **Physical Activity** | Energy expended during nonexercise physical activities and volitional exercise. |
| **Thermogenic Effect of Food** | Energy utilized specifically for digesting, absorbing, and processing food. |
| **[[Thermoregulation]]** | Energy required for maintaining stable body temperature. |

### Contribution to Total Body Heat Production
The Thermogenic Effect of Food is a vital contributor to the body's internal heat generation. It works alongside several other physiological mechanisms to dictate the total metabolic rate of the body.

**Primary Factors Determining Heat Production**
1. **Basal Metabolism:** The foundational rate of metabolism of all cells.
2. **Muscle Activity:** Extra metabolism driven by muscle contractions, including the involuntary contractions of *shivering*.
3. **Hormonal Influences (Thyroid/Growth):** Extra metabolism stimulated by [[thyroxine]], [[growth hormone]], and [[testosterone]].
4. **Autonomic Influences:** Extra metabolism driven by [[epinephrine]], [[norepinephrine]], and overall sympathetic stimulation.
5. **Temperature Effects:** Increased intracellular chemical activity directly caused by an increase in cell temperature.
6. **Nutrient Processing (TEF):** Extra metabolism required for the digestion, absorption, and storage of food.

> **Mnemonic to remember the 6 factors of Heat Production:**
> **"M**y **B**ody **S**eems **T**o **C**onsume **D**iet"
> * **M**uscle activity (shivering/exercise)
> * **B**asal metabolic rate
> * **S**ympathetic stimulation (epinephrine/norepinephrine)
> * **T**hyroid and other hormones
> * **C**hemical activity (temperature-induced)
> * **D**igestion (Thermogenic Effect of Food)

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
