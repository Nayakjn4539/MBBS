---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1135
---

# Rilpivirine

**Overview**
Rilpivirine is a diarylpyrimidine-class Non-nucleoside reverse transcriptase inhibitor (NNRTI) with potent activity against human immunodeficiency virus 1 (HIV-1). It is primarily utilized in antiretroviral therapy (Antiretroviral Drugs) regimens due to its favorable side effect profile and small tablet size, making it highly advantageous for patients who experience difficulty swallowing. 

#### Mechanism of Action
*   **Enzyme Inhibition:** Rilpivirine binds directly and non-competitively to a distant, nonessential site on the HIV-1 reverse transcriptase enzyme.
*   **Conformational Change:** This binding induces a conformational change in the enzyme, effectively blocking its ability to synthesize proviral DNA from viral RNA.
*   **Activation:** Unlike [[nucleoside reverse transcriptase inhibitors]] (NRTIs), it does not require prior intracellular activation (phosphorylation) by host cellular enzymes.

#### Clinical Indications and Usage
*   **Therapeutic Role:** Approved for use in adult and pediatric patients (≥ 12 years of age and weighing ≥ 35 kg) as part of a combination antiretroviral regimen. It is **never** used as a monotherapy or added as a single new agent to a failing regimen.
*   **Efficacy Limitations:** Rilpivirine is less effective than other NNRTIs (like [[Efavirenz]]) in patients presenting with a baseline viral load > 100,000 copies/mL or a Antiretroviral Drugs < 200 cells/mm³. 
*   **Resistance:** It retains efficacy against many HIV-1 strains that are resistant to older, first-generation NNRTIs. However, virologic failure on a Rilpivirine-containing regimen generally induces broad resistance that precludes the future use of other NNRTIs.
*   **Formulations:** 
    *   Available as a standalone oral tablet.
    *   Included in once-daily, single-tablet coformulations with Tenofovir disoproxil fumarate + [[Emtricitabine]], Tenofovir alafenamide + Emtricitabine, or [[Dolutegravir]].
    *   A nanocrystalline long-acting injectable formulation was FDA-approved in early 2021.

#### Pharmacokinetics (ADME)
The absorption of Rilpivirine is highly dependent on the gastric environment, which dictates strict administration rules.

| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Highly food-dependent and pH-dependent. Must be taken with a standard meal. Fasting decreases bioavailability (AUC) by 40%; a high-protein, low-fat meal decreases AUC by 50%. |
| **Protein Binding** | Highly bound to [[plasma proteins]] (99.7%). |
| **Metabolism** | Hepatic metabolism, primarily mediated via the cytochrome P450 3A4 (CYP3A4) and CYP3A5 isoenzymes. |
| **Half-life (t1/2)** | Long elimination half-life of approximately 50 hours, allowing for once-daily dosing. |
| **Excretion** | Minor renal excretion of the parent drug (approx. 6%). |

> [!warning] Diagram Alert
> Flowchart illustrating the absorption requirements for Rilpivirine, specifically highlighting the "DOs" (administer with a standard calorie meal) and "DON'Ts" (fasting, high-protein/low-fat supplements, co-administration with PPIs)

#### Drug Interactions
Because of its strict pH-dependent absorption and hepatic metabolism, Rilpivirine exhibits significant drug-drug interactions:
*   **Gastric Acid Suppressants:** 
    *   **[[Proton pump inhibitors]] (PPIs):** Strictly **contraindicated** as they drastically reduce gastric acidity, leading to subtherapeutic rilpivirine levels.
    *   **[[H2 receptor antagonists]]:** Must be staggered. Administer 12 hours before or 4 hours after taking Rilpivirine.
    *   **Antacids:** Must be separated by several hours.
*   **Enzyme Inducers/Inhibitors:** Due to its reliance on CYP3A4 for metabolism, strong CYP inducers (e.g., [[Rifampin]], [[Phenytoin]]) will decrease its levels, whereas CYP inhibitors will increase its plasma concentration.

#### Adverse Effects
Rilpivirine boasts one of the best safety profiles among NNRTIs, with notably fewer [[central nervous system]] adverse effects compared to Efavirenz.
*   **Cardiac:** Higher plasma concentrations are associated with a dose-dependent prolongation of the QTc interval. Caution is advised if the patient has other risk factors for Torsades de pointes.
*   **Psychiatric:** Though less common than with older agents, depressive symptoms can occur, notably in pediatric and adolescent populations.
*   **Hepatic:** Elevations in hepatic transaminases can manifest, particularly in patients co-infected with hepatitis B virus ([[Hepatitis B|HBV]]) or [[Hepatitis C|hepatitis C virus]] (HCV).
*   **Dermatologic:** Skin rash is possible but occurs in <5% of patients (less frequent than other NNRTIs).
*   **Pregnancy:** Generally considered safe for use during pregnancy (formerly categorized as FDA Category B).

#### Mnemonic for Rilpivirine
**RILP**
*   **R** - **R**equires food and low pH (No PPIs!)
*   **I** - **I**neffective if viral load > 100k or CD4 count < 200
*   **L** - **L**ong half-life (50 hrs) / **L**ong-acting injectable available
*   **P** - **P**rolongs QTc interval / **P**sychiatric (depression) risks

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
