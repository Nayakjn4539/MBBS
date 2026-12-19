---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 467
---

# Aripiprazole

**Aripiprazole** is a widely used second-generation antipsychotic (SGA), also known as an atypical antipsychotic. It is unique among its class due to its distinct receptor binding profile, acting as a "dopamine system stabilizer." It is utilized in the management of several psychiatric conditions, prominently [[schizophrenia]] and [[bipolar disorder]].

#### Mechanism of Action
Unlike most traditional and atypical antipsychotics that act as full antagonists, aripiprazole has a unique pharmacodynamic profile:
*   **Dopamine D2 receptor partial agonism:** It acts as a partial agonist at dopamine D2 receptors. This allows it to dampen excessive dopaminergic activity in the mesolimbic pathway (treating positive symptoms) while maintaining baseline dopamine activity in the mesocortical pathway (preventing worsening of negative symptoms).
*   **5-HT1A receptor partial agonism:** Modulates serotonin activity, which contributes to its anxiolytic and antidepressant-like properties.
*   **5-HT2A receptor antagonism:** Similar to other SGAs, it blocks these receptors, contributing to its lower propensity for causing extrapyramidal symptoms (EPS).

> [!warning] Diagram Alert
> flowchart showing the dual mechanism of aripiprazole as a partial agonist at dopamine d2 receptors in varying dopamine concentration environments

#### Pharmacokinetics
The pharmacokinetic profile of aripiprazole allows for flexible dosing and steady therapeutic levels.

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Oral Bioavailability** | Approximately 87% |
| **Protein Binding** | >99% bound to [[plasma proteins]] |
| **Metabolism** | Extensively metabolized in the liver via the cytochrome P450 system, specifically the **CYP2D6** and **CYP3A4** isoenzymes. |
| **Active Metabolite** | **Dehydro-aripiprazole**, which shares a similar affinity for D2 receptors as the parent drug and constitutes about 40% of the parent drug concentration in plasma. |
| **Half-Life (t1/2)** | ~47 hours (Parent drug); ~94 hours (Metabolite) |
| **Formulations** | Available as oral tablets, orally disintegrating tablets, short-acting IM injections, and **long-acting injectable formulations** (LAIs) like aripiprazole monohydrate and aripiprazole lauroxil. |

*Clinical Note on CYP2D6 Polymorphism:* Patients who are CYP2D6 poor metabolizers exhibit an 80% increased exposure to the parent drug but a 30% reduced exposure to the active metabolite. Dosage adjustments are often required for these individuals. 

#### Clinical Uses
1.  **Schizophrenia:** Highly effective for treating positive symptoms with some improvement in negative symptoms.
2.  **Bipolar Disorder:** Used in the maintenance therapy of bipolar affective disorder and for the rapid control of acute mania. It is FDA-approved for acute mania in children and adolescents aged 10 to 17 years.
3.  **Major Depressive Disorder:** Used as an add-on (adjunctive) treatment when standard antidepressants yield an inadequate response.
4.  **Dementia-related psychosis & Parkinson's disease psychosis:** Used off-label in low doses, though caution is advised.

#### Adverse Effects and Toxicity Profile
Aripiprazole is generally well-tolerated and features one of the most favorable metabolic profiles among SGAs. 

*   **Akathisia:** A prominent side effect characterized by an inner sense of restlessness and an inability to sit still. This can be treated by lowering the dose or adding a beta-blocker like propranolol.
*   **Minimal Metabolic Effects:** It has zero to minimal impact on weight gain, lipid profiles, and glucose intolerance.
*   **Low Autonomic/Sedative Side Effects:** Due to very low affinity for alpha-1 adrenergic and muscarinic receptors, it has minimal risk of orthostatic hypotension, [[sedation]], or anticholinergic effects (dry mouth, urinary retention).
*   **Cardiovascular:** Low risk of QT interval prolongation. 
*   **Worsening Psychosis:** Rarely, it has been reported to cause a paradoxical worsening of psychotic symptoms in schizophrenia or schizoaffective disorder.

| Adverse Effect Category | Relative Activity of Aripiprazole |
| :--- | :--- |
| **Extrapyramidal Symptoms (EPS)** | ± (Very low, primarily akathisia) |
| **Sedation** | ± (Minimal) |
| **Hypotension** | ± (Minimal) |
| **Antiemetic Effect** | - (None) |

**Mnemonic for Weight-Neutral Atypical Antipsychotics:**
Remember the **"ABCZ"** of antipsychotics that cause *zero* to minimal weight gain (Weight: Neutral):
*   **A** - Aripiprazole
*   **B** - Brexpiprazole
*   **C** - Cariprazine
*   **Z** - [[Ziprasidone]]

#### Drug Interactions
*   **Enzyme Inducers:** Co-administration with strong CYP3A4 inducers (e.g., [[carbamazepine]], [[phenytoin]], [[rifampin]]) will rapidly increase the clearance of aripiprazole, potentially leading to drug failure and necessitating a dose increase.
*   **Enzyme Inhibitors:** Co-administration with CYP2D6 inhibitors (e.g., [[fluoxetine]], [[paroxetine]]) or CYP3A4 inhibitors (e.g., [[ketoconazole]], [[clarithromycin]]) will increase plasma concentrations of aripiprazole, requiring a dose reduction.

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
