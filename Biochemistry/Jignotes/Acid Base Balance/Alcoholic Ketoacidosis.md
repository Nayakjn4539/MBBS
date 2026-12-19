---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 638
---

# Alcoholic Ketoacidosis

### Pathophysiology of Alcoholic Ketoacidosis

Alcoholic ketoacidosis (AKA) is a complex metabolic derangement typically occurring in patients with chronic alcoholism following a bout of heavy binge drinking, usually accompanied by poor oral intake and recurrent vomiting. The core biochemical trigger is an altered cellular redox state, specifically a markedly elevated **[[NADH]]/NAD+ ratio** in the liver.

#### 1. Alcohol Metabolism and the Redox Shift
The metabolism of [[Alcohol - Acute and Chronic|ethanol]] occurs primarily in the liver via two sequential oxidation steps:
*   **Step 1:** Ethanol is oxidized to acetaldehyde by alcohol dehydrogenase (cytosolic).
*   **Step 2:** Acetaldehyde is oxidized to acetic acid (acetate) by aldehyde dehydrogenase (mitochondrial).

Both steps consume NAD+ and produce large amounts of NADH. This floods the liver with reducing equivalents, drastically increasing the NADH/NAD+ ratio and altering normal hepatic metabolism.

> [!warning] Diagram Alert
> Flowchart showing ethanol oxidation to acetate with the concomitant conversion of two molecules of NAD+ to NADH, highlighting the resulting high NADH/NAD+ ratio

#### 2. Metabolic Consequences of High NADH/NAD+ Ratio
The abundance of NADH forces several reversible dehydrogenase reactions to run backward, severely disrupting energy production and glucose homeostasis:
*   **Shift from Pyruvate to Lactate:** [[Pyruvate]] is reduced to lactate by [[lactate dehydrogenase]] to regenerate some NAD+. This depletes pyruvate and leads to [[Metabolic Acidosis|lactic acidosis]].
*   **Shift from Oxaloacetate to Malate:** [[Oxaloacetate]] (OAA) is reduced to malate by malate dehydrogenase.
*   **Inhibition of Gluconeogenesis:** Depletion of both pyruvate and oxaloacetate removes the primary substrates for [[gluconeogenesis]], frequently resulting in fasting [[Hypoglycemia in neonate|hypoglycemia]].
*   **Suppression of the TCA Cycle:** The lack of oxaloacetate prevents Acetyl-CoA from condensing into [[citrate]], effectively halting the tricarboxylic acid cycle (TCA cycle).

#### 3. The Shift to Ketogenesis
With the [[Citric Acid Cycle|TCA cycle]] blocked, the Acetyl-CoA produced from concurrent [[Hepatic Fatty Acid Oxidation\|fatty acid oxidation]] (which is accelerated due to starvation-induced [[glucagon]] release and low [[insulin]]) accumulates in the liver. 
*   The excess Acetyl-CoA is shunted directly into **[[ketogenesis]]**, producing large quantities of [[ketone bodies]] (acetoacetate, beta-hydroxybutyrate, and acetone).

### The Ketone Profile in Alcoholic Ketoacidosis

The extraordinarily high NADH levels in AKA uniquely alter the ratio of circulating ketone bodies:
*   **Normal physiological state:** The ratio of beta-hydroxybutyrate to acetoacetate is approximately **1:1**.
*   **In Alcoholic Ketoacidosis:** The high NADH drives the reduction of acetoacetate into beta-hydroxybutyrate via the enzyme beta-hydroxybutyrate dehydrogenase. The ratio can skyrocket to **6:1 or even 10:1**.

**Diagnostic Pitfall:** Routine urine dipstick tests (e.g., Rothera's test) only detect acetoacetate and acetone. They **do not detect beta-hydroxybutyrate**. Therefore, a patient with severe alcoholic ketoacidosis may paradoxically show weakly positive or even negative urine ketones. 

### Impact on Acid-Base Balance

Alcoholic ketoacidosis typically presents as a **High Anion Gap Metabolic Acidosis (HAGMA)**.

*   **Primary Acidosis:** Accumulation of the unmeasured organic acids beta-hydroxybutyrate, acetoacetate, and [[Lactic Acid Formation\|lactic acid]] consumes the alkali reserve (bicarbonate), dropping the [[Acid Base Equillibrium|blood pH]] and increasing the [[anion gap]].
*   **Mixed Acid-Base Disorders:** Patients often present with complex, mixed acid-base disturbances:
    *   *[[Metabolic alkalosis]]* may coexist due to volume depletion and loss of gastric [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) from severe vomiting.
    *   *[[Respiratory alkalosis]]* may occur due to hyperventilation driven by alcohol withdrawal, pain, or the acidosis itself.

### Clinical Presentation

*   History of chronic alcohol abuse and a recent binge.
*   [[Starvation]] or poor food intake for several days.
*   Nausea, intractable vomiting, and abdominal pain.
*   Severe dehydration, tachycardia, and hypotension.
*   **Fruity breath odor** due to the exhalation of acetone (a volatile ketone body).
*   Altered mental status or agitation (may mimic intoxication or alcohol withdrawal).

### Laboratory Diagnosis

| Laboratory Parameter | Typical Finding in AKA | Biochemical Reason |
| :--- | :--- | :--- |
| **Blood pH** | Decreased (< 7.35) | Accumulation of ketoacids and lactic acid. |
| **Anion Gap** | Elevated (> 12 mEq/L) | Presence of unmeasured anions (beta-hydroxybutyrate, lactate). |
| **Blood Glucose** | Low or Normal | Inhibition of gluconeogenesis due to depleted oxaloacetate and pyruvate; glycogen depletion. |
| **Urine Ketones** | Weakly positive / Negative | Dipsticks detect acetoacetate, but the predominant ketone here is beta-hydroxybutyrate. |
| **Serum Beta-hydroxybutyrate** | Markedly Elevated | Direct measurement reveals the true extent of [[ketosis]]. |
| **Serum Lactate** | Elevated | High NADH shifts pyruvate to lactate. |

### Management Strategy

Management targets the underlying metabolic blocks and nutritional deficits rather than simply giving insulin (as is done in [[diabetic ketoacidosis]]).

1.  **Intravenous Fluids:** Isotonic saline to correct dehydration and promote renal excretion of ketone bodies.
2.  **[[Glucose]] Administration:** Dextrose-containing fluids (e.g., 5% Dextrose in Normal Saline) stimulate insulin release and suppress glucagon. This halts [[lipolysis]] and turns off ketogenesis.
3.  **[[Vitamin B1|Thiamine]] Replacement:** **CRITICAL STEP**. Intravenous thiamine (Vitamin B1) must be administered *before* or *along with* glucose. 
    *   *Reasoning:* Thiamine is a required cofactor for pyruvate dehydrogenase and [[alpha-ketoglutarate dehydrogenase]]. Giving glucose without thiamine can precipitate Wernicke-Korsakoff syndrome and worsen lactic acidosis.
4.  **Electrolyte Correction:** Aggressive repletion of [[potassium]], [[magnesium]], and [[phosphate]], which are typically depleted in chronic alcoholics.

> **Mnemonic for AKA Management:** 
> **"T-G-I-F"**
> **T**hiamine
> **G**lucose
> **I**V Fluids
> **F**ix Electrolytes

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
