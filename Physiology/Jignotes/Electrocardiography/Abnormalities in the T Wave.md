---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 266
---

# Abnormalities in the T Wave

### Normal Physiology of the T Wave

The [[T wave]] represents ventricular repolarization on the electrocardiogram. In a healthy heart, it normally follows the same direction as the QRS complex deflections. When observing the [[chest leads]], the T wave is generally positive in the left-sided leads as well as in V2, whereas in lead V1 it can present as either positive or negative. 

> [!warning] Diagram Alert
> standard electrocardiogram tracing highlighting the normal p wave, qrs complex, and t wave morphology

### Electrolyte Abnormalities Affecting the T Wave

Alterations in plasma electrolytes profoundly affect the morphology of the T wave due to their role in cardiac action potential repolarization. 

*   **[[Hyperkalemia]]**: The earliest electrocardiographic sign of elevated plasma potassium is the appearance of tall, thin, and peaked T waves. As potassium levels continue to rise, this may be accompanied by a prolonged [[PR interval]] and a broadened QRS complex.
*   **[[Hypokalemia]]**: A decrease in plasma potassium prolongs the [[QT interval]] and causes flattening or inversion of the T wave. This is frequently accompanied by a prominent [[U wave]] and a depressed [[ST segment]].
*   **[[Hypercalcemia]]**: Elevated levels of serum calcium can result in flat T waves and a characteristically shortened QT interval.

> **Mnemonic:** 
> To remember potassium's effect on the T wave, use **"Hyper High, Hypo Low"**:
> *   **Hyper**kalemia = **High** (peaked) T waves
> *   **Hypo**kalemia = **Low** (flat/inverted) T waves

> [!warning] Diagram Alert
> electrocardiogram comparison showing tall peaked t waves in hyperkalemia versus flat inverted t waves and prominent u waves in hypokalemia

### Myocardial Ischemia and Infarction

Ischemic events alter the resting membrane potential and the repolarization currents of the myocardium, leading to distinct T wave changes depending on the severity and timeline of the disease.

*   **Myocardial Ischemia**: Mild ischemia, such as that experienced during [[angina pectoris]], typically presents with an inverted T wave.
*   **[[Myocardial Infarction)|Acute Myocardial Infarction]] (AMI)**: 
    *   *Late Established Pattern (days to weeks):* The T waves become symmetric and deeply inverted in the electrocardiographic leads that previously exhibited ST segment elevation. Conversely, the T waves become tall in the leads that initially showed reciprocal ST segment depression. 
    *   *Very Late Pattern (months to years):* The abnormal Q waves persist, but the inverted T waves may gradually return to their normal upright configuration.

### Pharmacological Toxicity and Genetic Syndromes

*   **Digitalis Toxicity**: Toxic levels of cardiac glycosides like digitalis can alter repolarization, classically producing a biphasic T wave alongside other changes like delayed afterpotentials.
*   **Long QT Syndrome (LQTS)**: In patients with this congenital or acquired condition, the T wave is notably delayed due to a prolonged [[ventricular action potential]], which visibly lengthens the QT interval. This places the patient at high risk for lethal [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]] such as Torsades de pointes.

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
