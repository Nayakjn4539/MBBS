---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 456
---

# Phenothiazines - Piperazine side chains

### Classification and Key Drugs
Phenothiazines are a major chemical class of first-generation (typical) antipsychotic drugs. Based on their chemical side chains, they are subdivided into three groups: aliphatic, piperidine, and piperazine derivatives. 

The **piperazine phenothiazines** include the following key agents:
*   **Trifluoperazine**
*   **Fluphenazine**
*   **Perphenazine**
*   **[[Prochlorperazine]]** (frequently utilized for its antiemetic properties)

> [!warning] Diagram Alert
> table comparing the three subclasses of phenothiazines aliphatic piperidine and piperazine in terms of potency sedation autonomic effects and extrapyramidal symptoms

### Mechanism of Action
Like all typical antipsychotics, the primary therapeutic action of piperazine phenothiazines relies on the potent blockade of postsynaptic dopamine D2 receptors located in the mesolimbic pathway and mesocortical pathway of the [[central nervous system]]. By antagonizing these D2 receptors, they effectively reduce the positive symptoms of [[schizophrenia]]. They also exert significant D2 receptor antagonism in the chemoreceptor trigger zone, conferring potent antiemetic efficacy.

### Pharmacological Profile
The piperazine side chain imparts a distinct pharmacological profile compared to other phenothiazine derivatives. They are considered **high-potency typical antipsychotics**. 

*   **High Potency:** They possess a high affinity for D2 receptors, meaning therapeutic efficacy is achieved at lower milligram dosages compared to low-potency counterparts like [[chlorpromazine]].
*   **Central Nervous System (CNS) Effects:** They have very low affinity for histamine H1 receptors, resulting in minimal [[sedation]]. Additionally, they do not significantly lower the seizure threshold.
*   **Autonomic Effects:** They exhibit minimal autonomic actions. Blockade of alpha-adrenergic receptors and [[muscarinic receptors]] is weak, leading to a much lower incidence of [[postural hypotension]], dry mouth, [[urinary retention]], and blurred vision.
*   **Metabolic and Hepatic Effects:** They are less likely to impair glucose tolerance or cause [[jaundice]] and [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]]. 

### Adverse Effects
Because of their tight and potent binding to dopamine receptors in the [[nigrostriatal pathway]], the major drawback of piperazine phenothiazines is their severe motor toxicities.
*   **Extrapyramidal Symptoms (EPS):** The risk is markedly high (often graded as +++). These include acute muscular dystonia, parkinsonism (rigidity, tremor), and akathisia (severe motor restlessness).
*   **Tardive Dyskinesia:** Long-term use carries a prominent risk of developing irreversible tardive dyskinesia. 
*   **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]:** Due to dopamine blockade in the tuberoinfundibular pathway, they can elevate prolactin levels, leading to galactorrhea or [[amenorrhea]].

### Clinical Uses
1.  **Schizophrenia and Psychotic Disorders:** Used for the acute and chronic management of psychosis.
2.  **Maintenance Therapy (Depot Injections):** **Fluphenazine decanoate** (and perphenazine decanoate) can be formulated as a long-acting injectable (LAI) in a lipid base. It is administered via intramuscular injection every 2 to 4 weeks. This formulation is exceptionally useful for the management of chronic, uncooperative, or non-adherent patients with schizophrenia. 
3.  **Emesis:** Drugs like **prochlorperazine** and **trifluoperazine** are highly effective in controlling severe nausea and vomiting (e.g., associated with [[migraine]] or [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]) due to their action on the chemoreceptor trigger zone.

### Summary Table

| Feature | Piperazine Phenothiazines | Aliphatic Phenothiazines (Reference) |
| :--- | :--- | :--- |
| **Examples** | Trifluoperazine, Fluphenazine | Chlorpromazine, [[Triflupromazine]] |
| **Potency** | High | Low |
| **Extrapyramidal Symptoms** | +++ (Marked) | ++ (Moderate) |
| **Sedation** | + (Mild) | +++ (High) |
| **Postural Hypotension** | + (Mild) | +++ (High) |
| **Anticholinergic Effects** | + (Mild) | +++ (High) |

*(Note: + indicates mild effect, +++ indicates severe/marked effect)*

### Mnemonic
To remember the profile of the Piperazine subgroup, remember:
**"PIPES are High, but don't Sleep or Drop"**
*   **PIPES** = Piperazine phenothiazines (Fluphenazine, Trifluoperazine, Perphenazine)
*   **High** = High potency, High extrapyramidal symptoms (EPS)
*   **Sleep** = Low sedation
*   **Drop** = Low postural hypotension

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
