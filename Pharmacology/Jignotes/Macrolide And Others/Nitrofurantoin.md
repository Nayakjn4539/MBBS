---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1006
---

# Nitrofurantoin

Nitrofurantoin is a synthetic antibacterial agent that functions primarily as a urinary antiseptic. It is highly effective for localized infections in the lower [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]] but achieves sub-therapeutic concentrations in systemic tissues and blood.

> [!warning] Diagram Alert
> mechanism of action of nitrofurantoin showing its reduction by bacterial flavoproteins into reactive intermediates that damage bacterial dna and ribosomal proteins

#### Mechanism of Action
*   Inside the bacterial cell, nitrofurantoin is reduced by bacterial flavoproteins to highly reactive metabolic intermediates.
*   These reactive intermediates bind to and induce severe damage to bacterial DNA, ribosomal proteins, and other essential macromolecules.
*   This widespread intracellular damage halts fundamental bacterial processes, conferring a primarily **bactericidal** effect. 

#### Antimicrobial Spectrum and Resistance
*   Active against a wide range of Gram-positive and Gram-negative bacteria that commonly cause [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   The development of acquired resistance in susceptible organisms is distinctly rare.
*   There is no cross-resistance between nitrofurantoin and other classes of antibiotics.

#### Pharmacokinetics
| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Administered orally; rapidly and completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. Absorption is enhanced when taken with food. |
| **Bioavailability** | High (approximately 87%). |
| **Protein Binding** | Approximately 62% bound in [[Blood\|blood plasma]]. |
| **Half-Life** | Very short, approximately 1.0 hour. |
| **Excretion** | Rapidly excreted by the [[kidney]], with about 47% eliminated unchanged in the urine. |
| **Tissue Distribution** | Concentrates heavily in the urine but does not reach effective systemic concentrations, confining its clinical utility strictly to the urinary tract. |

#### Clinical Uses
*   **Acute Uncomplicated [[Cystitis]]**: Highly effective as a first-line agent for acute, lower urinary tract infections. 
*   **Prophylaxis**: Used in low daily doses for the prevention of recurrent urinary tract infections. 

#### Adverse Effects
*   **Gastrointestinal disturbances**: Nausea, vomiting, and diarrhea are relatively common side effects. Macrocrystalline formulations are generally better tolerated.
*   **Pulmonary fibrosis**: Chronic use can lead to serious pulmonary complications, including pulmonary fibrosis. 
*   **Neurological Toxicity**: Peripheral neuropathy has been reported, particularly in patients with underlying renal impairment where systemic drug accumulation occurs.
*   **Hepatic Damage**: Severe [[Alcohol Toxicity|hepatotoxicity]] and hepatitis can occasionally occur.
*   **Hematological Toxicity**: Can cause hypersensitivity reactions involving the bone marrow, leading to [[leukopenia]]. It carries a significant risk of inducing haemolysis in patients with G-6-PD deficiency.
*   **Dermatological**: Hypersensitivity reactions involving the skin (e.g., rashes). 

#### Contraindications and Precautions
*   **Renal Impairment**: Contraindicated in patients with significant [[Acute renal failure|renal failure]] because impaired renal excretion prevents the drug from reaching therapeutic concentrations in the urine and increases the risk of systemic toxicity (e.g., peripheral neuropathy).
*   **G-6-PD Deficiency**: Contraindicated due to the high risk of triggering acute haemolysis.
*   **Pregnancy**: Animal studies suggest an increased risk to the fetus. It is specifically contraindicated at term (near delivery) due to the risk of inducing haemolysis in the neonate.

#### Mnemonic for Adverse Effects of Nitrofurantoin
Remember the word **NITRO**:
*   **N** - **N**europathy (Peripheral neuropathy)
*   **I** - **I**nterstitial lung disease (Pulmonary fibrosis)
*   **T** - **T**ummy upsets (Gastrointestinal disturbances)
*   **R** - **R**ed blood cell lysis (Haemolysis in G-6-PD deficiency)
*   **O** - **O**rgan damage (Hepatotoxicity and bone marrow suppression)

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
