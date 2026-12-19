---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Diabetic Drugs And Glucagon
up: 266
---

# Management of Diabetic Ketoacidosis

Diabetic Ketoacidosis (DKA) is an acute, life-threatening metabolic emergency, primarily occurring as a complication of [[Type 1 Diabetes Mellitus]]. It arises from severe insulin deficiency and is often precipitated by factors such as Infection, Trauma, or Severe stress. 

### Clinical Features
Patients with DKA typically present with a spectrum of acute metabolic disturbances:
*   Anorexia, Nausea, and [[Vomiting]]
*   Polyuria leading to severe [[Metabolic Acidosis|Dehydration]]
*   Abdominal pain
*   Hypotension and [[Tachycardia]]
*   Hyperventilation (Kussmaul breathing)
*   Altered consciousness progressing to [[Coma]]

---

### Core Principles of DKA Management

The management of DKA requires urgent hospitalization and continuous monitoring of Vital signs, Blood glucose, Arterial blood pH, Serum electrolytes, and Plasma ketones. 

#### 1. Fluid Resuscitation (Rehydration)
*   **Significance:** Administration of Intravenous fluids is considered the most important initial step in DKA management. Uncontrolled [[Glycosuria]] produces severe osmotic diuresis, leading to profound dehydration and hemoconcentration.
*   **Action:** Rapid rehydration with Normal Saline (0.9% NaCl) restores intravascular volume, improves tissue perfusion, and helps clear counter-regulatory hormones.

#### 2. Insulin Therapy
*   **Drug of Choice:** Regular Insulin administered via the Intravenous route.
*   **Dosing Regimen:** An initial IV bolus dose of **0.1 to 0.2 U/kg**, followed immediately by a continuous IV infusion of **0.1 U/kg/hr**.
*   **Target Response:** A steady fall in Blood glucose by approximately **10% per hour**. If no significant fall is observed in 2 hours, the infusion rate should be doubled.
*   **Mechanism in DKA:** Exogenous insulin completely inhibits [[Lipolysis]] and [[Gluconeogenesis]] (halting the production of new [[Ketone bodies]]) and produces near-maximal stimulation of Glucose uptake.

#### 3. Potassium Replacement
*   **Pathophysiology:** As insulin therapy is instituted and acidosis resolves, [[Potassium]] is rapidly driven back into the intracellular space. This can precipitate life-threatening [[Hypokalemia]] and [[Cardiac arrhythmias]].
*   **Action:** After 2 to 3 hours of starting insulin, add **10-20 mEq/hr** of [[Acute Diarrhoeal Diseases|Potassium Chloride]] (KCl) to the IV fluids. 
*   **Precautions:** Replacement should only be started once urine output is established. Do not give exogenous potassium if the initial Serum potassium is high or if a high degree of [[Atrioventricular block]] is present.

#### 4. Glucose Co-administration
*   **Action:** As Blood glucose levels drop toward 200 mg/dL, [[Glucose]] (typically 5% Dextrose) must be added to the IV fluids alongside the continuing insulin infusion.
*   **Rationale:** Acidosis and ketosis take longer to correct than hyperglycemia. Co-administering glucose prevents [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]] while allowing the continuous administration of insulin needed to clear all Ketones from the blood.

#### 5. Management of Severe Acidosis
*   **Action:** [[Sodium Bicarbonate]] is **not routinely needed**, as the [[Acidosis]] naturally subsides once ketosis is controlled by insulin.
*   **Indications:** Indicated *only* if the Arterial blood pH drops below **7.0**, if acidosis fails to correct spontaneously, or if hyperventilation is exhausting the patient.
*   **Dosing:** 50 mEq of Sodium Bicarbonate added to IV fluid. It must be discontinued once the blood pH rises above 7.1.

#### 6. Phosphate Replacement
*   **Action:** If Serum phosphate is in the low-normal range, an infusion of 3-4 mmol/hr of Potassium phosphate may be advocated.
*   **Precautions:** Faster infusion rates should be avoided as they can precipitate Tetany.

#### 7. Transition to Subcutaneous Insulin
*   Once the Ketoacidosis is resolved and the patient is able to eat, they must be transitioned back to a regular insulin regimen.
*   **Critical Step:** A Long-acting insulin (basal insulin) must be administered subcutaneously *before* the IV insulin infusion is discontinued to prevent rebound hyperglycemia and recurrent [[Ketogenesis]].

---

### Summary of Pharmacotherapy in DKA

| Therapeutic Agent | Route | Dosage / Rate | Primary Goal |
| :--- | :--- | :--- | :--- |
| **Normal Saline** | IV | Rapid bolus/infusion based on deficit | Correct Dehydration and restore tissue perfusion |
| **Regular Insulin** | IV | 0.1-0.2 U/kg bolus, then 0.1 U/kg/hr | Halt Lipolysis, clear Ketones, lower glucose |
| **Potassium Chloride** | IV infusion | 10-20 mEq/hr (added to fluids) | Prevent insulin-induced Hypokalemia |
| **Glucose** (Dextrose) | IV infusion | Added when BG approaches 200 mg/dL | Prevent Hypoglycemia while clearing ketones |
| **Sodium Bicarbonate** | IV infusion | 50 mEq (only if pH < 7.0) | Correct severe, life-threatening Acidosis |

---

> [!warning] Diagram Alert
> flowchart depicting the step by step management of diabetic ketoacidosis from initial fluid resuscitation to subcutaneous insulin transition

### Memory Aid for DKA Management
To easily remember the pillars of DKA treatment, remember that treating DKA requires you to treat the patient like a **K.I.N.G.**:
*   **K** - **Potassium** (Monitor and replace to prevent hypokalemia)
*   **I** - **[[Insulin]]** (IV Regular Insulin to stop ketogenesis)
*   **N** - **Normal Saline** (Aggressive initial fluid resuscitation)
*   **G** - **Glucose** (Add to IV fluids once blood glucose drops to prevent hypoglycemia)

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
