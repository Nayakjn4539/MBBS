---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 27
---

# Monitoring Plasma Concentration of Drugs

### Therapeutic Drug Monitoring (TDM)

Therapeutic drug monitoring (TDM) is the clinical practice of measuring specific drugs at designated intervals to maintain a constant concentration in a patient's bloodstream, thereby optimizing [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]]. 

The core principle behind TDM is that the clinical response (both therapeutic efficacy and drug toxicity) correlates much better with the plasma concentration of the drug than with the administered dose. This discrepancy arises due to interpatient variability in pharmacokinetics such as absorption, bioavailability, [[volume of distribution]], clearabolism, and [[clearance]].

> [!warning] Diagram Alert
> A line graph plotting plasma drug concentration over time showing the therapeutic window, indicating the minimum effective concentration (MEC) at the bottom and minimum toxic concentration (MTC) at the top, with a steady-state drug curve oscillating safely within this window.

#### Indications for Monitoring Plasma Concentration
TDM is not required for all medications. It is specifically indicated under the following scenarios:
*   **Narrow therapeutic index (NTI):** The margin between a therapeutic dose and a toxic dose is exceedingly small (e.g., [[digoxin]], [[lithium]]).
*   **High pharmacokinetic variability:** Patients exhibit significant differences in drug handling due to factors like genetic polymorphisms (e.g., slow versus fast acetylators), renal disease, or hepatic dysfunction.
*   **Non-linear pharmacokinetics:** Small increases in dose lead to disproportionately massive increases in plasma drug levels, risking severe toxicity (e.g., [[phenytoin]]).
*   **Absence of easily measurable clinical endpoints:** When it is difficult to objectively measure the drug's effect clinically (e.g., preventing seizures with antiepileptic drugs compared to measuring [[blood pressure]] for [[antihypertensives]]).
*   **Suspected drug toxicity:** To confirm if an adverse clinical presentation is due to toxic plasma drug levels.
*   **To verify medication adherence:** To check if the patient is actually taking their prescribed medications.
*   **Complex [[drug interactions]]:** When a patient is on a polypharmacy regimen that includes enzyme inducers or inhibitors.

#### Situations Where TDM is NOT Required
*   Drugs with a wide safety margin or high therapeutic index (e.g., [[penicillins]], macrolides, vitamin supplements).
*   When clinical outcomes are easily measurable (e.g., heart rate for beta-blockers, [[Blood glucose homeostasis|blood glucose]] for [[insulin]], [[Abnormalities of Coagulation\|prothrombin time]] for [[Warfarin Sodium\|warfarin]]).
*   Drugs administered as a single dose or for a very short duration.

#### Key Drugs Requiring TDM
Here is an easy and funny mnemonic to remember the major drugs that strictly require TDM:
> **"T**he **L**ittle **P**harmacist **C**an **D**ispense **A**wesome **T**ablets**"**
> *   **T** - Theophylline
> *   **L** - Lithium
> *   **P** - Phenytoin / Phenobarbital
> *   **C** - [[Carbamazepine]] / [[Cyclosporine]]
> *   **D** - Digoxin
> *   **A** - [[Aminoglycosides]] (e.g., [[gentamicin]], [[amikacin]])
> *   **T** - Antidepressant Drugs (TCAs) / [[Tacrolimus]]

#### Target Therapeutic Ranges for Common Drugs
| Drug | Clinical Indication | Recommended Therapeutic Range | Toxic Concentration |
| :--- | :--- | :--- | :--- |
| **Digoxin** | [[Heart failure]], [[Atrial fibrillation]] | 0.5 – 0.9 ng/mL | > 2.0 ng/mL |
| **Lithium** | [[Bipolar disorder]], Acute mania | 0.6 – 1.0 mEq/L (prophylaxis) <br> 1.0 – 1.5 mEq/L (acute mania) | > 1.5 mEq/L |
| **Theophylline** | [[Asthma]], [[Chronic Bronchitis\|COPD]] | 5 – 15 mg/L | > 15 mg/L |
| **Phenytoin** | [[Epilepsy]] | 10 – 20 µg/mL | > 20 µg/mL |
| **Carbamazepine** | Epilepsy, [[Trigeminal neuralgia]] | 4 – 12 µg/mL | > 12 µg/mL |

#### Timing of Sample Collection
To obtain an accurate representation of drug handling in the body, the timing of blood sampling is critical:
1.  **Steady-state concentration (Css):** Blood samples should generally be drawn only after the drug has reached steady state. This takes approximately **4 to 5 elimination half-lives** of the drug. 
2.  **Trough concentration (Cmin):** Sample is taken just before the administration of the next dose. This is the most common parameter measured to ensure the drug stays above the minimum effective concentration and prevents toxicity (especially vital for aminoglycosides and [[vancomycin]]).
3.  **Peak concentration (Cmax):** Sample is taken shortly after the drug is administered (time depends on the route and absorption rate) to document that therapeutic concentrations are being achieved.
4.  *Special Exception for Lithium:* Due to its specific distribution phases, the blood sample for lithium TDM must be drawn exactly **12 hours after the last dose** (usually on the 5th day of initiating therapy).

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
