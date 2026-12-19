---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 935
---

# Diabetic Ketoacidosis

### Diabetic Ketoacidosis (DKA)

Diabetic ketoacidosis is a life-threatening, acute complication of [[diabetes mellitus]], occurring primarily in patients with severe insulin deficiency (typically Type 1 Diabetes). The profound lack of [[insulin]] shifts the body's metabolism from [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]] to fat metabolism, leading to the accumulation of toxic byproducts.

#### Mechanisms of Ketogenesis and Acidosis
*   **Increased Lipolysis:** Without insulin to suppress it, [[hormone-sensitive lipase]] is highly active, mobilizing massive amounts of [[free fatty acids]] (FFAs) from adipose tissue.
*   **Hepatic Conversion:** In the liver, these FFAs are rapidly oxidized to produce acetoacetic acid. 
*   **Decreased Peripheral Utilization:** The lack of insulin depresses the ability of peripheral tissues to utilize acetoacetic acid for energy. 
*   **Formation of Ketone Bodies:** The excess acetoacetic acid accumulates in the blood (reaching concentrations of 10 mEq/L or more) and is converted into two other [[ketone bodies]]:
    1.  $\beta$-hydroxybutyric acid
    2.  Acetone (a highly volatile compound)
*   **Development of Acidosis:** Acetoacetic acid and $\beta$-hydroxybutyric acid are strong organic acids. Their massive accumulation rapidly depletes the body's buffering systems (like the bicarbonate buffer system), leading to severe [[metabolic acidosis]]. If untreated, blood pH can fall below 7.0, precipitating an acidotic coma and death.

> [!warning] Diagram Alert
> Flowchart showing insulin deficiency leading to lipolysis, hepatic ketogenesis, accumulation of ketone bodies, and resultant metabolic acidosis

#### Clinical Features and Compensatory Mechanisms
The body mounts a profound response in an attempt to compensate for the acidosis and extreme hyperglycemia:

*   **[[Kussmaul Breathing]]:** The respiratory center is strongly stimulated by the acidotic blood, causing rapid and deep respirations. This is an attempt to blow off $CO_2$ and buffer the metabolic acidosis. 
*   **Acetone Breath:** Due to the high volatility of acetone, it is blown off during exhalation, giving the patient's breath a distinct "fruity" or nail-polish-remover odor.
*   **[[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]] and Dehydration:** Massive hyperglycemia exceeds the [[renal threshold]] for glucose, causing [[glycosuria]]. The glucose acts as an osmotic diuretic in the kidney tubules, pulling large volumes of water and electrolytes (such as $Na^+$ and $K^+$) out of the body.
*   **Polydipsia:** Severe dehydration triggers intense thirst.
*   **Renal Compensation:** The kidneys attempt to compensate by generating new bicarbonate and decreasing its excretion, but these stores are rapidly depleted by the overwhelming acid load.
*   **Neurological Decline:** The combination of acidosis, severe dehydration, and hyperosmolarity suppresses the [[central nervous system]], leading to confusion, lethargy, and ultimately diabetic coma. Note: Unlike hypoglycemic coma, a patient in an acidotic diabetic coma will actively display Kussmaul breathing and acetone breath.

#### Laboratory Findings in Severe DKA (Diabetic Coma)

| Blood Constituent | Normal Value (Approximate) | Value in Severe DKA |
| :--- | :--- | :--- |
| **Blood Glucose** | 90 - 100 mg/dL | 400+ mg/dL |
| **Keto Acids** | 1 mEq/L | 30 mEq/L |
| **Blood pH** | 7.4 | 6.9 |
| **Bicarbonate ($HCO_3^-$)** | 27 mEq/L | 5 mEq/L |
| **Chloride ($Cl^-$)** | 103 mEq/L | 90 mEq/L |
| **[[Cholesterol]]** | 180 mg/dL | 360 mg/dL |

*Note: Total body potassium is severely depleted due to osmotic diuresis, but serum potassium may initially appear normal or paradoxically elevated due to the extracellular shift of $K^+$ in exchange for $H^+$ during acidosis.*

#### Physiological Basis of Treatment
Treating diabetic ketoacidosis requires aggressive, systematic reversal of the underlying metabolic and fluid derangements:

1.  **Insulin Administration:** Intravenous regular insulin is given to halt [[lipolysis]] and [[ketogenesis]], allowing peripheral tissues to utilize glucose and ketone bodies, and gradually correcting the metabolic acidosis. 
2.  **Fluid Resuscitation:** Aggressive IV fluids (such as 0.9% normal saline) are needed to restore intravascular volume depleted by osmotic diuresis and to improve renal perfusion.
3.  **Electrolyte Replacement:** [[Potassium]] replacement is critical. Although initial serum $K^+$ may seem high, total body $K^+$ is depleted. As insulin drives glucose and $K^+$ back into the cells, life-threatening [[hypokalemia]] can occur if potassium is not supplemented. 
4.  **Alkali Therapy:** Bicarbonate may be given in extreme cases of acidosis (pH < 6.9) to temporarily buffer the blood, though insulin and fluids alone usually repair the fundamental defect.

> **Mnemonic for DKA Management:**
> **FIE** represents the core physiological priorities in treating DKA:
> **F**luids (to reverse severe dehydration from osmotic diuresis)
> **I**nsulin (to stop ketogenesis and lower glucose)
> **E**lectrolytes (especially Potassium, which shifts rapidly into cells once insulin is given)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
