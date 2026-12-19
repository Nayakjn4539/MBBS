---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacotherapeutics
up: 44
---

# Dosage

### Drug Dosage Strategies in Pharmacotherapeutics

Dose is defined as the appropriate amount of a drug required to produce a specific degree of response in a given patient. While typical recommended doses are established from population data for an "average" patient, substantial variations in [[Nicotine#Pharmacokinetics|pharmacokinetics]] and pharmacodynamics necessitate tailored approaches. 

> [!warning] Diagram Alert
> Flowchart demonstrating the decision tree for selecting a dosage strategy based on therapeutic index, measurability of clinical response, and individual patient parameters.

#### 1. Standard Dose
Also referred to as a fixed dose, this approach uses a uniform, pre-defined amount of the drug for the majority of adult patients, without adjusting for individual variables. 
*   **Rationale:** The drug possesses a wide therapeutic index (a large margin of safety), meaning that normal inter-patient variations in drug absorption or drug clearance are unlikely to cause sub-therapeutic or toxic effects.
*   **Characteristics:** Simple to prescribe, promotes high patient compliance, and negates the need for extensive monitoring.
*   **Clinical Examples:**
    *   *[[Teratology and prescribing in pregnancy#Analgesics|Analgesics]]/Antipyretics:* [[Paracetamol]] (500–1000 mg 6-hourly).
    *   *Contraceptives:* Combined [[oral contraceptive pills]].
    *   *Antimicrobial agents:* Mild to moderate infections treated with standard courses of Macrolides (e.g., [[Azithromycin]]) or [[Penicillins]].

#### 2. Regulated Dose
This is an individualized approach where the drug amount is mathematically adjusted according to specific, measurable patient parameters to prevent toxicity or ensure efficacy.
*   **Rationale:** The standard adult dose is unsafe or ineffective due to altered physiological states or extreme variations in body size. 
*   **Key Parameters for Regulation:**
    *   *Body Weight / Body Surface Area (BSA):* Primarily used in paediatric pharmacology and for calculating precise amounts of anticancer drugs (cytotoxics) to avoid severe bone marrow suppression. 
    *   *Renal Function:* Doses of drugs excreted unchanged by the kidneys are regulated using creatinine clearance parameters (e.g., [[Aminoglycosides]], [[Vancomycin]]).
    *   *Hepatic Function:* Dosage reduction in the presence of [[Primary Biliary Cirrhosis|liver cirrhosis]] for drugs with high first-pass metabolism or extensive hepatic clearance (e.g., [[Lidocaine]], Propranolol).
*   **Clinical Examples:** 
    *   [[Gentamicin]] dosed in mg/kg and frequency adjusted via glomerular filtration rate estimates.
    *   [[Cyclophosphamide]] calculated per square meter of Body Surface Area.

#### 3. Target Level Dose (Target Level Strategy)
This strategy computes a specific dose designed to reach and maintain a precise steady-state plasma concentration ($C_{ss}$) of the drug. 
*   **Rationale:** Used when a drug has a narrow therapeutic window and the clinical effect is not immediately observable or is used prophylactically (e.g., preventing seizures or arrhythmias).
*   **Key Components:**
    *   **Loading Dose:** A single large dose (or series of doses) given to rapidly fill the [[volume of distribution]] and achieve the target plasma drug concentration immediately.
    *   **Maintenance Dose:** Smaller doses given at regular intervals to replace the amount of drug eliminated over time, sustaining the steady-state concentration.
    *   **Therapeutic Drug Monitoring (TDM):** Active measurement of the drug in the blood to guide dose adjustments.
*   **Clinical Examples:**
    *   [[Digoxin]] in [[Heart failure|congestive heart failure]] (target plasma concentration: 0.5–1.4 ng/mL).
    *   [[Lithium]] in [[bipolar disorder]] (target plasma concentration: 0.6–1.0 mEq/L).
    *   [[Phenytoin]] in [[epilepsy]] (target plasma concentration: 10–20 µg/mL).

#### 4. Titrated Dose
In this method, the dose is gradually adjusted (stepped up or down) over time based on the direct observation of the patient's biological response until the specific therapeutic goal is achieved or dose-limiting [[Oral Contraceptive Pills#Adverse Effects|adverse effects]] occur.
*   **Rationale:** Employed when the therapeutic endpoint is easily and objectively measurable, but the required dose to achieve it varies wildly among patients. 
*   **Characteristics:** Often requires starting with a low dose ("start low, go slow") to mitigate initial side effects, increasing incrementally.
*   **Clinical Examples:**
    *   *Antihypertensive drugs:* Doses of ACE inhibitors (e.g., [[Enalapril]]) or Beta-blockers (e.g., Metoprolol) are titrated to achieve a target [[blood pressure]].
    *   *Antidiabetic medications:* [[Insulin]] and Oral hypoglycemic agents are titrated against fasting and post-prandial [[Blood glucose homeostasis|blood glucose levels]].
    *   *[[Opioid analgesics]]:* [[Morphine]] or [[Fentanyl]] titrated against the patient's subjective relief of pain.
    *   *[[Antiparkinsonian drugs]]:* [[Dopamine Precursor - Levodopa|Levodopa]] dose titrated against relief of bradykinesia and rigidity.

---

### Summary Comparison Table of Dosage Strategies

| Dosage Strategy | Core Principle | Primary Indication | Clinical Examples |
| :--- | :--- | :--- | :--- |
| **Standard Dose** | One uniform dose for most patients | Drugs with high safety margin; no major individual variation | Paracetamol, [[Oral contraceptives]], [[Amoxicillin]] |
| **Regulated Dose** | Dose calculated via specific patient metrics | Altered clearance pathways or toxicity risk tied to body size | Aminoglycosides, Anticancer drugs |
| **Target Level Dose** | Dose calculated to hit a specific plasma drug concentration | Narrow therapeutic index; clinical effect is hard to instantly measure | Lithium, Digoxin, Phenytoin |
| **Titrated Dose** | Dose adjusted incrementally based on clinical response | Easily measurable biological effect with high inter-patient variability | Insulin, Antihypertensive drugs, Opioids |

---

**Mnemonic to remember the four dosage strategies:**
**"S**ome **R**eally **T**hink **T**wice**"**
*   **S** = **Standard Dose**
*   **R** = **Regulated Dose**
*   **T** = **Target Level Dose**
*   **T** = **Titrated Dose**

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
