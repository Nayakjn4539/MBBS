---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1150
---
# Dolutegravir

### Dolutegravir (DTG)

**Drug Class:** Integrase Strand Transfer Inhibitor (INSTI) 
**Antiviral Class:** Antiretroviral Drugs (ARVs)

Dolutegravir is a highly potent, second-generation integrase inhibitor widely used as a cornerstone in modern Antiretroviral Therapy (ART) regimens for the treatment of HIV-1 and HIV-2 infections.

#### Mechanism of Action
*   **Target Enzyme:** Binds to and blocks the catalytic activity of the HIV-encoded integrase enzyme.
*   **Action:** Prevents the integration (strand transfer) of the proviral DNA into the host cell chromosome, halting the viral replication cycle.
*   **Resistance Profile:** Exhibits no cross-resistance with other classes of ARV drugs and retains significant activity against some viral strains that have developed resistance to first-generation INSTIs like [[Raltegravir]] or [[Elvitegravir]].

> [!warning] Diagram Alert
> mechanism of action of integrase inhibitors blocking viral DNA integration into host genome

#### Pharmacokinetics (ADME)
*   **Absorption:** Absorbed slowly but adequately; peak plasma concentrations occur 3 to 4 hours after oral dosing. Can be taken with or without food.
*   **Distribution:** Highly bound to plasma proteins (approx. 99%).
*   **Metabolism:** Primarily metabolized in the liver via glucuronidation by the enzyme UGT1A1. 
*   **Excretion:** Elimination half-life is approximately 12 hours, allowing for convenient once-daily dosing. 

#### Clinical Indications & Dosing
According to both global standards and NACO Guidelines, Dolutegravir is the preferred first-line INSTI for treatment-naïve HIV patients.
*   **Standard Dose:** 50 mg once daily.
*   **High-Dose/Resistance:** Increased to 50 mg twice daily if the patient is taking strong enzyme inducers (e.g., [[Rifampin]], [[Efavirenz]]) or if integrase inhibitor resistance is suspected.
*   **Common Formulations:** Frequently administered as a highly effective fixed-dose combination (FDC) such as **TLD** ([[Tenofovir]] + [[Lamivudine]] + Dolutegravir).

#### Adverse Effects
Dolutegravir generally has an excellent tolerability profile.
*   **Central Nervous System (CNS):** Insomnia and sleep disturbances (requires management if it disrupts daily routine), headache.
*   **Gastrointestinal:** Nausea and mild diarrhea.
*   **Other/Rare:** Occasional [[Alcohol Toxicity|hepatotoxicity]], skin rashes, and hypersensitivity reactions.

#### Drug Interactions
Dolutegravir has specific interactions that require careful prescribing and patient counseling.

| Interacting Agent(s) | Mechanism / Consequence | Management / Recommendation |
| :--- | :--- | :--- |
| **Polyvalent Cations** (Ca2+, Mg2+, Fe2+ in antacids or supplements) | Binds to and chelates Dolutegravir, significantly decreasing its gastrointestinal absorption. | Stagger doses: Take Dolutegravir 2 hours before or 6 hours after cation-containing medications, unless taken together with food. |
| **[[Anti-Diabetic Drugs\|Metformin]]** | Dolutegravir inhibits the renal organic cation transporter OCT2, reducing the renal clearance of Metformin. | Leads to doubled plasma concentrations of Metformin; monitor blood glucose and adjust Metformin dosage accordingly. |
| **Enzyme Inducers** (Rifampin, Efavirenz, [[Ritonavir]]) | Induce UGT1A1 and CYP enzymes, accelerating the metabolism of Dolutegravir and lowering its plasma levels. | Increase Dolutegravir dose to 50 mg twice daily. |
| **[[HIV  AIDS\|Nevirapine]], [[Etravirine]], St. John's wort** | Induce metabolism, severely lowering Dolutegravir levels. | Co-administration should be avoided. |

#### Special Clinical Considerations
*   **[[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV) Co-infection:** If a patient taking a Dolutegravir-based combination regimen that includes Lamivudine or Tenofovir abruptly discontinues therapy, they are at high risk for a severe rebound of HBV replication and acute liver damage.
*   **Hypersensitivity Risk:** If prescribed in a co-formulation containing [[Abacavir]], patients must be screened for the **HLA-B5701 allele** prior to initiation to avoid fatal hypersensitivity reactions.

#### Mnemonic for Dolutegravir (DOLU)
*   **D** – **D**rug interactions (Chelates with cations; inhibits OCT2 raising Metformin levels)
*   **O** – **O**nce daily dosing (Half-life ~12 hrs)
*   **L** – **L**ow resistance barrier breached (Active against some raltegravir-resistant strains)
*   **U** – **U**GT1A1 is the primary metabolic pathway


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
