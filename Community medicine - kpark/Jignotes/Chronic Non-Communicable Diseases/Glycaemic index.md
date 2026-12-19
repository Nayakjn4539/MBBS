---
status: pending
tags: []
subject: Community medicine - kpark
topic: Chronic Non-Communicable Diseases
up: 94.1
---
# Glycaemic index
The **Glycaemic Index (GI)** of a food is defined as the area under the two-hour blood glucose response curve (AUC) following the ingestion of a fixed portion of test carbohydrate (usually 50 grams), expressed as a proportion (percentage) of the AUC of a standard reference food (which is typically either pure glucose or white bread).

> [!warning] Diagram Alert
> A line graph showing two 2-hour blood glucose response curves (AUC): one with a sharp, high peak representing High GI foods, and a flatter, prolonged curve representing Low GI foods, compared against a standard reference line.

**Physiological Mechanism**
*   *Low GI foods:* Contain different fractions of soluble and insoluble fibres that favour the slow release of sugar into the small intestine. This results in a *prolonged rate* of absorption into the blood and a *reduced peak* in blood glucose levels.
*   *High GI foods:* Contain readily digestible and absorbable sugars that cause a rapid and sharp spike in blood sugar levels.

**Classification of Foods Based on GI**
Foods are classified into three distinct categories based on their GI values.

| **GI Category** | **GI Range** | **Food Examples** |
| :--- | :--- | :--- |
| **Low GI** | ≤ 55 | Most fruits and vegetables (except potatoes, watermelon, and sweet corn), whole grains, pasta foods, beans, lentils. |
| **Medium GI** | 56 – 69 | Sucrose, basmati rice, brown rice. |
| **High GI** | ≥ 70 | Corn flakes, baked potato, some white rice varieties (e.g., jasmine), white bread, candy bars, and syrupy foods. |

**Clinical Relevance**
1. **Diabetes Management:** The concept of the glycaemic index has immense practical utility in the management of diabetes. Low GI diets prevent sudden post-prandial hyperglycemic spikes and help achieve better long-term glycemic control.
2. **Obesity Control:** Because low GI foods digest slowly, they promote a prolonged feeling of satiety, making GI a highly practical tool for the control of obesity. 

**Mnemonics for Easy Recall**

*Mnemonic for GI Ranges (Think of Driving Speeds!)*
*   **Low GI (≤ 55):** *"School Zone"* – Keep it strictly under 55 to ensure a slow, safe, and steady sugar release!
*   **High GI (≥ 70):** *"Highway Speed"* – 70 and above means your blood sugar is racing dangerously fast!

*Mnemonic for High GI Foods:* **C**razy **C**arbs **B**reak **W**aistlines
*   **C**andy bars
*   **C**orn flakes
*   **B**aked potatoes
*   **W**hite bread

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
