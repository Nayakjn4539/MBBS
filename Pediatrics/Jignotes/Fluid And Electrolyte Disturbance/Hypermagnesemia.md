---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 55
---

# Hypermagnesemia

**Hypermagnesemia** is defined as an abnormally high concentration of magnesium in the blood, typically a serum magnesium level greater than 2.5 mg/dL. While it is generally an uncommon condition in children, it can result in severe and potentially life-threatening cardiovascular and neuromuscular complications if left untreated.

#### Causes and Etiology
Since the kidneys are the primary regulators of magnesium balance, any condition that impairs renal excretion or involves an overwhelming exogenous load of magnesium can lead to hypermagnesemia.
*   **Impaired Renal Excretion:** The most common cause is [[chronic kidney disease]] (CKD) or acute renal insufficiency, where the kidneys are unable to effectively clear magnesium.
*   **Excessive Intake:** Overuse of magnesium-containing antacids, laxatives, or enemas.
*   **Neonatal Setting:** Neonates born to mothers who were administered intravenous [[magnesium sulfate]] for the treatment of [[preeclampsia]] or [[eclampsia]] are at a high risk of developing neonatal hypermagnesemia.

#### Clinical Features
The clinical manifestations of hypermagnesemia depend on the severity of the elevation and primarily affect the central nervous system, neuromuscular junction, and cardiovascular system.
*   **Mild to Moderate Elevation:** 
    *   Nausea and vomiting.
    *   Cutaneous flushing and a feeling of warmth.
    *   Lethargy, generalized weakness, and dizziness.
*   **Severe Elevation:** 
    *   **Neuromuscular Effects:** Depression or loss of deep tendon reflexes (an early sign of impending toxicity), profound muscle weakness, which can progress to [[coma]] and fatal respiratory depression or arrest.
    *   **Cardiovascular Effects:** Hypotension, [[bradycardia]], and electrocardiogram (ECG) changes such as prolongation of the PR, QRS, and QT intervals. This can rapidly deteriorate into severe [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]], complete heart block, and ultimately asystole.

**Mnemonic to remember Hypermagnesemia Symptoms:**
***"MAG drags you DOWN"***
*   **M**uscle weakness / absent reflexes
*   **A**rrhythmias (bradycardia, heart block)
*   **G**I issues (nausea, vomiting)
*   **D**izziness / lethargy
*   **O**xygen issues (respiratory depression)
*   **W**idespread flushing
*   **N**eonatal risk (if mother received Mg)

#### Diagnosis
*   **Serum Electrolytes:** Confirmation via serum magnesium levels > 2.5 mg/dL.
*   **Renal Function Tests:** Blood urea nitrogen (BUN) and serum [[Routine urine analysis|creatinine]] should be assessed to evaluate for underlying [[Acute renal failure\|kidney failure]].
*   **Electrocardiogram (ECG):** Essential to monitor for cardiac toxicity, blockages, or arrhythmias.

#### Management
Treatment strategies depend on the severity of the symptoms and the degree of renal impairment.
*   **Mild or Asymptomatic Hypermagnesemia:** 
    *   Immediate discontinuation of all magnesium-containing medications (e.g., antacids), fluids, or parenteral nutrition. 
    *   Observation and monitoring of renal function and reflexes.
*   **Severe or Symptomatic Hypermagnesemia:**
    *   **Intravenous Calcium:** Calcium gluconate (10% solution) or calcium chloride should be administered immediately as a direct physiological antagonist. Calcium temporarily reverses the cardiac and neuromuscular effects of excess extracellular magnesium without altering the actual magnesium levels. The standard dose is 1 mL/kg of 10% calcium gluconate administered via slow IV push under continuous cardiac monitoring.
    *   **Dialysis:** Hemodialysis or [[peritoneal dialysis]] is the definitive treatment for rapidly clearing magnesium from the bloodstream. It is indicated in patients with chronic kidney disease (CKD) who cannot excrete the excess load, or in patients presenting with life-threatening cardiovascular or neuromuscular symptoms.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise management of hypermagnesemia, starting from removal of magnesium sources to the administration of IV calcium gluconate for cardiac protection, and ending with indications for hemodialysis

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
