---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 418
---

# Red Cell Count

### Red Blood Cell Count

The red blood cell (RBC) count, also known as the [[Hemoglobin|erythrocyte]] count, represents the total number of red blood cells present in a specific volume of [[blood]]. It is a crucial hematological parameter used to evaluate the overall oxygen-carrying capacity of the body and is foundational in diagnosing various blood disorders.

#### Normal Values Across Different Demographics
The normal red blood cell count varies significantly based on age and biological sex.

| Demographic Group | Normal RBC Count (millions per mm³ or µL) | Average (millions per mm³) |
| :--- | :--- | :--- |
| **Adult Males** | 4.5 – 6.0 | 5.2 |
| **Adult Females** | 4.0 – 5.5 | 4.7 |
| **Newborns** | 6.0 – 8.0 | ~ 7.0 |
| **Children** | 3.0 – 5.0 | ~ 4.0 |

#### Physiological Variations with Age
The erythrocyte count undergoes dynamic changes from birth through adulthood:
*   **Newborns**: Exhibit the highest RBC count (6–8 million/mm³). This elevated count is primarily due to physiological hemoconcentration and the body's adaptation to intrauterine hypoxia.
*   **Infants (2–4 months)**: The count rapidly decreases to its lowest physiological level as fetal red blood cells are destroyed and the infant's body adjusts to breathing room air.
*   **Children (1–10 years)**: The count slowly increases from one year of age, eventually reaching an average adult-like baseline of about 5 million/mm³ at around 10 years of age.

*Mnemonic to remember the relative hierarchy of RBC counts by group:*
**N**ew **M**en **F**eel **C**old 
*   **N**ewborns (Highest: 6.0–8.0)
*   **M**ales (4.5–6.0)
*   **F**emales (4.0–5.5)
*   **C**hildren (Lowest range: 3.0–5.0)

> [!warning] Diagram Alert
> Line graph showing the physiological variation of the red blood cell count starting from birth, dipping at 2-4 months, and steadily rising through childhood into adulthood

#### Clinical Significance
Alterations in the red blood cell count serve as primary indicators for two major categories of hematological conditions:

1.  **[[Definition and Classification of Anemia|Anemia]]**: A pathological *decrease* in the red cell count (often accompanied by decreases in hemoglobin and hematocrit). This reduction leads to a compromised oxygen-carrying capacity, resulting in tissue hypoxia.
2.  **[[Polycythemia]]**: A pathological or physiological *increase* in the red cell count above normal upper limits. This condition can lead to an increase in blood viscosity, potentially causing sluggish blood flow and an increased risk of [[thrombosis]].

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
