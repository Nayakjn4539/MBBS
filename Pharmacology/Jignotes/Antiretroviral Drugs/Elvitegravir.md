---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1152
---
# Elvitegravir

### Drug Class and Overview
Elvitegravir is an antiretroviral drug belonging to the class of [[integrase inhibitors]] (specifically, integrase strand transfer inhibitors) used in the management of [[HIV  AIDS|HIV infection]]. In clinical practice, it is utilized as part of a multidrug antiretroviral therapy (ART) regimen to durably suppress HIV RNA replication and restore immunologic function by preserving CD4 cells.

### Mechanism of Action
*   Elvitegravir targets a crucial step in the HIV viral life cycle.
*   It works by blocking the catalytic activity of the HIV-encoded integrase enzyme.
*   By inhibiting this enzyme, it prevents the integration of newly synthesized, unintegrated proviral DNA into the host chromosome, effectively halting viral replication.

> [!warning] Diagram Alert
> Diagram of the HIV life cycle highlighting the entry, reverse transcription, integration (with a block symbol at Elvitegravir's site of action), and protease cleavage stages

### Pharmacokinetics and Boosting
A unique pharmacological feature of elvitegravir is its requirement for co-administration with a pharmacokinetic enhancer to maintain therapeutic efficacy.
*   **The Booster:** Elvitegravir is exclusively co-formulated with the booster cobicistat. 
*   **Mechanism of Boosting:** Cobicistat itself lacks direct anti-HIV activity. Instead, it acts by inhibiting hepatic metabolic enzymes (cytochrome P450 system), thereby increasing the systemic drug levels of concomitantly administered elvitegravir.
*   **Clinical Benefit:** This boosting mechanism prevents wide variations in drug levels and allows for a highly convenient, less-frequent (once-daily) dosing schedule. 

### Standard Coformulations (Fixed-Dose Combinations)
To improve patient adherence and prevent the emergence of viral resistance, elvitegravir is supplied in fixed-dose combination (FDC) single-tablet regimens.

| Regimen Components | Pharmacological Roles | Clinical Notes |
| :--- | :--- | :--- |
| **Elvitegravir** + **Cobicistat** + **[[Emtricitabine]]** + **Tenofovir disoproxil fumarate (TDF)** | Integrase Inhibitor + PK Booster + NRTI + NtRTI | An older standard ART regimen that achieves a sustained, undetectable level of HIV RNA. |
| **Elvitegravir** + **Cobicistat** + **Emtricitabine** + **Tenofovir alafenamide (TAF)** | Integrase Inhibitor + PK Booster + NRTI + NtRTI | A highly preferred modern formulation. Switching from the TDF-based formulation to this TAF-based formulation offers a distinct advantage: TAF is associated with significantly less long-term renal toxicity and bone toxicity. |

> **Mnemonic to remember the components of Elvitegravir FDC regimens:**
> ***E*very *C*at *E*ats *T*una**
> **E** = Elvitegravir (Integrase Inhibitor)
> **C** = Cobicistat (PK Booster)
> **E** = Emtricitabine (NRTI)
> **T** = [[Tenofovir]] (TDF or TAF - NtRTI)

### Therapeutic Goals
The primary goals of employing an elvitegravir-containing regimen are to:
1. Maximally and durably suppress HIV RNA replication to undetectable levels.
2. Restore and preserve immunologic function.
3. Reduce HIV-related morbidity and mortality, thereby improving overall quality of life.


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
