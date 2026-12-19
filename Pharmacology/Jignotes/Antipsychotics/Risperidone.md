---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 465
---

# Risperidone

#### Overview
*   **Class**: Atypical antipsychotic (also known as a Second-generation antipsychotic or SGA).
*   It is known for exerting the **maximum D2 receptor blockade** among all the atypical antipsychotics.

#### Mechanism of Action
*   **Dual Receptor Antagonism**: Exerts its therapeutic effects primarily by blocking both D2 receptors (dopaminergic) and 5-HT2A receptors (serotonergic).
*   The blockade of 5-HT2A receptors helps to mitigate some of the motor side effects typically associated with intense D2 blockade and improves efficacy against the negative symptoms of [[schizophrenia]].
*   Also exhibits antagonism at alpha-1 adrenergic receptors and H1 histamine receptors, which accounts for several of its adverse autonomic and central nervous system effects.

#### Pharmacokinetics
*   **Metabolism**: Extensively metabolized in the liver (via the cytochrome P450 system, particularly the **CYP2D6** isoenzyme) into its major active metabolite, **[[paliperidone]]** (9-hydroxyrisperidone).
*   **Formulations**: Readily passes into the brain and has a large volume of distribution. Available as oral tablets and as **long-acting injectable** (LAI) formulations (e.g., risperidone microspheres). The LAI formulations typically have a therapeutic duration of action of 2 to 4 weeks and are highly beneficial for outpatients with poor medication adherence.

#### Clinical Indications
*   **Schizophrenia**: Effective for managing both positive and negative symptoms. The typical adult dose ranges from **2–8 mg/day**.
*   **[[Bipolar disorder]]**: FDA-approved for the treatment of acute mania, including use in children and adolescents aged 10 to 17 years.
*   **[[Tic disorder]]s / [[Tic Disorder#Tourette Syndrome|Tourette syndrome]]**: Used as a pharmacological option to control tics, such as abnormal excessive blinking and grunting sounds.

#### Dosing Guidelines (Pediatric/Adolescent)
For specific populations, such as children and adolescents, dosing is strictly weight-based:
*   **Patients < 20 kg**: Initial daily dose is **0.25 mg**, with a target dose of **0.5 mg/day**.
*   **Patients > 20 kg**: Initial daily dose is **0.5 mg**, with a target dose of **1.0 mg/day**.
*   *Overall therapeutic range in this demographic is typically 0.5 to 3.0 mg/day.*

#### Adverse Effects
Because of its potent D2 blockade, risperidone shares a side effect profile more closely resembling typical antipsychotics at higher doses:
*   **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]**: Carries the **maximum risk of elevating prolactin levels** among atypical antipsychotics. This can lead to endocrine disturbances such as [[amenorrhea]], galactorrhea, [[gynecomastia]], and infertility.
*   **Extrapyramidal symptoms (EPS)**: Highest risk of EPS (e.g., akathisia, acute dystonia, parkinsonism) among the atypical agents, especially when administered at higher doses.
*   **Metabolic Effects**: Associated with weight gain, [[Hyperlipidemia|dyslipidemia]], and [[Diabetes Mellitus\|hyperglycemia]]/[[Metabolic Syndrome\|insulin resistance]] (though it presents slightly less metabolic risk than [[clozapine]] or [[olanzapine]]).
*   **Autonomic and CNS Effects**: 
    *   Orthostatic hypotension (due to alpha-1 adrenergic blockade).
    *   Mild to moderate sedation (due to H1 histamine blockade).

#### Summary Table: Risperidone Characteristics
| Feature | Description |
| :--- | :--- |
| **Class** | Atypical antipsychotic |
| **Target Receptors** | D2 receptor, 5-HT2A receptor |
| **Active Metabolite** | Paliperidone (9-hydroxyrisperidone) |
| **Key Toxicities** | Hyperprolactinemia (Max risk), Extrapyramidal symptoms |
| **Daily Dose (Adults)** | 2–8 mg/day |

> [!warning] Diagram Alert
> Flowchart detailing the hepatic metabolism of Risperidone via CYP2D6 into its active metabolite Paliperidone, mapping its subsequent receptor targets (D2 and 5-HT2A) and corresponding clinical effects/side effects.

**Mnemonic to remember key Risperidone facts: RISPER**
*   **R**eceptor block (D2 receptor and 5-HT2A receptor)
*   **I**ncreased prolactin (Maximum risk for hyperprolactinemia)
*   **S**chizophrenia & Symptoms of Mania
*   **P**aliperidone (Major active metabolite)
*   **E**PS (Highest risk of extrapyramidal symptoms among atypicals)
*   **R**elease formulations (Available as long-acting injectable microspheres)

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
