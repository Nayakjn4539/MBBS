---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1112
---

# Simeprevir

Simeprevir is a direct-acting antiviral drug primarily classified as an NS3/4A protease inhibitor. It is a critical component in the modern management of chronic [[Hepatitis C|hepatitis C virus]] (HCV) infections. 

#### Mechanism of Action
*   Simeprevir targets and directly binds to the HCV NS3 protease.
*   By doing so, it competitively blocks the cleavage of the HCV polyprotein complex.
*   The inability to cleave this large polyprotein ensures that functional viral RNA cannot be formed, thereby bringing viral replication to a complete halt.

> [!warning] Diagram Alert
> flow chart showing HCV polyprotein translation and subsequent blockade of cleavage by simeprevir at the NS3/4A junction

#### Spectrum and Clinical Indications
*   **Target Genotypes:** Highly active specifically against HCV genotype 1 and HCV genotype 4.
*   **Combination Therapy:** It is never used as a monotherapy. It is highly recommended to be used in combination with [[sofosbuvir]], or a combination regimen of [[ribavirin]] plus pegylated interferon alfa (PegINF-a).
*   **Clinical Efficacy:** When combined with sofosbuvir, simeprevir achieves a sustained virologic response (SVR) in 83–97% of noncirrhotic patients following a 12-week therapy protocol. For cirrhotic patients, the therapy duration is extended to 24 weeks to achieve similar efficacy.

#### Pharmacokinetics (ADME)
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Orally active; must be taken with food to significantly increase its gastrointestinal absorption. |
| **Metabolism** | Extensively metabolized in the liver primarily by the cytochrome P450 3A4 (CYP3A4) isoenzyme. |
| **Half-life (t½)** | Displays a terminal half-life of roughly 13 hours in normal, healthy subjects, which becomes significantly prolonged (up to 41 hours) in HCV-infected patients. |
| **Transporter Activity** | Acts as both a substrate and an inhibitor of the P-glycoprotein (P-gp) efflux transporter. |

#### Drug Interactions
Due to its dual role as a CYP3A4 substrate and a P-gp inhibitor, simeprevir has a high propensity for clinically significant drug-drug interactions. Co-administration with the following drugs is an important clinical limitation and must be carefully monitored:
*   [[Rifampin]] (a strong hepatic enzyme inducer).
*   [[HMG-CoA Reductase Inhibitors|Statins]] (interactions can increase systemic levels of statins).
*   [[Non-nucleoside reverse transcriptase inhibitors]] (NNRTIs).
*   Protease inhibitor antiretroviral drugs used for HIV treatment.

#### Adverse Effects
The adverse effect profile of simeprevir is generally tolerable but distinctive. Key side effects include:
*   *Photosensitivity* reactions (sun protection is strongly advised)
*   *Rashes*
*   *Headache*
*   *Fatigue*
*   *Nausea*
*   *Dyspnoea*

> **Mnemonic for Simeprevir Adverse Effects:** **PHREND**
> *   **P** - Photosensitivity
> *   **H** - Headache
> *   **R** - Rashes
> *   **E** - Exhaustion (Fatigue)
> *   **N** - Nausea
> *   **D** - Dyspnoea

#### Dosage and Formulations
*   **Standard Dose:** 150 mg/day administered orally.
*   **Brand Names:** Available commercially under the trade names OLYSIO and GALEXOS as 150 mg capsules.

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
