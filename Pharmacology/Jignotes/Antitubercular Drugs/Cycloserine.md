---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1029
---
# Cycloserine

**Cycloserine** (d-4-amino-3-isoxazolidone) is a broad-spectrum, tuberculostatic antibiotic derived from *Streptococcus orchidaceous*. It is primarily classified as a Group B second-line agent utilized in the management of multidrug-resistant tuberculosis (MDR-TB) and extensively drug-resistant tuberculosis (XDR-TB). 

#### Mechanism of Action
Cycloserine is a structural analogue of the amino acid **D-alanine**. It exerts its antibacterial effect by interfering with bacterial cell wall synthesis. 
*   It competitively inhibits two crucial enzymes:
    1.  **Alanine racemase**: The enzyme responsible for converting L-alanine to D-alanine.
    2.  **D-alanine-D-alanine ligase**: The enzyme that links two D-alanine residues together.
*   By inhibiting these enzymes, it halts the incorporation of D-alanine into the peptidoglycan precursor, severely disrupting the integrity of the mycobacterial cell wall.

> [!warning] Diagram Alert
> Flowchart detailing the mechanism of action of cycloserine competing with L-alanine, blocking alanine racemase and D-alanine-D-alanine ligase, and halting peptidoglycan synthesis.

#### Antimicrobial Spectrum
While mainly utilized as an antitubercular drug, it possesses a broad spectrum of activity. 
*   **Highly Susceptible:** *[[Mycobacterium tuberculosis]]* (inhibited at concentrations of 5 to 20 mg/L).
*   **Other Susceptible Organisms:** Mycobacterium avium complex (MAC), *[[Escherichia coli]]*, *[[Staphylococcus aureus]]*, Enterococci, *[[Nocardia]]* species, and *[[Chlamydia Trachomatis|Chlamydia]]*.

#### Pharmacokinetics (ADME)

| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Almost completely absorbed orally. Oral bioavailability is exceptionally high. Peak plasma concentration ($C_{max}$) is reached in 45 minutes when fasting, but delayed up to 3.5 hours with a high-fat meal. |
| **Distribution** | Widely distributed throughout the body. Easily crosses the [[Blood-Brain Barrier\|blood-brain barrier]] leading to [[cerebrospinal fluid]] (CSF) concentrations equal to those in plasma. |
| **Metabolism** | Approximately 30% of the drug is metabolized in the liver. |
| **Excretion** | About 50-70% is excreted unchanged in the urine within 24 hours. Plasma half-life ($t_{1/2}$) is roughly 9 hours. |
| **Special Populations** | Accumulates to toxic concentrations in patients with [[Acute renal failure\|renal failure]]. Highly dialyzable; 60% of the drug is removed by hemodialysis (necessitating re-administration post-dialysis). |

#### Mechanism of Resistance
Resistance to cycloserine develops slowly in clinical practice and primarily occurs via chromosomal mutations.
*   Mutations typically arise in the **alr gene** (which encodes alanine racemase) or its promoter.
*   There is no cross-resistance observed with other first-line or second-line antitubercular drugs.

#### Clinical Uses and Dosing
*   **Primary Indication:** Treatment of [[National Tuberculosis Elimination Program\|MDR-TB]] and [[National Tuberculosis Elimination Program|XDR-TB]] as part of a multidrug regimen.
*   **Adult Dosage:** Typically 250 mg to 500 mg taken orally twice daily. 

#### Adverse Effects
The clinical utility of cycloserine is heavily limited by its profound dose-dependent neurotoxicity. Due to its severe psychiatric side effects, it is colloquially referred to as **"Psycho-serine"**.

| System | Specific Adverse Effects |
| :--- | :--- |
| **Central Nervous System (CNS)** | Psychosis, aggressive behavior, suicidal ideation, severe depression, confusion, [[seizures]] (convulsions), tremors, slurring of speech, drowsiness, and headache. Symptoms occur in up to 50% of patients receiving 1g/day. |
| **Peripheral Nervous System** | Paresthesia, [[Inherited Peripheral Neuropathy\|peripheral neuropathy]]. |
| **Cardiovascular System** | Occasional fall in [[blood pressure]] (hypotension). |

**Mnemonic to remember Cycloserine Adverse Effects:**
Think of **"PSYCHO"**
*   **P**sychosis / Psychiatric symptoms (aggression)
*   **S**eizures / Suicidal ideation
*   **Y**awning (Drowsiness/somnolence)
*   **C**onfusion
*   **H**eadache
*   **O**rthostatic hypotension

#### Management of Toxicity & Precautions
*   **[[Vitamin B6|Pyridoxine]] (Vitamin B6) Supplementation:** Co-administration of pyridoxine at 100 mg/day significantly mitigates neurotoxicity and helps prevent seizures and neuropathies.
*   **Alcohol Avoidance:** Concomitant ingestion of alcohol drastically increases the risk of seizures. 
*   **Contraindications:** 
    *   Patients with a history of [[epilepsy]].
    *   Severe psychiatric illness or active depression.
    *   Severe renal impairment (due to toxic drug accumulation).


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
