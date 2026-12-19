---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 454
---

# Phenothiazines - Piperidine side Chains

### Classification and General Features
Phenothiazines are conventional (first-generation) antipsychotics that act primarily by blocking Dopamine D2 receptors in the [[limbic system]] and mesocortical areas. Based on their chemical side chain, they are divided into aliphatic, piperidine, and piperazine derivatives. 

The **piperidine side chain** derivatives represent the low-potency class of phenothiazines. While they possess less potent antipsychotic activity on a per-milligram basis, they exhibit a distinct pharmacological and side effect profile characterized by prominent central and peripheral receptor blockade.

### Drugs in the Piperidine Class
*   **[[Thioridazine]]**: The classical prototype of piperidine phenothiazines. Typical oral dose ranges from 100–400 mg/day.
*   **Mesoridazine** (also listed as Mesondazine): A less commonly discussed derivative with a typical oral dose of 50 mg.

### Mechanism of Action
*   **Dopaminergic Blockade**: Blockade of Dopamine D2 receptors in the brain ameliorates the positive symptoms of [[schizophrenia]]. 
*   **Non-Selective Receptor Blockade**: These agents exhibit high affinity for and prominently block multiple other receptors, including [[muscarinic receptors]], alpha-adrenergic receptors, and histamine H1 receptors, which dictates their prominent side-effect profile.

> [!warning] Diagram Alert
> Flowchart illustrating the inverse relationship between Muscarinic receptor blockade (Anticholinergic activity) and the incidence of Extrapyramidal Symptoms (EPS) in Piperidine Phenothiazines compared to other typical antipsychotics

### Pharmacological and Adverse Effect Profile
The piperidine derivatives are notorious for specific toxicities and a generally high burden of tolerability issues, limiting their long-term clinical utility.

**1. Central Nervous System (CNS) Effects**
*   **[[Sedation]]**: Produces extremely high (+++) levels of sedation, lethargy, and mental confusion, largely attributed to potent histamine H1 receptor blockade.
*   **Extrapyramidal Symptoms (EPS)**: The incidence of EPS (such as parkinsonism, acute muscular dystonia, and akathisia) is notably low (+) compared to other typical antipsychotics. This is because Thioridazine possesses potent inherent anticholinergic properties that balance out the dopaminergic blockade in the [[basal ganglia]]. 

**2. Autonomic and Cardiovascular Effects**
*   **Hypotension**: Highly prominent (+++) [[postural hypotension]] occurs due to strong alpha-adrenergic blockade.
*   **[[Cardiac Arrhythmias]]**: Overdose or standard use can cause Q-T prolongation, leading to fatal cardiac arrhythmias.
*   **Sexual Dysfunction**: Inhibition of ejaculation is a highly characteristic complication of Thioridazine therapy (mediated by alpha-adrenergic blockade).

**3. Anticholinergic Effects**
*   Very high (+++) propensity for antimuscarinic effects.
*   Results in dry mouth, blurred vision, [[constipation]], and urinary hesitancy (particularly problematic in elderly males). 

**4. Metabolic and Endocrine Effects**
*   **Weight Gain**: Produces prominent weight gain, making it less favorable for metabolic health.
*   **[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]**: Increases [[prolactin]] levels (++) due to D2 blockade in the tuberoinfundibular pathway, though lipid and glucose levels are relatively spared.

**5. Unique Ocular Toxicity**
*   **Retinal Degeneration**: Thioridazine causes direct ocular toxicities, including lenticular opacities and severe retinal degeneration. 
*   Because of this progressive ocular damage and its profound cardiotoxic risk, Thioridazine is generally not preferred for long-term psychiatric maintenance.

**6. Antiemetic Properties**
*   Unlike other typical antipsychotics, piperidine derivatives have extremely weak to negligible (±) antiemetic activity.

### Summary Table of Piperidine Phenothiazine Activity

| Pharmacological Parameter | Intensity / Clinical Effect |
| :--- | :--- |
| **Antipsychotic Potency** | Low (Requires higher mg dosing: 100-400 mg/day) |
| **Extrapyramidal Symptoms** | Low (+) |
| **Sedation** | Very High (+++) |
| **Hypotension / Autonomic** | Very High (+++) |
| **Anticholinergic Activity** | Very High (+++) |
| **Antiemetic Effect** | Minimal (±) |

### Mnemonic for Thioridazine Side Effects
To easily remember the unique adverse effect profile of **Thioridazine**, remember the mnemonic **"THIOR"**:
*   **T** - **T**hick waist (Weight gain)
*   **H** - **H**eart issues (Q-T prolongation, cardiac arrhythmias)
*   **I** - **I**nhibits ejaculation
*   **O** - **O**cular toxicity (Retinal degeneration, lenticular opacities)
*   **R** - **R**etention (Urinary retention due to high anticholinergic activity)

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
