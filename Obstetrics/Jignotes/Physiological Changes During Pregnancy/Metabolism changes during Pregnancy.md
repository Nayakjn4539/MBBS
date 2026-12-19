---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 43
---

# Metabolism changes during Pregnancy

### Basal Metabolic Rate and Energy Requirements
The total metabolism is significantly increased due to the physiological needs of the growing [[Human Chorionic Gonadotropin|fetus]] and the enlarged gravid uterus. 
*   **Basal Metabolic Rate (BMR):** The BMR is increased to the extent of 10% to 30% higher than the non-pregnant average by the third trimester. An additional 10% increase is observed in cases of multifetal gestation.
*   **Energy Requirements:** The total additional pregnancy energy demands are approximately 77,000 to 80,000 kcal. 
*   **Caloric Distribution:** To support optimal maternal and fetal outcomes, the average additional caloric requirements are:
    *   **First Trimester:** Minimal to no significant increase (+85 kcal/day).
    *   **Second Trimester:** +300 to 350 kcal/day.
    *   **Third Trimester:** +450 to 475 kcal/day.
*   **Weight Gain:** The ideal weight gain depends on the pre-pregnancy body mass index (BMI). A woman with a normal BMI is expected to gain 11–16 kg overall.

### Carbohydrate Metabolism
Pregnancy is inherently a **diabetogenic state** characterized by hyperinsulinemia and peripheral [[Metabolic Syndrome|insulin resistance]] to ensure a continuous supply of glucose to the developing fetus.

*   **Insulin Resistance:** Maximum resistance occurs between 24 and 28 weeks of gestation. 
*   **Hormonal Mediators:** The resistance is primarily driven by human placental lactogen (hPL), with contributing effects from estrogen, progesterone, free cortisol, and placental growth hormone. 
    *   *Mnemonic to remember diabetogenic hormones of pregnancy:* **"CHEAP"**
        *   **C**ortisol
        *   **H**uman Placental Lactogen (hPL)
        *   **E**strogen
        *   **A**drenocortical hormones / **A**nti-insulinases (placental degradation)
        *   **P**rogesterone
*   **Accelerated Starvation:** Due to the altered metabolism, pregnant women undergo rapid lipolysis during short periods of fasting, making them prone to [[Metabolic Acidosis|ketoacidosis]]. 
*   **Renal Glycosuria:** The combination of increased glomerular filtration rate (GFR) and impaired tubular reabsorption capacity often leads to physiological [[glycosuria]].
*   **Fasting Blood Sugar:** Plasma insulin levels are generally increased, resulting in a mild decrease in maternal fasting blood glucose.

> [!warning] Diagram Alert
> Flowchart illustrating the diabetogenic state of pregnancy, showing the release of human placental lactogen and other placental hormones leading to peripheral insulin resistance, hyperinsulinemia, and subsequent transplacental glucose shunting to the fetus.

### Protein Metabolism
Pregnancy is fundamentally an **anabolic state**, characterized by a positive nitrogenous balance.

*   **Total Protein Gain:** Approximately 1000 grams of protein are deposited during the second half of pregnancy (a rate of 5–6 g/day).
*   **Distribution:** At term, the fetus and placenta account for about 500 grams of this protein. The remaining 500 grams are incorporated into maternal tissues (uterus, breasts, and maternal blood).
*   **Amino Acids:** Most amino acid levels in the maternal plasma fall, except for glutamic acid and alanine, which rise. Amino acids are actively transported across the placenta to the fetus.
*   **Nitrogenous Waste:** Because the breakdown of amino acids to urea is suppressed, the blood urea level falls significantly (to 15–20 mg/dL). Blood uric acid and creatinine levels also either remain unchanged or fall slightly.

### Fat and Lipid Metabolism
*   **Fat Storage:** Maternal fat deposition occurs primarily in the early and mid-pregnancy phases, predominantly concentrating as visceral fat.
*   **Hyperlipidemia:** Normal pregnancy is accompanied by maternal hyperlipidemia, ensuring an alternate energy source for the mother while reserving glucose for the fetus. 
*   **Ketogenesis:** Because of the "accelerated starvation" phenomenon, there is an enhanced rate of lipolysis and ketogenesis during periods of fasting or hyperemesis.

### Water and Electrolyte Metabolism
Pregnancy is a state of marked maternal hypervolemia and fluid retention.

*   **Total Body Water:** The total amount of water retained at term averages 6.5 liters. Out of this, the fetus, placenta, and [[amniotic fluid]] account for about 3.5 liters.
*   **Osmolality and Sodium:** The maternal body actively retains approximately 900 mEq of sodium and 300 mEq of potassium. However, due to the disproportionate retention of water, both the serum sodium concentration and the overall plasma osmolality decrease.
*   **Osmoregulation:** There is a resetting of the osmotic thresholds for thirst and arginine vasopressin (AVP/ADH) secretion, creating a new steady state of lower osmolality by 8 weeks. Despite increased production, plasma levels of AVP remain unchanged because of increased metabolic clearance by placental vasopressinase.

| Parameter | Change in Pregnancy | Physiological Reason |
| :--- | :--- | :--- |
| **Total Body Water** | Increased (~6.5 L) | Hypervolemia, fetal and placental requirements. |
| **Total Body Sodium** | Increased (~900 mEq) | Action of estrogen, progesterone, and increased renin-angiotensin-aldosterone activity. |
| **Serum Sodium Level** | Decreased | Hemodilution (water retention exceeds sodium retention). |
| **Plasma Osmolality** | Decreased | Resetting of osmotic threshold for thirst and AVP. |
| **Blood pH** | Slightly Increased | State of mild respiratory alkalosis (compensatory). |

### Calcium and Bone Metabolism
Maternal mineral metabolism strictly adapts to meet the mineralization requirements of the fetal skeleton.

*   **Fetal Demand:** The growing fetus demands approximately 28 grams of calcium, 80% of which is required during the third trimester. 
*   **Calcium Absorption:** Intestinal and renal calcium absorption doubles. This is driven by a physiological rise in the levels of 1,25-dihydroxy vitamin D3. 
*   **Maternal Calcium Levels:** Total maternal calcium levels fall primarily due to a decrease in serum albumin levels. However, the ionized calcium level (which represents 50% of the total and is physiologically active) remains unchanged.
*   **Parathyroid and Calcitonin:** Normal pregnancy does not induce [[hyperparathyroidism]]. Instead, [[calcitonin]] levels increase by 20%, which acts to protect the maternal skeleton from extensive osteoporosis. Serum phosphate levels remain unchanged.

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
