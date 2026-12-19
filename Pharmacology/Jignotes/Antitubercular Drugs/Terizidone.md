---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1030
---

# Terizidone

Terizidone is an oral second-line antitubercular drug utilized primarily in the management of multidrug-resistant tuberculosis (MDR-TB). It is a structural analogue of [[cycloserine]], and in clinical practice, the two drugs are used interchangeably. 

#### Mechanism of Action
Terizidone acts as a structural analogue of D-alanine, disrupting the formation of the bacterial cell wall. 
*   It competitively inhibits the enzyme alanine racemase, which is responsible for converting L-alanine to D-alanine.
*   It also inhibits D-alanine-D-alanine ligase, the enzyme that joins two D-alanine molecules together.
*   By inhibiting these two critical steps, the drug halts the incorporation of D-alanine into bacterial cell wall synthesis, ultimately leading to cell death.

> [!warning] Diagram Alert
> Mechanism of action of Terizidone and Cycloserine on bacterial cell wall synthesis showing inhibition of alanine racemase and D-alanine-D-alanine ligase

#### Antimicrobial Spectrum
Terizidone functions as a broad-spectrum antibiotic.
*   **Primary target:** Inhibits *[[Mycobacterium tuberculosis]]* at concentrations of 5 to 20 mg/L.
*   **Other susceptible organisms:** Exhibits good activity against *Mycobacterium avium complex* (MAC), *Enterococcus*, *[[Escherichia coli]]*, *[[Staphylococcus aureus]]*, *[[Nocardia]]* species, and *[[Chlamydia Trachomatis|Chlamydia]]*.

#### Mechanism of Resistance
Resistance in clinical isolates of *Mycobacterium tuberculosis* primarily arises from genetic mutations.
*   Mutations typically occur in the **alr gene** (which encodes alanine racemase) or within the **alr promoter** region.

#### Pharmacokinetics (ADME)
As an analogue used interchangeably with cycloserine, it follows a similar pharmacokinetic profile:
*   **Absorption:** Almost completely absorbed following oral administration. Peak plasma concentrations (Cmax) are reached in about 45 minutes in fasting states, but can be delayed up to 3.5 hours if taken with a high-fat meal.
*   **Distribution:** Widely distributed throughout body compartments. It easily crosses the Blood-Brain Barrier to achieve high concentrations in the [[cerebrospinal fluid]] and brain.
*   **Metabolism & Elimination:** The plasma half-life is approximately 9 hours. The drug is heavily excreted unchanged in the urine (about 50% in the first 12 hours, and up to 70% recoverable in active form over 24 hours).
*   **Special Populations:** The drug can accumulate to toxic levels in patients with [[Acute renal failure|renal failure]]. It is significantly cleared (~60%) by hemodialysis, requiring re-administration after dialysis sessions.

#### Clinical Uses and Dosing
*   **Indication:** Group B drug for the treatment of multidrug-resistant tuberculosis (MDR-TB). 
*   **Standard Dosage:** Administered orally. The usual adult dose is 250 to 500 mg twice daily.

#### Adverse Effects
The clinical utility of terizidone is largely limited by its severe central nervous system toxicities, which occur in approximately 50% of patients taking 1 g/day. It shares the notorious nickname "psycho-serine" with its analogue.
*   **Neurological:** Headache, somnolence, dizziness, and tremors.
*   **Psychiatric:** Severe psychosis, suicidal ideations, depression, and restlessness.
*   **Severe CNS effects:** Can trigger overt [[seizures]]. 

#### Contraindications and Precautions
| Condition / Interaction | Rationale / Recommendation |
| :--- | :--- |
| **[[Epilepsy]]** | Absolute contraindication due to high risk of triggering seizures. |
| **Depression or Psychiatric Illness** | Use with extreme caution as the drug can exacerbate severe psychosis and suicidal ideations. |
| **Alcohol Consumption** | Concomitant ingestion of alcohol heavily increases the risk of seizures. |
| **Renal Failure** | Drug accumulates to toxic levels; strict dosage adjustment and monitoring are required. |

> **Mnemonic for Terizidone / Cycloserine Toxicity:**
> Remember the nickname **"PSYCHO"**:
> **P** - **P**sychosis / **P**sychiatric symptoms
> **S** - **S**eizures and **S**uicidal ideations
> **Y** - **Y**ikes! Severe **H**eadaches
> **C** - **C**ontraindicated in Epilepsy
> **H** - **H**emodialysis removes it (needs re-dosing)
> **O** - **O**ver-drinking (alcohol) worsens seizure risk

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
