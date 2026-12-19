---
status: pending
tags: []
subject: Obstetrics
topic: Physiological Changes During Pregnancy
up: 34
---

# Weight Gain changes during Pregnancy

### Physiological Changes During Pregnancy: Weight Gain

**Overview of Normal Weight Gain**
In a normal singleton pregnancy, a variable amount of weight gain is a constant physiological phenomenon. Maternal nutrition and weight gain during pregnancy are directly related to the final newborn weight. 

*   **Total Weight Gain**: For a healthy woman with a normal body mass index (BMI), the average total weight gain is approximately **11 kg (24 lb)**.
*   **Distribution**: The weight gain is progressive and distributed unevenly throughout the pregnancy:
    *   **First Trimester**: About **1 kg**. *(Note: In the early weeks, a patient may actually lose weight due to nausea and vomiting of pregnancy)*.
    *   **Second Trimester**: About **5 kg**.
    *   **Third Trimester**: About **5 kg**. The weight gain is progressive until the last 1 or 2 weeks, when the weight typically remains static.

**Recommended Weight Gain Based on BMI**
Ideally, the target weight gain during pregnancy should be tailored to the mother's pre-pregnancy body mass index. BMI is calculated as Weight (kg) / Height (m)². The Institute of Medicine (IOM) provides specific recommendations for weight gain based on these categories:

| Pre-pregnancy BMI Category | BMI Range (kg/m²) | Recommended Total Weight Gain |
| :--- | :--- | :--- |
| **Underweight** | < 18.5 | 12.5 – 18 kg (28 – 40 lbs) |
| **Normal Weight** | 18.5 – 24.9 | 11.5 – 16 kg (25 – 35 lbs) |
| **Overweight** | 25.0 – 29.9 | 7 – 11.5 kg (15 – 25 lbs) |
| **Obese** | ≥ 30.0 | 5 – 9 kg (11 – 20 lbs) |

*(Note: For women carrying a multifetal gestation such as twins, with a normal BMI, the recommended weight gain is higher, approximately 37 to 54 lbs)*.

**Clinical Significance of Abnormal Weight Gain**
Monitoring maternal weight gain at each antenatal visit is crucial, as deviations from the expected trajectory can be early indicators of underlying pathology:

1.  **Excessive or Rapid Weight Gain**: 
    *   A rapid gain in weight of **more than 0.5 kg (1 lb) per week** or **more than 2 kg (5 lb) per month** in the later months of pregnancy is abnormal.
    *   This is often due to excess fluid retention and may be the earliest clinical manifestation of [[pre-eclampsia]]. These patients require careful supervision.
2.  **Stationary or Falling Weight**: 
    *   If the weight gain is less than normal, remains stationary, or falls during the second half of pregnancy, it strongly suggests the presence of intrauterine growth restriction (IUGR) or [[intrauterine fetal death]] (IUFD).
3.  **Early Pregnancy Weight Loss**:
    *   Often due to simple morning sickness, but persistent cases can progress to severe [[hyperemesis gravidarum]], leading to dehydration, electrolyte imbalance, and starvation.

**Effects of Pre-pregnancy BMI on Pregnancy Outcomes**
Extremes of pre-pregnancy BMI are associated with specific maternal and fetal risks:

*   **High BMI (Overweight/Obese) is associated with increased risks of:**
    *   Miscarriage
    *   Gestational diabetes mellitus (GDM)
    *   Hypertensive disorders of pregnancy (e.g., pre-eclampsia)
    *   Fetal macrosomia
    *   [[Shoulder dystocia]]
    *   Dysfunctional labor and increased rates of [[cesarean section]]
    *   Preterm labor
*   **Low BMI (Underweight) is associated with increased risks of:**
    *   Preterm delivery
    *   Low birth weight baby

> [!warning] Diagram Alert
> Line graph plotting optimal gestational weight gain curves across weeks of gestation for different BMI categories (Underweight, Normal, Overweight, Obese).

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
