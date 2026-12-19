---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1034
---

# Delamanid

### Classification and Overview
Delamanid is a highly potent, orally active nitroimidazole derivative used exclusively in the management of [[tuberculosis]]. It is classified as a novel antitubercular drug that exhibits potent bactericidal activity and is specifically reserved for the treatment of multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]).

### Mechanism of Action
Delamanid is a prodrug that requires bioactivation by the mycobacterial system to exert its bactericidal effects. 
*   **Activation:** The drug is activated by a specific mycobacterial enzyme, deazaflavin-dependent nitroreductase (Ddn), which is encoded by the **Rv3547 gene**. 
*   **Target:** Following activation, it forms a reactive intermediate metabolite that directly inhibits the production of mycolic acid (specifically methoxymycolic and ketomycolic acids).
*   **Result:** The inhibition of mycolic acid synthesis leads to the disruption of the mycobacterial cell wall, ultimately resulting in the death of the bacillus.

> [!warning] Diagram Alert
> flowchart showing the activation of delamanid prodrug by rv3547 deazaflavin dependent nitroreductase into a reactive intermediate that inhibits mycolic acid synthesis

### Antimicrobial Spectrum and Potency
*   **Target Organism:** Extremely potent against [[Mycobacterium tuberculosis]].
*   **Potency:** Exhibits exceptionally low Minimum Inhibitory Concentrations (MICs) ranging from **0.006 to 0.012 mg/L**. 

### Mechanism of Resistance
The proportion of naturally occurring mutants resistant to nitroimidazole drugs is generally low (e.g., 1 in $10^{-6}$). Resistance to delamanid primarily arises due to failure in the prodrug activation step:
*   **fgd1 mutations**: Mutations altering the structure of the FGD enzyme (F420-dependent glucose-6-phosphate dehydrogenase).
*   **fbiA mutations**: Mutations in genes responsible for the biosynthesis of the F420 coenzyme.
*   **Rv3547 mutations**: Alterations in the deazaflavin-dependent nitroreductase enzyme itself.

### Pharmacokinetics (ADME)
| Parameter | Pharmacokinetic Profile |
| :--- | :--- |
| **Absorption** | Exhibits low absolute bioavailability. Systemic exposure (absorption) is significantly enhanced when taken with a **high-fat meal**. |
| **Metabolism** | Metabolism heavily involves [[albumin]]. Notably, it is **not** metabolized by the hepatic [[Cytochrome P450]] (CYP450) enzyme system, reducing the risk of major drug-drug interactions commonly seen with other antitubercular drugs. |
| **Administration Rule** | Must be taken with food, and dosing should ideally be separated from other medications to maximize absorption. |

### Clinical Uses and Dosage
*   **Primary Indication:** Treatment of pulmonary multidrug-resistant tuberculosis (MDR-TB) in adult patients as part of an appropriate combination regimen.
*   **Dosage formulation:** Available as 50-mg oral tablets.
*   **Standard Regimen:** Administered at a dose of **100 mg twice daily** (with food). 
*   *Note:* In phase III clinical trials, the dose was often switched to **200 mg once daily** after the initial 2 months of intensive treatment to improve patient compliance and ease of administration. 

### Adverse Effects
While generally well-tolerated, it is associated with several notable side effects:
1.  **QT prolongation:** It exerts a modest, but clinically significant, prolonging effect on the [[QT interval]] on the electrocardiogram (ECG). Requires careful monitoring, especially if combined with other QT-prolonging drugs like [[Fluroquinolones|fluoroquinolones]] or bedaquiline.
2.  **Central Nervous System (CNS) effects:** Can cause headaches and insomnia.

---
### Mnemonic
To easily remember the unique pharmacological profile of Delamanid, remember the acronym **DELA**:

*   **D** – **Diet dependent** (Low bioavailability; absorption massively increases with food).
*   **E** – **ECG changes** (Causes QT interval prolongation).
*   **L** – **Lacks CYP metabolism** (Metabolized primarily by albumin, not Cytochrome P450).
*   **A** – **Activated by Rv3547** (It is a prodrug inhibiting mycolic acid).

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
