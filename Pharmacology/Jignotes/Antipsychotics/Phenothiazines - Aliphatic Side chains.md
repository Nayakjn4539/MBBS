---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 451
---

# Phenothiazines - Aliphatic Side chains

### Classification of Phenothiazines

Phenothiazines belong to the class of first-generation antipsychotics (also known as typical antipsychotics or conventional neuroleptics). Based on their chemical structure, they are subclassified into three major groups:
*   **Aliphatic side chain derivatives** 
*   **Piperidine side chain derivatives**
*   **Piperazine side chain derivatives**

The aliphatic side chain derivatives are among the oldest and most widely recognized antipsychotic agents.

### Drugs in this Class
*   **[[Chlorpromazine]]**: The prototype neuroleptic drug.
*   **[[Triflupromazine]]**: A related compound, notable for its strong antiemetic properties.

> [!warning] Diagram Alert
> Flowchart classifying typical antipsychotics highlighting the phenothiazine subclasses and their respective drugs

---

### Mechanism of Action
*   **Dopamine Receptor Blockade**: The primary mechanism of action involves the blockade of D2 receptors in the [[limbic system]] and mesocortical areas of the [[central nervous system]]. 
*   **Secondary Receptor Blockade**: These drugs also block other receptors, which contributes to their side-effect profile, including alpha-1 adrenergic receptors, histamine H1 receptors, and [[muscarinic receptors]].
*   **Clinical Effect**: In patients with [[schizophrenia]], they reduce agitation, suppress hallucinations and delusions, relieve anxiety, and correct disturbed thought processes.

---

### Pharmacological Profile and Potency

Aliphatic phenothiazines are considered **low-potency antipsychotics**. Because they require higher doses to achieve dopamine blockade, their off-target receptor binding is significant, leading to a distinct side-effect profile compared to high-potency agents (like haloperidol or piperazine phenothiazines).

*   **[[Sedation]]**: Very High (+++).
*   **Autonomic Effects / Hypotension**: Very High (+++).
*   **Extrapyramidal Symptoms (EPS)**: Moderate (++) – They produce fewer extrapyramidal symptoms compared to high-potency typical antipsychotics because their strong anticholinergic activity intrinsically balances the dopamine blockade in the striatum.
*   **Metabolic Side Effects**: 
    *   Weight gain: Very High (+++).
    *   Lipid abnormalities: Low (+).
    *   Glucose intolerance: Moderate (++).

---

### Specific Drug Details

#### 1. Chlorpromazine
*   **Typical Daily Oral Dose**: 100–600 mg.
*   **Therapeutic Uses**: 
    *   Schizophrenia and other psychotic disorders.
    *   Acute mania.
    *   Intractable hiccups (Drug of choice).
*   **Key Characteristics**: It produces a classic "neuroleptic syndrome" in nonpsychotic individuals, characterized by indifference to surroundings, psychomotor slowing, and emotional quietening. 

#### 2. Triflupromazine
*   **Typical Daily Oral Dose**: 5–30 mg.
*   **Therapeutic Uses**: While it possesses antipsychotic activity, it is mostly used clinically as an antiemetic agent to manage nausea and vomiting.

---

### Adverse Effects

Due to their low potency and broad receptor-binding profile, aliphatic phenothiazines cause several prominent side effects:

*   **Central Nervous System**: Drowsiness, lethargy, and mental confusion are very common. They also lower the seizure threshold and can precipitate convulsions in predisposed individuals.
*   **Cardiovascular System**: Blockade of alpha-adrenergic receptors frequently leads to orthostatic hypotension and palpitations. 
*   **Anticholinergic Effects**: Blockade of muscarinic receptors causes dry mouth, [[urinary retention]], [[constipation]], and loss of visual accommodation.
*   **Endocrine System**: Depression of the Adrenal Gland leads to [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]], which can cause [[amenorrhea]], galactorrhea, [[gynecomastia]], and infertility.

---

### Summary Table: Comparative Profile of Aliphatic Phenothiazines

| Drug | Oral Dose (mg) | Extrapyramidal Effects | Sedation | Hypotensive Effects | Weight Gain |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chlorpromazine** | 100–600 | ++ | +++ | +++ | +++ |
| **Triflupromazine** | 5–30 | ++ | +++ | +++ | +++ |

*(Note: + = Mild, ++ = Moderate, +++ = Severe/High)* 

---

### Mnemonic for Aliphatic Phenothiazine Effects

To remember the side-effect profile of low-potency aliphatic phenothiazines (like Chlorpromazine), remember they make the patient "**SLO-W**":
*   **S** - **Sedation** (High due to H1 blockade)
*   **L** - **Low Potency** (Requires higher doses)
*   **O** - **Orthostatic hypotension** (High due to alpha-1 blockade)
*   **W** - **Weight gain** (High)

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
