---
status: pending
tags: []
subject: Biochemistry
topic: Regulation Of Blood Glucose
up: 346
Date: 2026-10-16
Time: 12:20
video link:
---

# Diabetic Ketoacidosis

### Pathophysiology of Diabetic Ketoacidosis

Diabetic Ketoacidosis (DKA) is a life-threatening, acute metabolic complication most commonly associated with poorly controlled or undiagnosed [[Type 1 Diabetes Mellitus]]. It represents a state of severe metabolic starvation in the midst of plenty, triggered by an absolute or relative lack of [[insulin]] and a concurrent excess of counter-regulatory hormones such as [[glucagon]], [[epinephrine]], and [[cortisol]].

**1. Altered Carbohydrate Metabolism and Hyperglycemia**
*   **Decreased Glucose Uptake:** The absence of insulin prevents the translocation of [[Glucose Transporters|GLUT4 transporters]] to the cell membranes in skeletal muscle and adipose tissue. Glucose cannot enter these cells, remaining trapped in the bloodstream and leading to [[Diabetes Mellitus\|hyperglycemia]].
*   **Accelerated Gluconeogenesis:** A high glucagon to insulin ratio signals the liver to exist in a continuous fasting state. Key gluconeogenic enzymes are induced, and [[oxaloacetate]] is continuously siphoned away from the [[Citric Acid Cycle|TCA cycle]] to produce new glucose.

**2. Altered Lipid Metabolism and Ketogenesis**
*   **Uninhibited Lipolysis:** Without insulin to inhibit it, [[hormone-sensitive lipase]] in adipose tissue becomes highly active. This leads to the massive breakdown of stored [[triacylglycerols]], releasing a flood of [[free fatty acids]] (FFAs) and [[glycerol]] into the circulation.
*   **Excess Acetyl-CoA:** The liver takes up these FFAs and undergoes rapid $\beta$-oxidation, resulting in the massive generation of [[Acetyl-CoA carboxylase|acetyl-CoA]].
*   **The Shift to Ketogenesis:** Because oxaloacetate is depleted for [[gluconeogenesis]], the TCA cycle becomes sluggish. The excess acetyl-CoA cannot efficiently enter the TCA cycle and is instead diverted into the ketogenic pathway to form [[ketone bodies]]. 

**3. Acid-Base Imbalance and Dehydration**
*   **Metabolic Acidosis:** The primary ketone bodies produced are acetoacetate and beta-hydroxybutyrate. These are moderately strong organic acids (pKa ~4) that readily dissociate, releasing large amounts of protons ($H^+$) into the blood. This rapidly depletes the [[bicarbonate buffer]] system, causing a high-anion-gap [[metabolic acidosis]]. 
*   **Osmotic Diuresis:** The severe hyperglycemia causes the blood glucose level to exceed the renal threshold (typically > 180 mg/dL). The excess glucose spills into the urine (glycosuria), taking water and electrolytes (such as [[sodium]] and [[potassium]]) with it via osmotic diuresis. This results in profound dehydration and hypovolemia.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of diabetic ketoacidosis from insulin deficiency to ketogenesis and acidosis

### Clinical Presentation

The signs and symptoms of Diabetic Ketoacidosis progress rapidly and are a direct result of the underlying biochemical derangements:

*   **Polyuria and Polydipsia:** Excessive urination due to osmotic diuresis, leading to severe thirst.
*   **Fruity Breath Odor:** Some acetoacetate spontaneously decarboxylates into acetone, a volatile compound excreted via the lungs, giving the breath a distinct "sweet" or fruity smell.
*   **Kussmaul Respirations:** Deep, rapid, and labored breathing representing a respiratory compensation mechanism to blow off $CO_2$ and correct the metabolic acidosis.
*   **Gastrointestinal Symptoms:** Nausea, vomiting, and severe abdominal pain.
*   **Neurological Symptoms:** Headache, drowsiness, confusion, stupor, and eventually coma due to the toxic effects of acidosis and hyperosmolarity on the [[central nervous system]].

*Mnemonic to remember DKA Presentation:*
**DKA is a D-K-A Emergency!**
*   **D** – **D**ehydration / **D**elirium
*   **K** – **K**ussmaul breathing / **K**etones / **K**alemia (Potassium imbalances)
*   **A** – **A**bdominal pain / **A**cidosis / **A**cetone breath

### Laboratory Evaluation

A standard diagnostic workup for a patient in suspected Diabetic Ketoacidosis demonstrates the classic triad of hyperglycemia, high anion gap metabolic acidosis, and ketonemia/ketonuria.

| Laboratory Parameter | Expected Finding in DKA | Biochemical Rationale |
| :--- | :--- | :--- |
| **Blood Glucose** | Markedly Elevated (often > 250-600 mg/dL) | Lack of cellular uptake and uninhibited hepatic gluconeogenesis. |
| **Arterial Blood pH** | Decreased (< 7.35) | Accumulation of ketoacids depletes the bicarbonate buffer. |
| **Serum Bicarbonate** | Decreased (Often < 15 mEq/L) | Consumed while neutralizing the excess $H^+$ from ketone bodies. |
| **Urine Ketones** | Strongly Positive (+++) | Measured primarily via Rothera's test, which reacts with acetoacetate and acetone. |
| **Serum Potassium** | May appear Normal or Elevated initially, but total body store is Depleted | Acidosis drives $H^+$ into cells in exchange for intracellular $K^+$, pulling it into the bloodstream. However, massive amounts of $K^+$ are actually lost in urine due to osmotic diuresis. |

*Note on Ketone Testing:* Standard urine dipsticks (like Rothera's test) typically detect acetoacetate and acetone but do not detect beta-hydroxybutyrate, which is actually the predominant ketone body produced during severe [[ketosis]].

### Management and Treatment Principles

The management of Diabetic Ketoacidosis requires urgent correction of the fluid deficit, hyperglycemia, and electrolyte imbalances.

1.  **Vigorous Intravenous Fluids (Rehydration):** 
    *   The first and most critical step. IV normal saline is administered to restore circulating blood volume, correct the profound dehydration caused by osmotic diuresis, and improve renal perfusion to help flush out excess glucose.
2.  **Continuous Insulin Infusion:** 
    *   Intravenous short-acting insulin is given to reverse the catabolic state. 
    *   Insulin immediately halts [[lipolysis]] and hepatic [[ketogenesis]] while facilitating glucose entry into cells. 
3.  **Potassium Replacement:**
    *   As insulin therapy begins, it drives both glucose and potassium back into the cells. Because the patient's total body potassium is already profoundly depleted, insulin administration can trigger a sudden, fatal drop in serum potassium (hypokalemia).
    *   *Critical Step:* Potassium must be continuously monitored and aggressively replaced alongside insulin to prevent cardiac arrhythmias.
4.  **Bicarbonate Administration:**
    *   Only considered in cases of extreme, life-threatening metabolic acidosis (usually pH < 6.9 or 7.0), as insulin and fluids generally reverse the acidosis by halting new ketone production.

*Mnemonic for DKA Management:*
**F I K** (Fix It Kwik!)
*   **F** – **F**luids (Aggressive IV hydration)
*   **I** – **I**nsulin (IV regular insulin)
*   **K** – **K**+ (Potassium monitoring and replacement)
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
