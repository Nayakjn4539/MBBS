---
status: pending
tags: []
subject: Physiology
topic: Energetics And Metabolic Rate
up: 779
---

# Nonexercise Activity Thermogenesis

### Nonexercise Activity Thermogenesis (NEAT)

**Definition and Overview**
*   **Nonexercise activity thermogenesis (NEAT)** refers to the portion of daily [[Nonexercise Activity Thermogenesis|energy expenditure]] that is expended during spontaneous, non-volitional physical activities. 
*   It primarily manifests in the form of small, fidgety movements, posture maintenance, and incidental daily activities rather than structured exercise. 

**Context Within Total Energy Expenditure**
To understand NEAT, it must be placed within the broader context of overall human energetics. Daily energy output is broadly categorized into distinct physiological compartments:
*   **Resting metabolic rate (RMR):** Accounts for the majority of energy expenditure, comprising **60% to 70%** of total daily output. This energy maintains structural integrity, basal cellular functions, and vital organ operations.
*   **Movement / Physical Activity:** Accounts for **25% to 30%** of daily output. This compartment encompasses both purposeful, structured exercise and spontaneous movement (NEAT).

| Component of Energy Expenditure | Proportion of Daily Output | Description |
| :--- | :--- | :--- |
| **Resting metabolic rate** | 60% – 70% | Energy required for basic cellular function, organ maintenance, and basal thermogenesis. |
| **Movement (including NEAT)** | 25% – 30% | Energy utilized for volitional exercise and non-volitional spontaneous activities (fidgeting, posture). |

> [!warning] Diagram Alert
> Pie chart illustrating the compartments of total daily energy expenditure, highlighting Resting Metabolic Rate (60-70%) and Movement/NEAT (25-30%)

### Physiological and Metabolic Significance

**Role in Weight Regulation and Obesity**
*   **Resistance to Weight Gain:** There is significant inter-individual variability in how the body responds to excess caloric intake. When exposed to the same diet, some individuals gain weight more rapidly than others. 
*   Individuals who demonstrate a *slower* rate of weight gain in response to a caloric surplus naturally exhibit increased energy expenditure through elevated NEAT (i.e., more frequent small, fidgety movements).
*   Therefore, NEAT acts as a subconscious physiological buffer against obesity by dissipating excess energy as heat and movement.

**Age-Related Changes in Energy Balance**
*   Throughout adult life, [[Obesity|body weight]] generally increases at a slow but steady rate.
*   Two primary factors contribute to this age-related shift in [[energy balance]]:
    1.  **Decreased physical activity:** A gradual decline in both structured exercise and spontaneous NEAT.
    2.  **Hormonal shifts:** A decreased sensitivity to [[leptin]] (a hormone that normally promotes satiety and energy expenditure) plays a significant role in adult weight gain.

### Clinical Implications

*   **Obesity Management:** Because effective long-term weight loss depends on altering the balance between caloric intake and energy expenditure, addressing deficits in movement is critical.
*   While patients often focus strictly on structured workouts, clinicians should emphasize that maximizing daily nonexercise activity (NEAT) is a fundamental physiological mechanism to increase overall daily energy output and combat slow, progressive weight gain.

***

**Mnemonic:**
To remember the components that make up NEAT, think: **NEAT** keeps you **FIT**!
**F**idgeting
**I**ncidental movements (walking, standing)
**T**witching/Tapping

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
