---
status: pending
tags: []
subject: Physiology
topic: Acid Base Regulation
up: 380
---

# Metabolic Acidosis

### Definition and Core Characteristics
Metabolic acidosis is a primary acid-base disorder characterized by an accumulation of nonvolatile acid or a significant loss of base in the body fluids. 
*   **Primary Defect:** A marked decrease in plasma bicarbonate concentration ([HCO3-]).
*   **pH Alteration:** The arterial blood pH drops below the normal range (< 7.35).
*   **Compensatory Response:** Secondary decrease in arterial partial pressure of carbon dioxide (pCO2) due to hyperventilation.

### The Anion Gap (AG) in Metabolic Acidosis
The [[anion gap]] is a crucial diagnostic tool used to differentiate the underlying causes of metabolic acidosis. It represents the unmeasured anions in the plasma (like proteins, sulfates, and phosphates).
*   **Formula:** AG = [Na+] - ([HCO3-] + [Cl-]).
*   **Normal Value:** Approximately 10 mEq/L (calculated typically as 140 mEq/L Na+ - (25 mEq/L HCO3- + 105 mEq/L Cl-)).

Depending on the anion gap, metabolic acidosis is clinically classified into two major categories:

| Category | Characteristic | Primary Causes |
| :--- | :--- | :--- |
| **High Anion Gap Metabolic Acidosis (Normochloremic)** | Addition of unmeasured endogenous or exogenous acids. | [[Diabetic ketoacidosis]] (DKA), [[Metabolic Acidosis\|Lactic acidosis]], [[Uremia]]/renal failure, Salicylic acid poisoning, Methanol/Ethylene glycol toxicity. |
| **Normal Anion Gap Metabolic Acidosis (Hyperchloremic)** | Direct loss of bicarbonate with a compensatory increase in serum chloride (Cl-). | Severe [[Acute Diarrhoeal Diseases\|Diarrhea]] (loss of alkaline GI secretions), Renal tubular acidosis (RTA). |

> **Mnemonic for High Anion Gap Causes:**
> Remember **MUDPILES**:
> **M**ethanol, **U**remia, **D**iabetic ketoacidosis, **P**araldehyde, **I**soniazid/Iron, **L**actic acidosis, **E**thylene glycol, **S**alicylates.

### Compensatory Mechanisms
The body defends against the severe drop in pH through three integrated mechanisms:

**1. Chemical Buffering (Immediate)**
*   **Extracellular:** The bicarbonate buffer system immediately neutralizes excess H+.
*   **Intracellular:** Excess H+ enters the cells and is buffered by intracellular [[Protein|proteins]] and phosphates.

**2. Respiratory Compensation (Minutes to Hours)**
*   The high [H+] stimulates peripheral and [[central chemoreceptors]].
*   This triggers hyperventilation to increase alveolar ventilation.
*   The resultant "CO2 washout" dramatically decreases pCO2, shifting the equilibrium to raise blood pH back toward normal.

**3. Renal Compensation (Days)**
*   The kidneys undergo structural and functional adaptations to excrete the excess acid load.
*   **Increased H+ Secretion:** Occurs mainly via the Na+-H+ exchanger in the proximal tubule.
*   **Bicarbonate Generation:** The kidneys actively generate and add new bicarbonate back into the extracellular fluid.
*   **Acid Excretion:** H+ is excreted in the urine heavily bound to urinary buffers, primarily as ammonium (NH4+) and titratable acids (like H2PO4-). The urine pH can drop to its maximal acidity of approximately 4.5.

> [!warning] Diagram Alert
> Flowchart demonstrating the interplay of buffering, respiratory hyperventilation, and renal acid excretion in the compensation of metabolic acidosis

### Clinical Features
*   **Respiratory:** Deep, rapid, and labored breathing known as [[Kussmaul breathing]] (acidotic breathing), most classically seen in diabetic ketoacidosis.
*   **Neurological:** High H+ levels severely depress the central nervous system, leading to headache, confusion, lethargy, dizziness, and eventually coma.
*   **Cardiovascular:** Severe acidosis depresses myocardial contractility, causes peripheral vasodilation, and can lead to life-threatening [[cardiac arrhythmias]].
*   **General:** An acetone breath (fruity odor) is characteristically present in patients experiencing diabetic ketoacidosis, separating it from other forms of acidotic coma.

### Diagnosis
An acid-base nomogram is commonly used for a quick evaluation of the arterial blood gas (ABG) sample. 
*   **ABG Profile:** A characteristic simple metabolic acidosis presents with low pH (e.g., 7.30), low plasma [HCO3-] (e.g., 12.0 mEq/L), and an appropriately reduced pCO2 (e.g., 25 mm Hg) reflecting respiratory compensation. 
*   **Urine Analysis:** Calculation of the urinary anion gap and urinary pH helps differentiate between renal (e.g., Renal tubular acidosis) and non-renal (e.g., diarrhea) causes of normal gap acidosis.

### Treatment and Management
Treatment is fundamentally targeted at correcting the underlying cause:
*   **Diabetic Ketoacidosis:** Immediate intravenous administration of [[insulin]], which halts lipolysis and ketone body formation, alongside fluid and electrolyte replacement (especially potassium and sodium).
*   **Lactic Acidosis:** Improving tissue oxygenation and perfusion to halt anaerobic metabolism. 
*   **Bicarbonate Therapy:** Intravenous [[sodium bicarbonate]] (NaHCO3) is reserved for acute, severe acidemia to restore the base deficit and pull the pH out of the life-threatening range. However, it must be administered cautiously to avoid paradoxical intracellular acidosis and hypokalemia.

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
