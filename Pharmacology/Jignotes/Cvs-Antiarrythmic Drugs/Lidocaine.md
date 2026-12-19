---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 597
---

# Lidocaine

**Lidocaine** is a prototypic **Class Ib antiarrhythmic drug** primarily utilized for the acute, intravenous management of life-threatening [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]]. 

#### Mechanism of Action
*   **Target:** Lidocaine acts by blocking both open and inactivated voltage-gated sodium channels within the myocardium.
*   **State-Dependent Blockade:** It exhibits a high affinity for the *inactivated state* of the sodium channel and rapidly dissociates during diastole. 
*   **Rapid Kinetics:** Recovery from the block is exceedingly fast (Ï„ recovery < 1 second), allowing it to exert its greatest effect on rapidly driven tissues or tissues that remain depolarized for longer periods, such as in myocardial ischemia.
*   **Effect on Action Potential:** Unlike Class Ia agents, Lidocaine accelerates repolarization and effectively *shortens* the action potential duration.
*   **Lack of Atrial Efficacy:** It is entirely ineffective for atrial arrhythmias. Because atrial action potentials are inherently short, the [[Ion channels and pores|sodium channels]] are only in the inactivated state very briefly, which gives Lidocaine ample time to dissociate during the relatively long diastolic recovery period.

> [!warning] Diagram Alert
> mechanism of action of class Ib antiarrhythmic drugs on the cardiac action potential showing shortened repolarization and state-dependent sodium channel blockade

#### Pharmacokinetics
*   **Route of Administration:** It must be administered via the **intravenous (IV)** route because it undergoes extensive first-pass metabolism by the liver. Oral administration is completely inappropriate for systemic antiarrhythmic therapy.
*   **Metabolism:** It is primarily metabolized by hepatic [[cytochrome P450]] enzymes, mostly CYP1A2 with a minor role played by CYP3A4. 
*   **Active Metabolites:** It is dealkylated into two active metabolites:
    *   Monoethylglycinexylidide (MEGX)
    *   Glycine xylidide (GX)
    *   *Clinical pearl:* These metabolites are less potent sodium channel blockers than the parent drug but can contribute significantly to neurotoxicity and convulsions.
*   **Half-Life and Clearance:** It has a relatively short plasma half-life of approximately 2 hours. Clearance is highly dependent on [[hepatic blood flow]]. In patients with reduced cardiac output (e.g., following a [[Myocardial Infarction)|myocardial infarction]] or in [[heart failure]]) or those taking concomitant beta-blockers, the elimination is slowed, and dosages must be reduced to prevent toxicity.

#### Clinical Indications
*   **Ventricular Arrhythmias:** It is the drug of choice for the acute termination of ventricular fibrillation (VF) and ventricular tachycardia (VT).
*   **Ischemic Events:** It is highly effective for treating ventricular arrhythmias arising in the immediate aftermath of an acute myocardial infarction. *Note: Routine prophylactic administration to all MI patients is no longer recommended due to an increased risk of precipitating heart block or worsening heart failure*.
*   **Digoxin Toxicity:** It is utilized intravenously as an alternative treatment for digoxin-induced ventricular tachycardia.

#### Adverse Effects & Toxicity
Lidocaine possesses a fairly wide therapeutic index. Unlike many other antiarrhythmics, its toxicity primarily manifests in the [[central nervous system]] (CNS) rather than the cardiovascular system.

*   **Early Indicator:** [[Nystagmus]] is classically the earliest clinical sign of impending Lidocaine toxicity.
*   **Progressive CNS Symptoms:** As levels rise, patients may experience drowsiness, dysarthria (slurred speech), paresthesia, agitation, and confusion.
*   **Severe Toxicity:** Rapid IV boluses or high accumulating maintenance doses can provoke severe muscle twitching, hallucinations, convulsions (seizures), and eventually [[coma]].

> **Mnemonic for Lidocaine Toxicity:**
> Remember **"SAMS Loco"** (Lidocaine makes the brain go crazy!)
> *   **S**lurred speech (dysarthria)
> *   **A**ltered central nervous system (drowsiness, confusion)
> *   **M**uscle twitching / tremors
> *   **S**eizures
> *   *Bonus:* Eyes go **Loco** = Nystagmus (the most important early sign!)

#### Summary Table: Lidocaine Profile

| Pharmacological Feature | Characteristics |
| :--- | :--- |
| **Antiarrhythmic Class** | Class Ib |
| **Primary Target** | Voltage-gated sodium channels (open and inactivated states) |
| **Effect on AP Duration** | Shortens / Decreases |
| **Primary Indication** | Acute ventricular tachycardia and ventricular fibrillation |
| **Metabolism** | Hepatic via CYP1A2 and CYP3A4; high first-pass metabolism restricts it to IV use |
| **Key Adverse Effects** | CNS toxicity (Nystagmus, [[seizures]], dysarthria, tremor) |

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
