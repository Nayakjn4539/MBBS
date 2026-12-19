---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 693
---

# Physical Activity Level

### Physical Activity in Energy Metabolism

Physical activity represents the most variable component of an individual's Total Energy Expenditure (TEE). While the [[Basal Metabolic Rate]] (BMR) and the Specific Dynamic Action (SDA) or Thermic Effect of Food remain relatively constant, the energy expended through muscular activity depends heavily on the duration, intensity, and lifestyle of the individual.

> [!warning] Diagram Alert
> flowchart showing the components of total energy expenditure including basal metabolic rate, thermic effect of food, and physical activity

#### Key Terminology and Indices
*   **Physical Activity Ratio (PAR):** Also known as the Metabolic Equivalent of Task (MET), this is the energy cost of a specific physical activity expressed as a multiple of the Basal Metabolic Rate. 
    *   *Sedentary activities* have a PAR of approximately 1.1 to 1.2 × BMR.
    *   *Vigorous exertion* (e.g., cross-country walking uphill) has a PAR of 6 to 8 × BMR.
*   **Physical Activity Level (PAL):** This is the overall daily activity level of an individual. It is calculated as the sum of the PAR of different activities, multiplied by the time spent in each activity, and then divided by 24 hours.
    *   *Formula:* PAL = Σ (PAR × time) / 24 hours

---

### Classification of Physical Activity Levels

To estimate daily caloric requirements, individuals are broadly classified into categories based on their occupation and lifestyle. Additional calories (expressed as a percentage of the Basal Metabolic Rate) must be added to account for this energy expenditure.

| Activity Category | Typical Occupations & Lifestyle | Additional Energy Required (Over BMR) |
| :--- | :--- | :--- |
| **Sedentary (Light Work)** | Office workers, Lawyers, Doctors, Teachers, Architects, Shopworkers | + 30% to 40% of BMR |
| **Moderate Work** | Students, Industry workers, Housewives (without mechanical appliances) | + 40% to 50% of BMR |
| **Heavy Work (Active)** | Agricultural workers, Miners, Unskilled laborers, Factory workers | + 50% to 60% of BMR |
| **Very Heavy Work** | Lumberjacks, Blacksmiths, Construction workers, Athletes | + 60% to 100% of BMR |

*Mnemonic to remember the hierarchy of activity levels:*
**S**tudents **M**ust **H**ave **V**ictories
**S**edentary $\rightarrow$ **M**oderate $\rightarrow$ **H**eavy $\rightarrow$ **V**ery Heavy

---

### Energy Cost of Specific Activities

The specific amount of energy consumed during exercise depends on the type of muscular work. During moderate aerobic exercise, muscular stores of [[glycogen]] are utilized. As exercise duration increases (e.g., long-distance running), the Respiratory Quotient falls, indicating a progressive metabolic shift from [[glycogenolysis]] to [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]] to meet energy demands. 

| Activity | Energy Required (kcal/hour over BMR) |
| :--- | :--- |
| Eating | 28 |
| Writing | 30 |
| Driving a car | 63 |
| Walking slowly (2.6 mph) | 140 |
| Cycling (slow) | 150 |
| Walking moderately fast | 300 |
| Swimming | 500 to 550 |
| Running (5.3 mph) | 490 to 570 |
| Walking upstairs rapidly | 800 to 1100 |

---

### Step-by-Step Calculation of Total Energy Requirement

When calculating the total caloric requirement for a patient, the Physical Activity Level must be factored in alongside the BMR and SDA. 

**Example Scenario:** A 55 kg male with a moderate activity level.

1.  **Calculate the Basal Metabolic Rate (BMR):**
    *   Standard approximation: 24 kcal/kg body weight/day.
    *   $24 \times 55 \text{ kg} = 1320 \text{ kcal/day}$
2.  **Add the Energy for Physical Activity:**
    *   For a moderate worker, add 40% of the BMR.
    *   $40\% \text{ of } 1320 \text{ kcal} = 528 \text{ kcal}$
    *   *Subtotal:* $1320 + 528 = 1848 \text{ kcal}$
3.  **Add the Specific Dynamic Action (SDA):**
    *   Add 10% of the subtotal to account for the thermogenic effect of digesting food.
    *   $10\% \text{ of } 1848 \text{ kcal} = 184.8 \text{ kcal}$
4.  **Determine Total Energy Expenditure:**
    *   $1848 + 184.8 = 2032.8 \text{ kcal}$
    *   *Rounded Requirement:* **2050 kcal/day**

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
