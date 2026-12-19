---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 928
---
# Insulin-Glucagon Ratio

### Concept of the Insulin-Glucagon Ratio

*   [[Insulin]] and [[glucagon]] exert opposing effects on [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]], fat metabolism, and [[Metabolic Changes During Lactation#Protein Metabolism|protein metabolism]].
*   Because of these antagonistic actions, the net metabolic status of the body—whether it is storing energy or mobilizing it—is determined not by the absolute concentration of either hormone alone, but by the **insulin-glucagon molar ratio (I/G ratio)** in the plasma [i], [ii].
*   A delicate balance between the secretion of these two hormones from the endocrine pancreas is absolutely crucial for maintaining normal metabolic functions and glucose homeostasis [iii].

### Metabolic Roles of the Two Hormones

*   **Insulin (The Hormone of Energy Storage):** Secreted by the [[beta cells]], it is an **anabolic hormone**. It promotes the storage of nutrients by being glucopenic, glycogenic, anti-gluconeogenic, anti-lipolytic, and anti-ketotic [iii].
*   **Glucagon (The Hormone of Energy Release):** Secreted by the [[alpha cells]], it is a **catabolic hormone**. It mobilizes energy reserves by being prodiabetogenic and proketogenic [iii].

### Physiological Variations in the I/G Ratio

The I/G ratio fluctuates markedly depending on the dietary state and energy requirements of the body [ii]. 

*   **High I/G Ratio:** When the need for energy mobilization is low and nutrient availability is high (e.g., after a large carbohydrate meal), the ratio is high. This physiological state favors the deposition of [[glycogen]], [[Protein|protein]], and fat [ii].
*   **Low I/G Ratio:** When energy is actively needed (e.g., during fasting or starvation), the ratio is low. This favors glycogen breakdown ([[glycogenolysis]]), [[gluconeogenesis]], and [[lipolysis]] [ii].

#### Table: Insulin-Glucagon Molar Ratios in Various Clinical and Dietary Conditions

| Condition | Hepatic Glucose Status | Approximate I/G Ratio |
| :--- | :--- | :--- |
| **States of Glucose Availability** | | |
| Large carbohydrate meal | 4+ (Storage) | 70 |
| Constant intravenous glucose infusion | 2+ (Storage) | 25 to 30 |
| Small meal / Balanced diet | 1+ (Storage) | 3 to 7 |
| **States of Glucose Need** | | |
| Overnight fast | 1+ (Production) | 1.0 to 2.3 |
| Low-carbohydrate diet | 2+ (Production) | 1.8 |
| Prolonged starvation (e.g., 3 days) | 4+ (Production) | 0.4 |

### Special Scenarios and Protein Ingestion

The secretion of both insulin and glucagon is uniquely modified by the conditions that precede a stimulus [ii].

*   **Standard Protein Meal:** Ingestion of a protein meal or infusion of glucogenic [[amino acids]] (like [[arginine]]) stimulates the secretion of *both* insulin and glucagon. This is a highly protective physiological mechanism: while insulin promotes the cellular uptake and storage of the absorbed amino acids, the concurrently secreted glucagon prevents the development of life-threatening [[Hypoglycemia in neonate|hypoglycemia]] [iv]. In this balanced state, the I/G ratio rises slightly to about **3.0** [ii].
*   **Protein Meal During Starvation:** If an individual has been starving for 3 days (baseline I/G ratio of 0.4) and receives an infusion of arginine, the ratio drops even further to **0.3**, heavily favoring continued energy mobilization [ii]. 
*   **Protein Meal During Glucose Infusion:** If a protein meal is ingested while an individual is receiving a constant glucose infusion (baseline I/G ratio of 25), the ratio skyrockets to **170**. This massive spike occurs because the amino acids cause insulin secretion to rise sharply, while the usual glucagon response to protein is completely abolished by the abundance of circulating [[glucose]] [ii].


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
