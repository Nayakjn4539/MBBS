---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1027
---

# Ethionamide

Ethionamide is a second-line antitubercular drug and a structural analog of [[isoniazid]] that contains a sulfur atom in its chemical structure. It is widely used in the management of multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]) as a Group C drug, typically deployed when primary regimens are ineffective or cannot be properly constructed.

#### Mechanism of Action
> [!warning] Diagram Alert
> Flowchart illustrating the prodrug activation of ethionamide by the mycobacterial EthA enzyme, leading to the competitive inhibition of the InhA enzyme and resulting in the arrest of mycolic acid biosynthesis

*   **Prodrug Activation:** Ethionamide is a prodrug that relies on activation by EthA, an NADPH-specific, FAD-containing monooxygenase enzyme found within mycobacteria. 
*   **Active Metabolite Formation:** Once inside the bacterial cell, the drug is converted into a sulfoxide intermediate and subsequently into the highly active compound, 2-ethyl-4-aminopyridine.
*   **Target Inhibition:** The active metabolite competitively targets and inhibits the *inhA* gene product, enoyl-ACP reductase. This enzyme is a critical component of fatty acid synthase II.
*   **Bacteriostatic/Bactericidal Effect:** By inhibiting this enzyme, ethionamide severely blocks mycolic acid biosynthesis. This action impairs cell wall synthesis, effectively suppressing the multiplication of both extra- and intracellular bacilli.

#### Antimicrobial Spectrum and Resistance
*   **Spectrum:** It suppresses the multiplication of *[[Mycobacterium tuberculosis]]* and is active against certain atypical mycobacteria, including the Mycobacterium avium complex (MAC).
*   **Resistance:** Resistance can emerge rapidly through several genetic pathways:
    *   **Activation Defects:** Mutations in the *ethA* gene (which encodes the activating enzyme) or *etaR* (a transcriptional repressor gene controlling *ethA* expression) prevent the prodrug from converting into its active form.
    *   **Target Site Mutations:** Mutations in the *inhA* gene or its promoter region lead to overlapping cross-resistance between ethionamide and isoniazid.

#### Pharmacokinetics (ADME)

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Exhibits near 100% oral bioavailability. The peak plasma concentration (Cmax) is generally reached within 2 hours of administration. |
| **Distribution** | It is widely distributed throughout all body tissues and fluids, with excellent penetration into the [[cerebrospinal fluid]] ([[Organization Of Nervous System\|CSF]]) and the brain. |
| **Metabolism** | Undergoes extensive metabolism in the liver to form both active and inactive metabolites. |
| **Excretion** | Metabolites are primarily eliminated in the urine, with less than 1% of the drug excreted in its active, unchanged form. It has a short elimination half-life of roughly 2 to 3 hours. |

#### Clinical Uses and Dosing
*   **Primary Indication:** Primarily used for the treatment of multidrug-resistant tuberculosis (MDR-TB). It is also included as a core component in the standardized 9- to 12-month shorter MDR-TB regimen.
*   **Adult Dosing:** Administered orally, starting with 250 mg twice daily. The dose is gradually increased by 125 mg/day every 5 days to reach an optimal target of 15 to 20 mg/kg/day, up to a maximum dose of 1 g/day.
*   **Pediatric Dosing:** Children are typically given 10 to 20 mg/kg/day in two divided doses, not exceeding 1 g/day.
*   **Administration Pearls:** To minimize severe gastric irritation, the drug should be taken with meals in divided doses. Concomitant administration of [[Vitamin B6|pyridoxine]] (vitamin B6) is strongly recommended to prevent treatment-limiting neurological symptoms.

#### Adverse Effects
Ethionamide is notoriously poorly tolerated by patients. Approximately 50% of individuals are unable to tolerate a single dose larger than 500 mg primarily due to intense gastrointestinal upset.

| Organ System | Specific Adverse Reactions |
| :--- | :--- |
| **Gastrointestinal** | Anorexia, severe nausea and vomiting, gastric irritation, epigastric pain, and metallic taste. |
| **Neurological/Psychiatric** | Drowsiness, mental depression, asthenia, restlessness, tremors, paresthesias, olfactory disturbances, blurred vision, and diplopia. These can largely be mitigated with pyridoxine supplementation. |
| **Hepatic** | Hepatotoxicity and hepatitis occur in about 5% of cases. Regular evaluation of [[liver function tests]] is required during therapy. |
| **Endocrine** | [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], [[gynecomastia]], impotence, and menorrhagia. |
| **Dermatological** | Severe allergic skin rashes, purpura, [[Alopecia Areata\|alopecia]], and acne. |
| **Cardiovascular** | Severe [[postural hypotension]]. |

#### Mnemonic for Ethionamide 
To easily remember the unique side effect profile and characteristics of this drug, use the mnemonic **ETHION**:
*   **E** - **E**ndocrine issues (Hypothyroidism, gynecomastia, impotence)
*   **T** - **T**ummy upset (Severe gastric irritation and anorexia)
*   **H** - **H**epatotoxicity
*   **I** - **I**soniazid analog (Shares *inhA* target; watch for cross-resistance)
*   **O** - **O**ptic and **O**lfactory disturbances
*   **N** - **N**europathy (Always co-administer with Pyridoxine)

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
