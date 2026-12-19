---
status: pending
tags: []
subject: Pediatrics
topic: Fluid And Electrolyte Disturbance
up: 49
---

# Hyperkalemia

Hyperkalemia is defined as a serum potassium level exceeding 5.5 mEq/L. It is one of the most serious electrolyte disturbances and can result in severe, life-threatening cardiac arrhythmias.

#### Factitious or Pseudohyperkalemia
A false elevation of serum potassium levels can occur due to:
*   Squeezing of extremities during phlebotomy.
*   Blood sampled from a limb being infused with a potassium-containing fluid.
*   Hemolysis of a standing blood sample.
*   Thrombocytosis and [[leukocytosis]].

#### Etiology 
True hyperkalemia is caused by one or more of three mechanisms: decreased excretion, increased intake, or extracellular shift of potassium.

**1. Decreased Excretion (Renal Causes)**
*   [[Acute kidney injury]] (AKI) or [[chronic kidney disease]] (CKD).
*   **Renal tubular disorders:** Type 4 distal RTA, pseudohypoaldosteronism, urinary tract obstruction.
*   **Endocrine causes:** [[Adrenal insufficiency]] (congenital or acquired), mineralocorticoid deficiency, primary or secondary hypoaldosteronism.
*   **Medications:** ACE inhibitors, angiotensin receptor blockers, potassium-sparing diuretics, NSAIDs, heparin.

**2. Extracellular Shift**
*   [[Acidosis]] (shifts potassium out of the cells in exchange for hydrogen ions).
*   Low insulin state.
*   **Medications:** Beta-adrenergic blockers, digitalis, succinylcholine, fluoride.
*   Hyperkalemic periodic paralysis.
*   [[Malignant hyperthermia]].

**3. Cellular Breakdown (Release of intracellular potassium)**
*   Tumor lysis syndrome.
*   [[Rhabdomyolysis]].
*   Crush injury.
*   Massive hemolysis.

**4. Increased Intake**
*   Inappropriate intravenous or oral potassium supplementation.
*   Packed red blood cells transfusion.

#### Clinical Manifestations
The clinical manifestations of hyperkalemia are predominantly related to muscular and cardiac function due to impaired repolarization of the cellular membrane.
*   **Neuromuscular:** Muscle weakness (skeletal and respiratory), fatigue, paresthesias, neck drop.
*   **Gastrointestinal:** Nausea, vomiting, abdominal distension, ileus.
*   **Cardiovascular:** Cardiac arrhythmias, which can be fatal.

##### ECG Changes
ECG changes appear progressively as the serum potassium concentration rises.

| Serum Potassium Level | Characteristic ECG Findings |
| :--- | :--- |
| **5.5 - 6.5 mEq/L** | Tall, peaked T waves (>5 mm in limb leads and >10 mm in chest leads). |
| **6.5 - 8.0 mEq/L** | Prolonged PR interval, flat P waves, wide QRS complex. |
| **> 8.0 mEq/L** | Absent P waves, bundle branch blocks, sine waves, ventricular fibrillation, asystole. |

> [!warning] Diagram Alert
> ECG strip demonstrating the sequential changes of hyperkalemia: Tall peaked T waves, followed by flattened P waves and prolonged PR interval, widening of the QRS complex, and finally merging into a sine wave pattern

*Mnemonic for ECG progression:* **Tall Peas Prolong Wide Sines** 
(**Tall P**eaked T waves, **Prolong**ed PR interval, **Wide** QRS, **Sine** wave).

#### Management
Severe hyperkalemia (> 7.0 mEq/L) or symptomatic patients with ECG changes is a medical emergency requiring prompt intervention. The first step is the prompt discontinuation of any potassium-containing fluids or medications and initiating continuous ECG monitoring.

*Treatment Mnemonic:* **C BIG K Drop**
*   **C**alcium gluconate (stabilizes membrane)
*   **B**icarbonate (shifts K+ intracellularly)
*   **I**nsulin + **G**lucose (shifts K+ intracellularly)
*   **K**ayexalate (binds K+ in gut)
*   **Drop** (Diuretics / Dialysis to eliminate K+)

**1. Stabilize Myocardial Cell Membrane**
*   **Calcium gluconate (10%):** 0.5–1 mL/kg IV given slowly over 5–10 minutes under cardiac monitoring. It acts immediately and its effect lasts for about 30 minutes. It antagonizes the cardiac toxicity of hyperkalemia. Discontinue if bradycardia develops.

**2. Enhance Intracellular Shift of Potassium**
*   **Glucose and Insulin Infusion:** 0.5–1 g/kg glucose (Dextrose 10%) with 0.1–0.2 Units/kg regular insulin IV over 30-120 minutes. Insulin drives potassium into the cells, and glucose prevents hypoglycemia.
*   **[[Sodium bicarbonate]]:** 1–2 mEq/kg diluted over 10–20 minutes. It shifts potassium intracellularly, acting within 15 minutes and lasting for about 60 minutes.
*   **Beta-2 agonists (Salbutamol):** 5–10 mg nebulized or IV over 30 minutes. It shifts potassium into the cells and its effect may last for 2 hours.

**3. Total Body Potassium Elimination**
*   **Sodium polystyrene sulfonate (Kayexalate):** 1 g/kg administered orally or per rectal enema in 20-30% sorbitol. It acts by exchanging sodium for potassium across the colonic mucosa. Onset is 30–60 minutes and can be repeated every 4-8 hours.
*   **Loop Diuretics (e.g., Furosemide):** Promotes the renal excretion of potassium, provided renal function is maintained.
*   **Kidney Replacement Therapy (Hemodialysis or [[peritoneal dialysis]]):** Indicated for severe symptomatic hyperkalemia, particularly in patients with acute kidney injury, chronic kidney disease, fluid overload, or tumor lysis syndrome.

**4. Additional Management**
*   For patients with primary or secondary hypoaldosteronism, maintenance with stress-dose steroids and mineralocorticoids (fludrocortisone) is required.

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
