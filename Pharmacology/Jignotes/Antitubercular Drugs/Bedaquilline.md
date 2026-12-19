---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1033
---

# Bedaquilline

# Bedaquiline

### Overview and Classification
Bedaquiline is a relatively new, novel anti-tubercular drug belonging to the diarylquinoline class. It represents a significant advancement in the treatment of resistant forms of [[tuberculosis]] due to its unique mechanism of action and lack of cross-resistance with existing first-line and second-line anti-TB drugs. 

### Mechanism of Action
*   **Target:** Specifically inhibits the mycobacterial ATP synthase enzyme by targeting its subunit c.
*   **Effect:** Inhibition of the proton pump activity of [[ATP synthase]] severely limits energy (ATP) production within the mycobacterial cell, leading to cell death. 
*   **Selectivity:** The human ATP synthase enzyme is approximately 20,000-fold less sensitive to Bedaquiline than the mycobacterial enzyme, granting it high selective toxicity.
*   **Bactericidal Activity:** Exhibits strong bactericidal and sterilizing activity against [[Mycobacterium tuberculosis]], effectively killing both rapidly multiplying (replicating) and dormant (non-replicating/persister) bacilli.

> [!warning] Diagram Alert
> Mechanism of action of bedaquiline on mycobacterial ATP synthase and cellular energy depletion

### Antimicrobial Spectrum and Resistance
*   **Spectrum:** Highly active against Mycobacterium tuberculosis, including drug-sensitive, multidrug-resistant tuberculosis (MDR-TB), and extensively drug-resistant tuberculosis (XDR-TB) strains. Also effective against several nontuberculous mycobacteria (NTM) like Mycobacterium avium complex (MAC), [[Mycobacterium leprae]], and Mycobacterium abscessus.
*   **Mechanisms of Resistance:** 
    1.  **Target Mutation:** Mutations in the gene encoding the membrane-spanning domain of the ATP synthase c subunit (specifically D32V and A63P).
    2.  **Efflux Pumps:** Upregulation or mutations in the efflux pump system (mmpS5-mmpL5). This mechanism causes cross-resistance with [[Clofazimine]].
*   **Cross-Resistance:** There is no cross-resistance between Bedaquiline and standard first-line or second-line anti-TB drugs. 

### Pharmacokinetics (ADME)
| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Well absorbed orally but has a large lag time (Tmax ~ 5 hours). Administration with a fatty meal increases bioavailability approximately 2-fold. |
| **Distribution** | Highly bound to plasma proteins. Extremely large [[volume of distribution]] (>10,000 L) with significant intracellular accumulation and tissue penetration. |
| **Metabolism** | Extensively metabolized in the liver, primarily by the [[cytochrome P450]] enzyme CYP3A4. The major active metabolite is the N-monodesmethyl metabolite (M2), which retains ~20% of the parent drug's antimycobacterial activity. |
| **Excretion** | Predominantly eliminated in the feces. Exhibits a uniquely prolonged terminal half-life of approximately 5.5 months (~160 days), mainly driven by slow redistribution from peripheral tissues. |

### Clinical Uses
*   **MDR-TB and XDR-TB:** Approved for use as part of combination therapy for adults with pulmonary multidrug-resistant tuberculosis when an effective treatment regimen cannot otherwise be provided. 
*   **Regimen Example:** Highly effective in combination with [[Pretomanid]] and [[Linezolid]] (the BPaL regimen) for a 6-month treatment course for XDR-TB.
*   **Standard Administration:** Often initiated at 400 mg daily for the first 2 weeks, followed by 200 mg three times per week for the remainder of the 24-week therapy.

### Adverse Effects
*   **Cardiovascular:** QT interval prolongation on the electrocardiogram (ECG), which is primarily driven by the accumulation of its M2 metabolite. 
*   **Gastrointestinal:** Nausea (in ~26% of patients) and [[Epidemiology & control of acute diarrheal disease|diarrhea]] (in ~13% of patients), though these rarely require discontinuation of the drug.
*   **Hepatic:** Potential for [[Alcohol Toxicity|hepatotoxicity]]; requires regular monitoring of liver enzymes.

### Drug Interactions
*   **CYP3A4 Inducers:** Co-administration with strong CYP3A4 inducers (e.g., [[Rifampin]], [[Rifapentine]]) accelerates its metabolism, reducing systemic exposure and therapeutic efficacy. This combination should be avoided.
*   **CYP3A4 Inhibitors:** Concurrent use of strong CYP3A4 inhibitors (e.g., [[Ketoconazole]], [[Ritonavir]]) increases plasma concentrations, potentially worsening toxicities.
*   **QT-Prolonging Agents:** Extreme caution and serial ECG monitoring are required if combined with other drugs known to prolong the QT interval (e.g., [[Fluroquinolones|Fluoroquinolones]], Macrolides, Clofazimine).

### Mnemonic for Bedaquiline
To easily remember the high-yield features of Bedaquiline, use the mnemonic **"BED-Q-T"**:
*   **B** - **B**inds to subunit c of **ATP** synthase (putting the bacteria to **BED** by stopping energy).
*   **E** - **E**xtremely long half-life (~5.5 months).
*   **D** - **D**ining required (Take with a fatty meal to double absorption).
*   **Q** - **Q**T prolongation is a major side effect (requires ECG monitoring).
*   **T** - **T**reats MDR and XDR-**T**B (no cross-resistance with older drugs).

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
