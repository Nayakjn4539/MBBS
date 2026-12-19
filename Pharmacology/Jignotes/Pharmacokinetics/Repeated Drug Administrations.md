---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 26
---

# Repeated Drug Administrations

In clinical practice, [[Dermatomyositis#Pharmacotherapy|pharmacotherapy]] rarely consists of a single dose. Most drugs are continually administered, either as a continuous intravenous infusion or in fixed-dose/fixed-time interval regimens, such as taking one tablet every 8 hours. 

*   **Objective:** The primary goal of continuous or repeated administration is to achieve and maintain drug concentrations within a therapeutic response window while minimizing [[Folate#Toxicity|toxicity]] and adverse effects.
*   **Mechanism:** Repeated administration results in the gradual accumulation of the drug in the body until a steady state is achieved.
*   **Determinants:** In the case of multiple oral administrations, the overall plasma concentration of the drug is influenced by both the rate of absorption and the rate of elimination.

### The Plateau Principle (Steady State)

The plateau principle describes the physiological equilibrium reached during repeated or continuous drug administration. 

*   **Definition:** When a constant dose of a drug is given at constant intervals, the plasma concentration of the drug increases due to ongoing absorption and falls due to elimination in each dosing interval. Eventually, the rate of drug elimination equals the rate of drug administration ("rate in" equals "rate out"). At this point, the drug has reached a steady-state concentration or plateau level, and plasma and tissue levels remain relatively constant.
*   **Time to Reach Steady State:** The time it takes to reach the plateau level is independent of the dose size and depends solely on the drug's half-life (t½).
    *   It is generally attained after approximately four to five half-lives.
    *   **1 half-life:** 50% of the steady-state value is achieved.
    *   **2 half-lives:** 75% of the steady-state value is achieved.
    *   **3 half-lives:** 87.5% of the steady-state value is achieved (roughly 90% is achieved in 3.3 half-lives).
    *   **4 to 5 half-lives:** Maximum equilibrium is reached.

> [!warning] Diagram Alert
> Graph showing plasma drug concentration versus time during multiple oral administrations, illustrating the exponential rise with sequential peaks and troughs until a steady-state or plateau level is reached

### Target Level Strategy

The target level strategy is a dosing approach where the dosage regimen is specifically calculated to rapidly attain and safely maintain a desired plasma steady state concentration (target level).

*   **Indications:** This strategy is essential for drugs where clinical effects are not easily quantifiable, the therapeutic window is narrow, or the safety margin is small. For these medications, therapeutic drug monitoring (TDM) is often utilized to correlate drug concentrations with clinical benefits and individualize therapy.
*   **Classic Examples:** Target level strategies are routinely employed for [[anticonvulsants]] (e.g., [[phenytoin]], [[carbamazepine]]), antidepressants, [[lithium]], antiarrhythmics (e.g., amiodarone), [[digoxin]], and certain antimicrobials (e.g., [[gentamicin]]).

**Mnemonic for Drugs Requiring Precise Target Levels / TDM:**
**L**ittle **P**ills **C**an **D**o **A** **T**errible **A**mount of Harm
*   **L** - Lithium
*   **P** - Phenytoin
*   **C** - Carbamazepine
*   **D** - Digoxin
*   **A** - [[Aminoglycosides]]
*   **T** - Theophylline
*   **A** - Antiarrhythmics

#### Components of Target Level Dosing
To successfully implement a target level strategy, prescribers utilize two types of doses:

| Dose Type | Definition & Application | Formula / Parameter |
| :--- | :--- | :--- |
| **Loading dose** | If a drug has a long half-life, waiting 4 to 5 half-lives to reach the plateau level may be clinically unacceptable, especially if rapid effects are warranted. To rapidly achieve the target plasma concentration, a large initial dose (or series of doses) called a loading dose is administered. | The calculation primarily depends on the drug's [[volume of distribution]] (Vd).<br><br> **Loading dose = (Vd × desired steady-state plasma concentration) / F** <br>*(Where F is bioavailability)*. |
| **Maintenance dose** | Once the target steady-state concentration is achieved, the drug is administered at a rate that exactly matches its elimination. This ongoing dosage regimen safely maintains the plasma concentration within the therapeutic range. | Relies heavily on evaluating interpatient variability in pharmacokinetic parameters like [[clearance]] to optimize therapy. |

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
