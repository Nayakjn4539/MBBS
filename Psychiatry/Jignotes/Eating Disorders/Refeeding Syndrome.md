---
status: pending
tags: []
subject: Psychiatry
topic: Eating Disorders
up: 110
---

# Refeeding Syndrome

# Refeeding Syndrome in Eating Disorders

**Overview and Pathophysiology**
Refeeding syndrome is a rare but potentially fatal medical complication that occurs during the aggressive nutritional rehabilitation of severely malnourished patients. In the context of psychiatry, it is most frequently encountered during the inpatient treatment of severe *Anorexia Nervosa* and *Avoidant/Restrictive Food Intake Disorder (ARFID)*. 

When a malnourished patient immediately starts consuming an enormous number of calories, the sudden shift from a state of prolonged starvation (catabolic state) to feeding (anabolic state) triggers a massive release of insulin. This sudden insulin surge forces fluids, electrolytes, and minerals to rapidly shift from the extracellular space into the intracellular compartment. This rapid cellular uptake drastically depletes serum electrolyte levels, leading to severe and life-threatening systemic complications, including seizures, coma, and sudden cardiac death.

**Mnemonic for Key Lab Deficiencies**
To easily remember the classic laboratory findings that plummet in Refeeding Syndrome, think of the phrase:
***P**atients **K**eep **M**aking **T**hings **G**hastly!*
*   **P** = **P**hosphorus (Hypophosphatemia)
*   **K** = **K**alium / Potassium (Hypokalemia)
*   **M** = **M**agnesium (Hypomagnesemia)
*   **T** = **T**hiamine deficiency
*   **G** = **G**lucose intolerance

**Clinical Signs and Complications**
The clinical manifestations of refeeding syndrome affect multiple organ systems due to the widespread depletion of essential intracellular minerals.

| Category | Key Findings & Clinical Explanations |
| :--- | :--- |
| **Laboratory Abnormalities** | • *Hypophosphatemia:* This is the hallmark sign of the syndrome. Severe phosphorus depletion impairs ATP (energy) production, causing widespread cellular and organ dysfunction.<br>• *Hypokalemia:* Dangerously low potassium levels can provoke fatal cardiac arrhythmias.<br>• *Hypomagnesemia:* Exacerbates hypokalemia and causes severe neurological excitability and tremors.<br>• *Thiamine deficiency:* Rapid carbohydrate metabolism depletes thiamine, risking Wernicke's encephalopathy.<br>• *Glucose intolerance:* Hyperglycemia can occur due to the body's suppressed baseline insulin release during prolonged starvation. |
| **Cardiovascular (EKG) Abnormalities** | • *Dysrhythmias:* Directly related to severe potassium and magnesium depletion altering the cardiac action potential.<br>• *Torsades de pointes:* A specific life-threatening ventricular arrhythmia caused by prolonged QT intervals from rapid electrolyte shifts.<br>• *Congestive Cardiac Failure:* The weakened, starved heart muscle cannot handle the sudden increase in fluid volume and metabolic demand, leading to fluid overload and failure. |
| **Physical Symptoms** | • *Edema:* Peripheral swelling occurs due to rapid fluid shifts and sodium retention.<br>• *Respiratory Difficulty:* Diaphragmatic weakness occurs directly due to a lack of phosphorus, which is needed for ATP production in respiratory muscles.<br>• *Muscle Pain and Weakness:* Profound weakness that can progress to rhabdomyolysis (muscle breakdown).<br>• *Gastrointestinal Disturbances:* Severe constipation, diarrhea, and delayed gastric emptying as the atrophied gut attempts to process food. |

**Inpatient Management and Prevention**
Because refeeding syndrome can be fatal, prevention through cautious, highly monitored refeeding is the cornerstone of inpatient management. 

1.  **Start Low and Go Slow:** Hospital staff must never give a severely malnourished patient an unrestricted diet. Nutritional rehabilitation should be initiated with a low-caloric intake, typically around 1,000 to 1,400 kcals/day. Extremely rapid weight gain is dangerous; weight gain should ideally not exceed 1.5 to 2 kg in a fortnight during the initial phase.
2.  **Incremental Increases:** Calories should be increased very slowly, typically by approximately 400 kcals every few days, based entirely on the patient's medical stability and daily lab results.
3.  **Frequent, Small Meals:** To avoid overwhelming the metabolic system and causing a massive, dangerous insulin spike, it is wise to divide the daily caloric allowance into six equal feedings distributed evenly throughout the day.
4.  **Utilization of Liquid Supplements:** Administering liquid food supplements (e.g., Ensure) is highly beneficial. Patients are often less apprehensive about consuming liquids than solid foods, and it allows the clinical team to administer highly precise caloric and macronutrient measurements.
5.  **Vigilant Medical Monitoring:** Intensive monitoring of serum electrolytes (Phosphorus, Potassium, Magnesium), glucose, and fluid balance is strictly required. Any electrolyte deficiencies must be aggressively corrected, often necessitating intravenous replacement before and during the feeding process.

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
