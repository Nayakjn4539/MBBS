---
status: pending
tags: []
subject: Biochemistry
topic: Acid Base Balance
up: 639
---
# Strong Ion Gap

### Concept of the Strong Ion Gap (SIG)

The Strong Ion Gap (SIG) represents a modern, more accurate refinement of the traditional [[Anion Gap]] (AG) used in the assessment of Acid-Base Balance. It is essentially the **Corrected Anion Gap**, designed to account for alterations in the concentrations of weak acids in the [[Blood|blood plasma]], primarily [[albumin]] and [[phosphate]], which can otherwise distort standard gap calculations.

> [!warning] Diagram Alert
> Gamblegram illustrating measured vs unmeasured cations and anions, demonstrating how the Strong Ion Gap accounts for the anionic charge of albumin and phosphate

### The Rationale for Using SIG

The standard Anion Gap is based on the law of electroneutrality, which dictates that the sum of all cations must equal the sum of all anions in the [[Extracellular Fluid]] (ECF). 
Because we only routinely measure [[Sodium]], [[Potassium]], Chloride, and [[Bicarbonate Buffer|Bicarbonate]], the "gap" between measured cations and measured anions represents the pool of unmeasured anions. 

Normally, these unmeasured anions consist largely of negatively charged protein anions (predominantly albumin), alongside sulfate, phosphate, and organic acids. The diagnostic flaw of the traditional Anion Gap lies in its assumption that albumin levels and [[Acid Base Equillibrium|blood pH]] remain normal:

*   **Impact of Hypoalbuminemia:** In states of [[Plasma Proteins|hypoalbuminemia]] (a very common finding in critically ill or malnourished patients), the baseline pool of negatively charged proteins is severely reduced. This artificially narrows the standard Anion Gap and can dangerously mask an underlying High Anion Gap Metabolic Acidosis (HAGMA).
*   **Impact of pH Shifts:** The negative charge on plasma proteins is highly sensitive to the pH of the surrounding fluid. During [[alkalosis]] (increased pH), the negative charge on albumin increases, which can falsely elevate the calculated Anion Gap.

To overcome these mathematical artifacts, the Strong Ion Gap (SIG) provides a corrected value that gives a true reflection of the acid-base status.

### Calculation of the Strong Ion Gap (Corrected AG)

To accurately assess the presence of pathological unmeasured anions (like lactate, ketones, or toxins), the standard Anion Gap must be adjusted for the patient's observed albumin concentration.

The widely used formula for the Strong Ion Gap or **Corrected Anion Gap** is:
> **SIG (Corrected AG)** = Calculated AG + 2.5 × (Normal Albumin [g/dL] – Observed Albumin [g/dL])

*(Note: Normal serum albumin is generally considered to be around 4.0 to 4.5 g/dL).*

### Standard Anion Gap vs. Strong Ion Gap

| Feature | Standard Anion Gap (AG) | Strong Ion Gap (SIG) |
| :--- | :--- | :--- |
| **Primary Formula** | $(Na^+ + K^+) - (Cl^- + HCO_3^-)$ | $Calculated AG + 2.5 \times (Normal Albumin - Observed Albumin)$ |
| **Diagnostic Flaw** | Falsely lowered by hypoalbuminemia; falsely elevated by alkalosis | Accounts for shifts in protein anions and blood pH |
| **Clinical Utility** | Rapid bedside screening tool for [[Metabolic Acidosis]] | Definitive assessment in critically ill patients with altered plasma proteins |
| **Risk of Error** | May misclassify High Anion Gap Metabolic Acidosis as Normal Anion Gap Metabolic Acidosis | Provides a highly accurate diagnosis of occult Metabolic Acidosis |

### Clinical Significance in Metabolic Acidosis

When evaluating a patient for Metabolic Acidosis, failing to calculate the Strong Ion Gap can lead to severe diagnostic errors. 

If a patient presents with hypoalbuminemia, their measured AG may appear perfectly normal (e.g., 10 mmol/L). However, once the SIG formula corrects for the missing albumin, the true gap might be revealed as significantly elevated (e.g., > 18 mmol/L). This forces the clinician to search for underlying causes of a High Anion Gap Metabolic Acidosis (HAGMA) rather than assuming the patient has a Normal Anion Gap Metabolic Acidosis (NAGMA).

Common hidden anions that the SIG helps unmask include:
1.  **[[Ketone bodies]]** (e.g., Acetoacetate, Beta-hydroxybutyrate in [[Diabetic Ketoacidosis]])
2.  **Lactate** (in tissue hypoxia, sepsis, or circulatory failure)
3.  **Toxins** (e.g., [[Aspirin (Acetyl Salicylic Acid)|Salicylates]], Methanol, Ethylene Glycol)
4.  **Uremic acids** (accumulating in [[Acute renal failure|Renal Failure]])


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
