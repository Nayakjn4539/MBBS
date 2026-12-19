---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1138
---

# Atazanavir

### Atazanavir (ATV)

Atazanavir is a potent Antiretroviral drug belonging to the class of [[Protease inhibitors]] (PIs). It is extensively utilized in the management of [[Human Immunodeficiency Virus]] (HIV) infection, frequently combined with other antiretroviral agents to construct highly active Antiretroviral therapy (ART) regimens. 

#### Mechanism of Action
*   **Target:** Atazanavir specifically targets and binds to the active site of the HIV protease enzyme.
*   **Inhibition of Cleavage:** It interferes with the enzyme's cleaving function, thereby preventing the large viral polyprotein from being fractionated into essential functional viral proteins and enzymes (such as reverse transcriptase and integrase).
*   **Result:** By acting at this late step of the viral life cycle (maturation), it causes the infected cells to produce immature, noninfectious viral progeny, effectively halting further rounds of infection.
*   **Activation:** Unlike nucleoside reverse transcriptase inhibitors, Atazanavir does not require intracellular activation via phosphorylation.

> [!warning] Diagram Alert
> Flowchart showing the HIV life cycle and pinpointing the exact step where Atazanavir blocks the HIV protease enzyme during viral maturation and assembly

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of Atazanavir is unique, particularly regarding its absorption and metabolism dependencies. 

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Oral bioavailability is improved when administered with a light meal. Conversely, Acid suppressant drugs (like PPIs or H2 blockers) significantly decrease its absorption. |
| **Metabolism** | It is primarily metabolized in the liver by the CYP3A4 isoenzyme. |
| **Half-life** | The plasma half-life ($t_{1/2}$) is approximately 6 to 8 hours. |
| **Pharmacokinetic Boosting** | Bioavailability and efficacy are markedly improved when combined with a subtherapeutic dose of [[Ritonavir]] (100 mg), which acts as a pharmacokinetic enhancer by inhibiting its metabolism. |

#### Clinical Uses and Dosing
*   **HIV Treatment:** Atazanavir is used as part of a comprehensive combination ART regimen, typically alongside a Nucleoside Reverse Transcriptase Inhibitor (NRTI) backbone (e.g., [[Zidovudine]] + [[Lamivudine]] + Atazanavir/r or [[Tenofovir]] + Lamivudine + Atazanavir/r). 
*   **Treatment Lines:** While generally avoided in first-line therapy to preserve future options, it is a key component in second-line regimens for patients experiencing virologic failure on initial treatment. 
*   **Post-Exposure Prophylaxis (PEP):** It serves as an alternative third drug in 4-week PEP regimens following occupational or non-occupational HIV exposure.
*   **Dosage:** The standard adult dose is 300 mg once daily (OD), strictly taken with Ritonavir 100 mg at mealtime. 

#### Adverse Effects
Atazanavir has a distinct adverse effect profile compared to other drugs in the Protease inhibitors class, most notably sparing patients from severe lipid abnormalities.

*   **Hepatic & Biliary:** It can cause [[jaundice]] or unconjugated hyperbilirubinemia in some patients. This occurs without actual liver damage and is due to the drug's direct inhibition of hepatic glucuronyl transferase.
*   **Metabolic:** Remarkably, dyslipidaemia and other metabolic complications (like insulin resistance and lipodystrophy) are minimal with Atazanavir compared to other PIs.
*   **Gastrointestinal:** Common GI side effects include loose motions, nausea, and abdominal pain.

#### Drug Interactions
*   **Enzyme Inhibition:** Atazanavir is a moderate inhibitor of CYP3A4, which can increase the plasma concentration of co-administered drugs metabolized by this pathway.
*   **Enzyme Induction Vulnerability:** Co-administration with strong CYP inducers, such as [[Rifampin]], markedly induces the metabolism of Atazanavir, rendering it therapeutically ineffective.
*   **Gastric pH:** Drugs that raise gastric pH (e.g., antacids) reduce Atazanavir absorption, risking subtherapeutic levels.

#### Mnemonic for Atazanavir
To remember the key unique features of Atazanavir, remember the word **ATV** (its common abbreviation) plus **LIPIDS**:

*   **A**cid suppressants lower its absorption (needs acidic environment/food).
*   **T**hree hundred milligrams (300 mg) is the standard daily dose.
*   **V**irions remain immature (Protease Inhibitor mechanism).
*   **L**ow risk of metabolic syndrome.
*   **I**cterus/Jaundice occurs (due to glucuronyl transferase inhibition, not liver failure).
*   **P**harmacokinetically boosted by Ritonavir.
*   **I**nhibitor of CYP3A4 (moderate).
*   **D**iet-dependent (must take with a light meal).
*   **S**afe for lipids (minimal dyslipidaemia).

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
