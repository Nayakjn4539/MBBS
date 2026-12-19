---
status: pending
tags: []
subject: Pediatrics
topic: Kidney And Urinary Tract Disorders
up: 359
---

### Clinical Features of Renal Disease

#### 1. Hematuria
*   **Definition**: Presence of red blood cells in the urine.
*   **Glomerular Causes**: Gross [[hematuria]] in [[Glomerulonephritis#Acute Glomerulonephritis|acute glomerulonephritis]] (GN) is classically described as smoky brown or cola-colored.
*   **Non-glomerular Causes**: The presence of bright red blood generally suggests a non-glomerular etiology, such as kidney stones or vesical stones. 
*   **Infections**: Gross hematuria is a rare finding in [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTI).
*   **Differential Diagnosis (Red Urine)**: Various conditions and substances can impart a red or dark color to the urine without the presence of intact red blood cells. These include hemoglobinuria, myoglobinuria, [[porphyria]], and the ingestion of certain foods (e.g., beetroot). 

> [!warning] Diagram Alert
> Flowchart depicting the clinical approach and differential diagnosis of a child presenting with red urine and hematuria

#### 2. Edema
*   **Acute Glomerulonephritis**: Typically presents with facial puffiness alongside gross hematuria. The [[edema]] associated with acute GN does not pit readily on pressure. If fluid intake is not appropriately restricted, the swelling may progressively increase to involve the hands, feet, and legs.
*   **Nephrotic Syndrome**: Develops more insidiously. It frequently starts with eyelid puffiness that is most prominent in the morning. Over a period of several days, it evolves into classic pitting edema over the feet and legs. 
    *   *Clinical Pearl*: Facial swelling in [[Pediatrics/Jignotes/Kidney And Urinary Tract Disorders/Nephrotic Syndrome|Nephrotic syndrome]] is often initially misdiagnosed by parents or clinicians as an allergy or an insect bite.

#### 3. Oliguria
*   **Definition**: Oliguria in pediatric patients is defined as a urine volume of less than **0.5 mL/kg/hr** for a duration of more than 6 hours.
*   **Pre-renal Causes**: It most commonly results from hypovolemia secondary to conditions like gastroenteritis.
*   **Intrinsic Renal Causes**: Oliguria is a hallmark feature of moderate or severe acute glomerulonephritis, [[Acute kidney Injury|acute tubular necrosis]], and conditions that cause severe glomerular injury such as [[hemolytic uremic syndrome]] (HUS) or [[vasculitis]].

#### 4. Abnormalities of Micturition
*   **Poor Urinary Stream**: In boys, a poor stream (especially noted in the presence of a full bladder) strongly suggests a mechanical obstruction. The most common cause in this demographic is posterior urethral valves.
*   **Persistent Dribbling**: Indicates an abnormal ureteric insertion distal to the bladder neck (e.g., ectopic ureter), or a neurogenic bladder.
*   **Spinal Anomalies**: Infants born with meningomyelocele must be carefully evaluated for associated bladder dysfunction.
*   **Painful Micturition**: Dysuria, flank pain, and ureteric colic are highly suggestive of urinary tract infections (UTI) or the passage of urinary tract calculi.

#### 5. Polyuria and Polydipsia
*   **Tubular Dysfunction**: Impaired urinary concentration is a classic feature of [[obstructive uropathy]] and primary or secondary tubulointerstitial disorders.
*   **Systemic and Electrolyte Causes**:
    *   Deficiency of or resistance to [[antidiuretic hormone]] (ADH), leading to [[diabetes insipidus]].
    *   Osmotic diuresis seen in [[diabetes mellitus]].
    *   Electrolyte disturbances such as **hypokalemia** (e.g., seen in distal renal tubular acidosis) and **hypercalcemia**.

*Mnemonic to remember causes of Polyuria: **D**ouble **D**ouble **H**igh*
*   **D**iabetes mellitus
*   **D**iabetes insipidus
*   **H**ypokalemia (e.g., distal RTA)
*   **H**ypercalcemia

#### 6. Enuresis
*   **Diagnosis**: Primary monosymptomatic [[Surgery/Jignotes/Urinary System/Enuresis|Enuresis]] (bedwetting without other lower urinary tract symptoms) needs to be clinically distinguished from patients with dysfunctional voiding.
*   **Evaluation**: Most children presenting with primary monosymptomatic enuresis have no underlying evidence of structural or functional renal disease. Therefore, a routine urine culture and detailed radiological investigations are generally not necessary in these cases.

#### 7. Hypertension
*   **Clinical Assessment**: Accurate blood pressure measurement is a necessary component of the physical examination in all children, and is particularly crucial in those presenting with disorders of the kidneys or urinary tract.
*   **Etiology**: 
    *   Symptomatic [[Systemic hypertension|hypertension]] in children is chiefly due to an underlying renal parenchymal disease or a renovascular cause.
    *   Routine screening of healthy, asymptomatic children may occasionally detect primary (essential) hypertension.

#### 8. Growth Retardation and Anemia
*   **Growth Retardation**: Poor physical growth is a prominent feature of advanced [[chronic kidney disease]] (CKD, stages 3–5) and various chronic tubular disorders.
*   **Anemia**: A normocytic, normochromic [[Definition and Classification of Anemia|anemia]] is a striking and consistent feature in patients with advanced CKD. Any child presenting with unexplained anemia should be thoroughly evaluated for occult renal disease.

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
