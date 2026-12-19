---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 400
---

# Define Balanced diet

### Definition
A **balanced diet** is defined as one which contains a variety of foods in such quantities and proportions that the need for energy, amino acids, vitamins, minerals, fats, carbohydrates, and other nutrients is adequately met for maintaining health, vitality, and general well-being. 

Crucially, it also makes a small provision for extra nutrients to withstand short durations of leanness or emergency.

### Composition of a Balanced Diet
When formulating a balanced diet, the daily requirements of all macronutrients and micronutrients must be met through a diverse food intake. The optimal macronutrient energy distribution is as follows:

| Macronutrient | Proportion of Total Daily Energy Intake | Description |
| :--- | :--- | :--- |
| **Proteins** | 10% – 15% | Essential for body-building, repair, and immunity. *(Some older scales allow up to 15-20%)* |
| **Fats** | 15% – 30% | Energy-dense; essential fatty acid requirements must be met. |
| **Carbohydrates** | 50% – 70% | Should primarily consist of complex carbohydrates rich in natural dietary fibre. |

*Note: Micronutrient needs (vitamins and minerals) must also be fulfilled based on specific Recommended Dietary Allowances (RDA).*

> [!warning] Diagram Alert
> Pie chart showing the macronutrient distribution of a balanced diet: Carbohydrates 50-70%, Fats 15-30%, Proteins 10-15%

**💡 Mnemonic for Macronutrient Energy Distribution:**
**P**lease **F**ry **C**hicken!
*   **P**roteins: ~10-15%
*   **F**ats: ~15-30%
*   **C**arbohydrates: ~50-70%

### The "Prudent Diet" (Dietary Goals)
The WHO expert committees advocate for national dietary goals to prevent lifestyle and non-communicable diseases. These guidelines are widely referred to as a **Prudent Diet**:

1. **Total Dietary Fat:** Limit to **15–30%** of total daily energy intake.
2. **Saturated Fat:** Must not exceed **10%** of the total energy intake. Substitute the remaining fat requirement with unsaturated vegetable oils.
3. **Carbohydrates:** Limit refined carbohydrates; consume complex carbohydrates rich in natural dietary fibre.
4. **Salt:** Reduce daily salt intake to an average of **less than 5 grams per day**.
5. **Protein:** Maintain at **10–15%** of the daily intake.
6. **Junk Food:** Avoid empty calories from colas, ketchups, and fast food.
7. **Energy Restriction:** Restrict energy-dense sources like alcohol and excess fats.

**💡 Mnemonic for Prudent Dietary Goals:**
**S**ad **F**rogs **C**ant **S**kip **P**uddles **J**oyfully
*   **S**aturated fats (<10%)
*   **F**ats (15-30%)
*   **C**arbohydrates (complex + fibre)
*   **S**alt (<5g/day)
*   **P**roteins (10-15%)
*   **J**unk food (Avoid)

### Clinical Relevance
*   **Prevention of Non-Communicable Diseases (NCDs):** A balanced and prudent diet is the cornerstone of primordial and primary prevention for coronary heart disease (CHD), hypertension, diabetes mellitus, and obesity. 
*   **Physiological Adaptation:** The baseline balanced diet must be dynamically modified according to the specific physiological states of an individual. For example, periods of active growth, pregnancy, and lactation demand extra calories and proteins, while specific medical disorders like diabetes require strict carbohydrate and glycemic control.
*   **Supplementary Action of Proteins:** In heavily vegetarian communities, combining cereals (which are naturally deficient in lysine and threonine) with pulses (which are deficient in methionine) creates a balanced essential amino acid profile that closely mimics animal proteins. This is a highly practical way to prescribe a balanced diet for lower-socioeconomic strata patients.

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
