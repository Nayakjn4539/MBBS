---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1132
---
# Efavirenz

### Efavirenz (EFV)

**Efavirenz** is a potent, first-generation Non-Nucleoside Reverse Transcriptase Inhibitor (NNRTI) primarily used in the management of HIV-1 infection. It is widely prescribed due to its convenience, long-term tolerability, and effectiveness when used as part of combination Antiretroviral Therapy (ART).

#### Mechanism of Action
As an NNRTI, Efavirenz binds directly and allosterically to a non-essential site distant from the catalytic site of the HIV-1 reverse transcriptase enzyme. This binding induces a conformational change that inactivates the enzyme, preventing the conversion of viral RNA into proviral DNA. Unlike nucleoside analogues, it does not require intracellular activation (phosphorylation) by cellular enzymes. Note that Efavirenz is exclusively active against HIV-1 and has no activity against HIV-2.

#### Pharmacokinetics (ADME)
The pharmacokinetic profile of Efavirenz is distinct and highly influences its clinical administration guidelines.

| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Well absorbed from the gastrointestinal tract (oral bioavailability ~50%). Absorption is significantly influenced by food; a high-fat meal increases the Area Under the Curve (AUC) by 17% to 28%, which can lead to increased toxicity. |
| **Distribution** | Highly bound to [[plasma proteins]] (>99%). Penetration into the [[cerebrospinal fluid]] (CSF) is relatively low, with a CSF-to-plasma ratio of approximately 0.01. |
| **Metabolism** | Extensively metabolized in the liver, primarily by CYP2B6 and to a lesser extent by CYP3A4. It is a moderate inducer of hepatic enzymes (autoinduction) and an inhibitor of CYP3A4. |
| **Excretion** | Excreted mostly as metabolites; less than 3% of the parent drug is excreted unchanged in the urine. |
| **Half-life ($t_{1/2}$)** | Extremely long plasma elimination half-life of 40 to 55 hours, which permits once-daily dosing. |

#### Clinical and Therapeutic Uses
*   **Initial Antiretroviral Regimens**: Efavirenz is widely utilized in combination therapy, often available as a highly convenient once-daily, single-pill coformulation containing Efavirenz, Tenofovir disoproxil fumarate (TDF), and [[Emtricitabine]] or [[Lamivudine]].
*   **Tuberculosis Co-infection**: It is the preferred NNRTI for patients co-infected with [[Tuberculosis]] (TB). Efavirenz can be safely combined with [[Rifampin]] because of its lower potential for severe drug interactions compared to other NNRTIs.
*   **Post-Exposure Prophylaxis (PEP)**: It can be used as part of an alternative PEP regimen in combination with [[Tenofovir]] and Lamivudine.

#### Dosage and Administration
*   **Standard Dosing**: The standard adult dose is 600 mg taken once daily. Clinical studies suggest a 400 mg daily dose may be equally efficacious and better tolerated, reducing adverse effects.
*   **Administration Rules**: It should be administered strictly on an **empty stomach** and typically at **bedtime**. Taking the drug with food (especially high-fat meals) increases absorption and the risk of adverse effects, while bedtime administration helps the patient sleep through the peak [[central nervous system]] (CNS) toxicities.

#### Adverse Effects
Efavirenz is associated with a specific and notable side effect profile, primarily affecting the brain and the skin.

*   **Central Nervous System (CNS) Toxicity**: Occurs in up to 53% of patients. Symptoms include dizziness, impaired concentration, confusion, agitation, dysphoria, insomnia, and characteristic vivid or disturbing dreams. Hallucinations and personality changes can also occur. These effects generally peak early in therapy and tend to resolve or become tolerable within the first 4 weeks of treatment. Fewer than 5% of patients discontinue the drug due to CNS effects.
*   **Dermatological Effects**: A maculopapular rash is common, occurring in about 27% of patients. This usually appears within the first few weeks of therapy and often resolves spontaneously without requiring drug discontinuation. 
*   **Hepatotoxicity**: Can cause hepatitis and elevated transaminases, though severe hepatic toxicity is less common with Efavirenz than with [[HIV  AIDS\|Nevirapine]]. 
*   **Other**: Though safe for most patients, those with underlying psychiatric conditions should be monitored closely due to the potential exacerbation of CNS symptoms. 

> [!warning] Diagram Alert
> Flowchart illustrating the allosteric binding of Efavirenz to the HIV-1 reverse transcriptase enzyme, showing the resulting conformational change and blockade of viral RNA to DNA transcription

#### Drug Interactions
*   **[[Cytochrome P450]] System**: Due to its induction of CYP3A4 and CYP2B6, Efavirenz can lower the plasma concentrations of co-administered drugs metabolized by these pathways. 
*   **Rifampin**: Unlike other NNRTIs, Efavirenz maintains therapeutic efficacy when co-administered with Rifampin, making it an anchor drug in TB/HIV co-infection.

#### Helpful Mnemonic for Efavirenz
**EFAVIRENZ**
*   **E**mpty stomach administration
*   **F**reaky dreams (vivid dreams/nightmares)
*   **A**llergic rash (maculopapular)
*   **V**iral target: HIV-1 specific
*   **I**nducer of CYP450
*   **R**ifampin safe (TB co-infection)
*   **E**vening/bedtime dosing
*   **N**NRTI class
*   **Z**zz (CNS sleep disturbances/insomnia)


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
