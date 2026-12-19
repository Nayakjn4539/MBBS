---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 24
---

# Clearance

### Clearance in Pharmacokinetics

Clearance ($CL$) is a fundamental pharmacokinetic parameter defined as the volume of plasma that is completely cleared of a specific drug or compound per unit of time. It represents the body's efficiency in eliminating a drug and signifies the effective removal of the drug from the systemic circulation.

> [!warning] Diagram Alert
> diagram illustrating a specific volume of plasma entering an organ like the kidney or liver and emerging completely cleared of the drug

#### Formulae and Mathematical Representation
Clearance relates the rate of drug elimination to the plasma drug concentration:

*   **Basic Formula:** $CL = \frac{Rate\ of\ elimination}{Plasma\ concentration}$
*   **Using AUC:** Total clearance ($CL_{tot}$) can also be estimated following a single intravenous bolus dose ($Q$) using the Area Under the Curve ($AUC$):
    $CL_{tot} = \frac{Q\ (Dose)}{AUC_{tot}}$

#### Components of Total Body Clearance
Total body clearance is the sum of all individual organ clearances. The principal organs involved are the kidneys and the liver. 
*   **Renal Clearance:** Excretion of unchanged drug or metabolites via the [[kidney]] (into urine).
*   **Hepatic Clearance:** Removal via drug metabolism (biotransformation by cytochrome P450 enzymes) and excretion into the [[bile]].
*   **Other minor routes:** Include saliva, [[sweat]], tears, [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]], and expired air (from the [[Anantomical development of lungs\|lungs]]).

**Mnemonic** to remember the routes of drug elimination: 
**"R L B S S T M"** $\rightarrow$ **R**eal **L**ife **B**rings **S**weat, **S**aliva, **T**ears, & **M**ilk.
*   **R**enal
*   **L**ungs (expired air)
*   **B**iliary
*   **S**weat
*   **S**aliva
*   **T**ears
*   **M**ilk (breast milk)

#### Clinical Significance
Understanding and calculating Clearance is crucial for rational drug dosage design, especially for continuous or repeated administration.
*   **Maintenance Dose:** Clearance is the primary determinant for calculating the maintenance dose required to achieve and maintain a target steady-state plasma concentration ($C_{pss}$).
    *   *Formula:* $Maintenance\ Dose\ Rate = Clearance \times Target\ C_{pss}$
*   **Steady-State Concentration:** Occurs when the rate of drug administration exactly equals the rate of drug elimination.
*   **Therapeutic Drug Monitoring (TDM):** Monitoring plasma concentration is essential for drugs with a narrow therapeutic index (e.g., [[digoxin]], [[lithium]]). Dosage adjustments rely directly on the individual patient's clearance.
*   **Dose Adjustments in Disease:** Clearance parameters must be adjusted in patients with [[Acute renal failure|renal failure]] or hepatic disease to prevent drug accumulation and subsequent drug toxicity.

#### Kinetics of Elimination
Drug clearance mechanisms generally follow two types of kinetics, depending on the drug concentration and the saturation state of elimination pathways (enzymes and transporters).

| Feature | First-Order Kinetics | Zero-Order Kinetics (Saturation Kinetics) |
| :--- | :--- | :--- |
| **Definition** | A constant *fraction* (percentage) of the drug is eliminated per unit time. | A constant *amount* of the drug is eliminated per unit time. |
| **Clearance Behavior**| Remains constant regardless of plasma concentration. | Decreases as plasma concentration increases. |
| **Rate of Elimination** | Proportional to the plasma drug concentration. | Constant and independent of the plasma drug concentration. |
| **Mechanism** | Concentration-dependent processes (metabolic enzymes/transporters are not saturated). | Occurs when the route of elimination (enzymes/transporters) becomes completely saturated. |
| **Clinical Examples** | Most drugs at standard therapeutic doses. | High doses of [[phenytoin]], [[Alcohol - Acute and Chronic\|ethanol]] (alcohol), theophylline, and high-dose [[Aspirin (Acetyl Salicylic Acid)\|salicylates]]. |

> [!warning] Diagram Alert
> graph comparing first order kinetics exponential decay curve versus zero order kinetics linear decline curve for plasma drug concentration over time

#### Factors Affecting Clearance
1.  **Renal Blood Flow & Glomerular Filtration Rate (GFR):** Decreased GFR in renal impairment drastically reduces renal clearance.
2.  **[[Hepatic Blood Flow]] & Enzyme Activity:** Liver conditions (e.g., hepatic cirrhosis) or concurrent use of enzyme inducers (e.g., [[rifampicin]]) or enzyme inhibitors (e.g., [[cimetidine]]) significantly alter hepatic clearance.
3.  **Plasma Protein Binding:** Only the free, unbound drug is generally available for [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and hepatic metabolism. High plasma protein binding generally restricts clearance unless active tubular secretion is involved.
4.  **Age & Physiology:** Neonates and the elderly typically have reduced clearance capacity due to immature or declining organ function, necessitating lower doses.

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
