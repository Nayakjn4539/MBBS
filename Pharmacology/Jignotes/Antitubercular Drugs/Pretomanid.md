---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1035
---

# Pretomanid

Pretomanid is a novel antitubercular agent belonging to the [[nitroimidazoles]] class of antimicrobials. It has gained immense clinical significance due to its prominent role in the treatment of highly resistant forms of tuberculosis, significantly shortening the duration of therapy for patients with few other options.

#### Mechanism of Action
*   **Prodrug Activation:** Pretomanid is administered as a prodrug. It requires activation within the bacterial cell by an enzyme called deazaflavin-dependent nitroreductase (Ddn), which is encoded by the *Rv3547* gene. This activation process is highly dependent on the reduced cofactor F420.
*   **Bactericidal Effect:** Once bioactivated, the drug generates reactive nitrogen species. 
*   **Target:** These highly reactive molecules poison the bacilli and exert their lethal effects by potently inhibiting mycolic acid synthesis, which is essential for the integrity and survival of the mycobacterial cell wall.

> [!warning] Diagram Alert
> flowchart showing the activation of the prodrug pretomanid by deazaflavin-dependent nitroreductase into reactive nitrogen species and subsequent inhibition of mycolic acid synthesis

#### Antimicrobial Spectrum
*   **High Specificity:** The activity of pretomanid is highly specific to ***[[Mycobacterium tuberculosis]]***.
*   **Potency:** It demonstrates a minimum inhibitory concentration (MIC) ranging from 0.015 to 0.25 mg/L against *M. tuberculosis*.
*   **Limitation:** It notably lacks clinically significant antibacterial activity against other species of mycobacteria. 

#### Pharmacokinetics (ADME)
The pharmacokinetic parameters of pretomanid heavily dictate its proper administration:

| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Systemic exposure and bioavailability significantly increase when the drug is administered with food. |
| **Metabolism** | Approximately 20% of the drug is metabolized by the hepatic CYP3A enzyme system. |
| **Pharmacodynamics** | In animal models (e.g., mouse models of TB), nitroimidazoles exhibit time-dependent bactericidal activity. |

#### Clinical Uses and Regimen
Pretomanid is strictly reserved for difficult-to-treat, resistant tuberculosis.
*   **Primary Indication:** It is FDA-approved for the treatment of multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]) and extensively drug-resistant tuberculosis ([[National Tuberculosis Elimination Program|XDR-TB]]).
*   **The BPaL Regimen:** Pretomanid is administered at a standard dose of 200 mg/day orally. It is a critical component of the revolutionary 6-month, three-drug regimen composed of **Bedaquiline**, **Pretomanid**, and **[[Linezolid]]**. 
*   **Outcome:** This specific combination has proven highly effective in phase III trials, drastically reducing the treatment timeline for XDR-TB from 18-24 months down to just 6 months.

#### Adverse Effects
Because pretomanid was registered based on data from a relatively small cohort of patients (~100 patients initially), its full safety profile continues to be elucidated.
*   **Hepatotoxicity:** The drug has been associated with liver injury, although the exact magnitude of this risk and the additive role of its companion drugs (like bedaquiline) are still under active investigation.
*   **Reproductive Toxicity:** Effects on human male fertility have been flagged as a potential concern; studies are currently underway to adequately evaluate this risk.

#### Drug Interactions
*   **CYP3A Substrate:** Because it is partially metabolized by CYP3A, coadministration with moderate or strong CYP3A inducers must be strictly avoided. 
*   **Specific Contraindications:** Coadministration with [[rifampin]] (a potent CYP inducer) significantly reduces pretomanid systemic exposures, which can lead to therapeutic failure.

#### Mechanism of Resistance
The proportion of mutant bacilli resistant to a 5 mg/L concentration of pretomanid is approximately 1 in 10^6. 
*   Resistance primarily arises from structural changes in the FGD enzyme due to point mutations in the *fgd* gene.
*   However, some resistant clinical isolates have been identified that lack these specific *fgd* mutations, indicating that alternative resistance mechanisms likely exist.

#### Mnemonic
To easily remember the key facts about Pretomanid, use the mnemonic **PRET**:
*   **P** - **Prodrug** (activated by Ddn/F420)
*   **R** - **Reactive nitrogen species** (inhibits mycolic acid)
*   **E** - **Extensively drug-resistant tuberculosis** (used in the BPaL regimen for XDR-TB)
*   **T** - **[[Folate#Toxicity|Toxicity]]** (watch out for Hepatotoxicity & Testicular/fertility issues)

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
