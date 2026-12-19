---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1153
---

# First Line ART regimens for Adults

### First-Line ART Regimens for Adults

The cornerstone of [[Human Immunodeficiency Virus]] (HIV) management is **Antiretroviral Therapy (ART)**, which utilizes a combination of drugs to maximally and durably suppress HIV replication, reduce viral load to undetectable levels, and restore the host's immune system.

#### Principles of Initiation
*   **"Treat All" Policy**: Antiretroviral Drugs should be initiated in all [[HIV  AIDS\|PLHIV]] (People Living with HIV) regardless of their [[Antiretroviral Drugs\|CD4 count]] or WHO clinical stage.
*   **Preparation**: Patients must undergo counseling regarding treatment adherence, as strict compliance is necessary to prevent the emergence of [[drug resistance]].
*   **Regimen Composition**: The standard first-line regimen is a combination of three antiretroviral agents. It typically consists of a dual **Nucleoside Reverse Transcriptase Inhibitor (NRTI)** backbone paired with a third agent—most commonly an **Integrase Strand Transfer Inhibitor (INSTI)**, a **Non-Nucleoside Reverse Transcriptase Inhibitor (NNRTI)**, or a boosted **Protease Inhibitor (PI)**.

> [!warning] Diagram Alert
> Flowchart showing the components of a standard first-line ART regimen (2 NRTIs + 1 INSTI or NNRTI) mapping to their respective sites of action in the HIV viral replication cycle

#### Preferred First-Line Regimen
The universally preferred first-line regimen for treatment-naïve adults and adolescents is the **TLD Regimen**:
*   **Tenofovir Disoproxil Fumarate (TDF)** + **[[Lamivudine]] (3TC)** + **[[Dolutegravir]] (DTG)** 

**Advantages of the TLD Regimen**:
1.  **High Efficacy & Barrier to Resistance**: Dolutegravir (an INSTI) possesses rapid viral suppression capabilities and a very high genetic barrier to resistance.
2.  **Convenience**: Available as a once-daily Fixed-Dose Combination (FDC) pill, which heavily increases patient compliance.
3.  **Tolerability**: It has a highly favorable safety profile compared to older NNRTI-based regimens.

*Note*: The FDA has also approved a two-drug regimen (Dolutegravir + Lamivudine) as a complete first-line therapy for specific, carefully selected treatment-naïve patients.

#### Alternative First-Line Regimens
If a patient has contraindications or develops severe toxicities to the preferred TLD regimen, the following alternatives are utilized:

*   **If TDF is contraindicated** (e.g., pre-existing renal impairment or severe [[osteoporosis]]): 
    *   **[[Abacavir]] (ABC) + 3TC + DTG**
    *   *Caution*: Patients must be tested for the **HLA-B5701 allele** before initiating Abacavir. Presence of this allele puts the patient at high risk for a fatal hypersensitivity syndrome.
*   **If INSTIs (Dolutegravir) are contraindicated or unavailable**:
    *   **TDF + 3TC + [[Efavirenz]] (EFV)** 
    *   This was the historical first-line standard but has fallen out of favor due to the central nervous system (CNS) side effects of Efavirenz.

#### Management in Special Clinical Scenarios

**1. HIV with Tuberculosis (TB) Coinfection**
*   A DTG-based regimen remains the preferred choice for patients receiving first-line anti-tuberculosis treatment containing [[Rifampicin]].
*   **The Problem**: Rifampicin is a potent inducer of hepatic cytochrome P450 enzymes (CYP3A4) and UGT1A1, which significantly reduces the bioavailability and plasma concentration of Dolutegravir.
*   **The Solution**: The dose of Dolutegravir must be doubled. Patients are given an additional 50 mg tablet of DTG (spaced 12 hours apart from the primary TLD pill) resulting in a **50 mg twice daily** dosing. This adjusted dose is continued until 2 weeks after stopping the Rifampicin-containing regimen.

**2. HIV with Hepatitis B (HBV) Coinfection**
*   Patients coinfected with the Hepatitis B virus (HBV) should be placed on a regimen containing **[[Tenofovir]] (TDF)** and **Lamivudine (3TC)**. 
*   Both of these NRTIs have potent dual activity against HIV reverse transcriptase and HBV DNA polymerase. Abrupt discontinuation of these medications can lead to a severe rebound of hepatitis.

#### Major Toxicities of First-Line Antiretrovirals

Recognizing and managing drug toxicity is essential to avoid treatment failure and severe morbidity. 

| Drug Class | Specific ARV | Major Toxicities & Clinical Pearls |
| :--- | :--- | :--- |
| **NRTI** | **Tenofovir (TDF/TAF)** | Nephrotoxicity (acute renal failure), Fanconi syndrome, and decreased bone mineral density (osteopenia/osteoporosis). *Note*: TAF (Tenofovir alafenamide) has less bone/renal toxicity than TDF. |
| **NRTI** | **[[Zidovudine]] (AZT)** | Severe bone marrow suppression leading to macrocytic anemia and [[neutropenia]]; [[Muscular Dystrophy\|myopathy]] due to mitochondrial toxicity. |
| **NRTI** | **Abacavir (ABC)** | Severe, potentially fatal hypersensitivity reaction presenting as fever, rash, GI upset, and respiratory distress. Strongly linked to the HLA-B*5701 allele. |
| **NNRTI** | **Efavirenz (EFV)** | CNS toxicity (dizziness, impaired concentration, dysphoria, vivid/disturbing dreams, insomnia), rash. |
| **NNRTI** | **Nevirapine (NVP)** | Severe [[Alcohol Toxicity\|hepatotoxicity]], severe skin rashes including [[Stevens-Johnson syndrome]] and [[toxic epidermal necrolysis]]. |
| **INSTI** | **Dolutegravir (DTG)** | Generally very well tolerated. Can cause mild insomnia, nausea, diarrhea, rash, and has been associated with weight gain and rare hepatotoxicity. |

> **Mnemonic for NRTI Toxicities**: **"NRTIs cause FATAL Lactic Acidosis"**
> **F**atty liver (Hepatic steatosis)
> **A**nemia (Zidovudine)
> **T**enofovir toxicity (Nephrotoxicity / Bone loss)
> **A**bacavir hypersensitivity (HLA-B*5701)
> **L**actic acidosis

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
