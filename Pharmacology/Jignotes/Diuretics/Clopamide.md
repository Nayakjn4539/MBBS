---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 650
---

# Clopamide

*Please note: Specific information regarding Clopamide is not present in the provided sources. The following comprehensive medical notes are derived from external pharmacological knowledge regarding this specific drug, integrated with the general principles of [[thiazide-like diuretics]] and diuretic therapy which are discussed in the sources. You may want to independently verify this information.*

### **Overview of Clopamide**
Clopamide is a piperidine diuretic that functions as a thiazide-like diuretic. While it lacks the core benzothiadiazine molecular structure of classical [[thiazide diuretics]] (such as [[hydrochlorothiazide]]), its pharmacological actions, therapeutic uses, and side effect profiles are virtually identical. 

### **Mechanism of Action**
*   **Primary Target:** Clopamide binds to and inhibits the Na+-Cl- symporter (NCC) located on the luminal membrane of the early distal convoluted tubule (DCT) of the [[nephron]].
*   **Ion Excretion:** By blocking this transporter, it inhibits the reabsorption of [[sodium]] and chloride, causing them to remain in the tubular lumen.
*   **Diuresis:** The increased concentration of osmotically active ions in the tubule prevents water reabsorption, leading to increased urine output.
*   **Downstream Ionic Shifts:** The increased delivery of sodium to the late distal tubule and [[collecting duct]] stimulates the [[aldosterone]]-sensitive Na+-K+ exchange pump, leading to increased potassium secretion and hydrogen ion secretion.

> [!warning] Diagram Alert
> schematic of the nephron highlighting the early distal convoluted tubule and the blockade of the Na+-Cl- symporter by thiazide-like diuretics

### **Clinical Indications**
*   **Essential Hypertension:** Used to lower [[blood pressure]] either as monotherapy or in combination with other antihypertensive drugs (e.g., beta-blockers, ACE inhibitors).
*   **Edematous States:** Used for the mobilization of edema fluid associated with [[Heart failure|congestive heart failure]], hepatic cirrhosis, or[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]].

### **Pharmacokinetics**
| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Route of Administration** | Administered via the oral route. |
| **Onset of Action** | Diuresis typically commences within 1 to 2 hours post-administration. |
| **Duration of Action** | Exhibits a prolonged duration of action (up to 24 hours), allowing for convenient once-daily dosing. |
| **Excretion** | Primarily eliminated unchanged or as metabolites via the kidneys into the urine. |

### **Adverse Effects**
Because Clopamide behaves identically to thiazide diuretics, it induces a similar spectrum of adverse metabolic and electrolyte disturbances:
*   **Electrolyte Imbalances:**
    *   **[[Hypokalemia]]:** Due to enhanced potassium excretion downstream in the collecting duct.
    *   **[[Hyponatremia]]:** Resulting from excess sodium loss and volume contraction.
    *   **[[Hypomagnesemia]]:** Increased renal excretion of [[magnesium]].
    *   **[[Hypercalcemia]]:** Thiazide-like diuretics uniquely enhance calcium reabsorption in the DCT, decreasing its urinary excretion.
*   **Metabolic Disturbances:**
    *   **[[Gout and Hyperuricemia|Hyperuricemia]]:** Drugs in this class compete with [[Uric Acid Synthesis Inhibitors\|uric acid]] for secretion in the [[proximal convoluted tubule]], potentially precipitating gout attacks.
    *   **[[Diabetes Mellitus|Hyperglycemia]]:** May decrease insulin secretion and tissue sensitivity, impairing glucose tolerance.
    *   **[[Hyperlipidemia]]:** Can cause a transient increase in serum cholesterol and [[triglycerides]].
*   **Systemic Effects:** [[Metabolic alkalosis]] (due to hydrogen ion loss), fatigue, weakness, and rare sulfonamide hypersensitivity reactions (e.g., rashes).

*Mnemonic for Thiazide/Thiazide-like Diuretics Side Effects:*
**hyperGLUC** and **hypoKNa**
*   **Hyper:** **G**lycemia, **L**ipidemia, **U**ricemia, **C**alcemia
*   **Hypo:** **K** (Potassium), **Na** (Sodium)

### **Contraindications and Precautions**
*   **Sulfonamide Allergy:** Like most diuretics, Clopamide is a sulfonamide derivative and should be used with extreme caution or avoided in patients with severe sulfonamide hypersensitivity.
*   **Severe Renal Failure:** Ineffective when the glomerular filtration rate (GFR) falls below 30-40 mL/min; [[loop diuretics]] are preferred in these cases.
*   **Hepatic Encephalopathy:** Diuretic-induced hypokalemia and metabolic alkalosis can precipitate hepatic coma in patients with advanced [[Chronic Liver Disease|liver disease]].
*   **Gout:** Must be monitored closely in patients with a history of [[gouty arthritis]] due to the risk of triggering acute flares.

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
