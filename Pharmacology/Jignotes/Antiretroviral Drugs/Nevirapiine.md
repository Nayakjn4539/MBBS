---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1131
---

# Nevirapiine

# Nevirapine

### Overview & Drug Class
[[HIV  AIDS\|Nevirapine]] is a potent, first-generation non-nucleoside reverse transcriptase inhibitor (NNRTI) belonging to the dipyridodiazepinone chemical class. It is a highly lipophilic antiretroviral agent exclusively active against HIV-1 and has virtually no activity against HIV-2. 

### Mechanism of Action
*   **Direct Allosteric Inhibition:** Unlike NRTIs, Nevirapine does *not* require intracellular phosphorylation to become active. 
*   It binds directly and non-competitively to a hydrophobic pocket (an allosteric site) adjacent to the active catalytic site of the HIV-1 reverse transcriptase enzyme.
*   This binding induces a conformational change that locks the [[reverse transcriptase]] enzyme in an inactive state, terminating the elongation of the proviral [[DNA]] chain and halting viral replication.

> [!warning] Diagram Alert
> Mechanism of action showing Nevirapine binding to the allosteric hydrophobic pocket of the HIV-1 reverse transcriptase enzyme, altering its 3D conformation

### Pharmacokinetics (ADME)
The pharmacokinetic profile of Nevirapine is heavily defined by its high lipophilicity and its strong auto-inductive properties on hepatic enzymes.

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Highly bioavailable (>90%) via oral administration. Absorption is **not** affected by food. |
| **Distribution** | Widely distributed across tissues. Penetrates well into the [[cerebrospinal fluid]] (CSF). Readily crosses the placental barrier and is secreted in breast milk. |
| **Metabolism** | Extensively metabolized in the liver primarily by CYP3A4 and CYP2B6 into hydroxylated metabolites, which undergo glucuronidation. <br><br>**Autoinduction:** Nevirapine induces its own metabolism. Its initial elimination half-life is ~45 hours, but after 2 to 4 weeks of therapy, autoinduction accelerates its clearance, dropping the half-life to 25-30 hours. |
| **Excretion** | Metabolites are primarily excreted in the urine (<3% excreted as unchanged parent drug). |

### Clinical Uses & Dosing
1.  **Treatment of HIV-1 Infection:** Used in combination with at least two other antiretroviral drugs (typically NRTIs) in adults and children (â‰¥ 15 days old).
2.  **Prevention of Mother-to-Child Transmission (PMTCT):** Used to prevent perinatal transmission of HIV-1. A single dose was historically given to the mother at the onset of labor, followed by a single dose of Nevirapine syrup given to the neonate. While continuous maternal multidrug antiretroviral therapy (ART) is now preferred, a 6-week prophylactic course of Nevirapine syrup is still often administered to exposed neonates.
3.  **Dosing Strategy:** Because of autoinduction and to reduce the risk of severe dermatological reactions, Nevirapine is given with a **14-day lead-in dose**: 
    *   200 mg *once daily* for the first 14 days.
    *   If no rash develops, the dose is escalated to the standard maintenance dose of 200 mg *twice daily*.

### Adverse Effects & Toxicities
The clinical utility of Nevirapine is largely limited by its propensity to cause severe, potentially life-threatening hypersensitivity and hepatotoxic reactions. 

*   **Hepatotoxicity:** 
    *   Can range from asymptomatic elevations in liver transaminases to fulminant, life-threatening clinical hepatitis and hepatic necrosis.
    *   Usually occurs within the first 12 weeks of therapy.
    *   *High-Risk Populations:* Women with a Antiretroviral Drugs > 250 cells/mmÂ³ and men with a CD4 count > 400 cells/mmÂ³ are at the highest risk for severe hepatotoxicity.
*   **Dermatological Reactions (Rash):**
    *   A maculopapular rash is very common, typically presenting within the first 6 weeks of treatment.
    *   Can progress to severe, life-threatening conditions such as [[Stevens-Johnson syndrome]] (SJS) and [[toxic epidermal necrolysis]] (TEN).
    *   *Rule of thumb:* If a patient develops a severe rash or clinical hepatitis, Nevirapine must be permanently discontinued and **never rechallenged**.

### Drug Interactions
Nevirapine is a potent inducer of the cytochrome P450 system, specifically CYP3A4. This leads to enhanced clearance and reduced plasma concentrations of co-administered drugs that are substrates of this enzyme.

*   **[[Methadone]]:** Nevirapine enhances the clearance of methadone, which can precipitate acute methadone withdrawal in patients undergoing maintenance therapy for opioid use disorder.
*   **[[Oral Contraceptives]]:** Plasma levels of ethinyl estradiol and norethindrone decrease by ~20%, increasing the risk of contraceptive failure. Alternative or backup barrier methods are mandated.
*   **[[Protease Inhibitors]]:** Induces metabolism of most PIs, requiring dose adjustments or careful therapeutic monitoring.
*   **[[Rifampin]]:** Since rifampin is also a potent enzyme inducer, co-administration severely lowers Nevirapine levels, risking virologic failure. This combination is generally avoided.

### Mnemonics for Nevirapine
To remember the high-yield features of Nevirapine, use the mnemonic **"NEVIR"**:

*   **N** - **N**NRTI (Non-nucleoside reverse transcriptase inhibitor)
*   **E** - **E**nzyme inducer (Potent inducer of CYP3A4)
*   **V** - **V**iral target is strictly **HIV-1** (No activity against HIV-2)
*   **I** - **I**nduces its own metabolism (Autoinduction requires a 14-day step-up dosing)
*   **R** - **R**ash (including Stevens-Johnson syndrome) & **R**uinous to the liver (Hepatotoxicity)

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
