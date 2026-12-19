---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 455
---

# Thioridazine

Thioridazine is a low-potency first-generation antipsychotic (typical antipsychotic) belonging to the phenothiazine chemical class. It is primarily used in the management of [[schizophrenia]] and other psychotic disorders, but it has largely fallen out of favor as a first-line treatment due to its significant adverse effect profile, particularly its severe cardiotoxicity and retinal toxicity. 

#### Classification & Pharmacology
*   **Class:** Typical antipsychotics / First-generation antipsychotics
*   **Chemical Group:** Phenothiazines
*   **Potency:** Low (Requires higher doses, typically 100–400 mg/day, to achieve antipsychotic efficacy compared to high-potency agents like haloperidol).

> [!warning] Diagram Alert
> Flowchart illustrating the blockade of multiple receptors (Dopamine D2, Muscarinic M1, Histamine H1, Alpha-1 adrenergic) by Thioridazine and their respective clinical side effects

#### Mechanism of Action
*   **Primary Action:** Competitively blocks dopamine D2 receptors in the mesolimbic pathway and mesocortical pathway of the [[central nervous system]], reducing the positive symptoms of psychosis.
*   **Secondary Receptor Blockade:** Thioridazine demonstrates low selectivity and potently blocks multiple other receptor types, which explains its prominent side-effect profile:
    *   **Muscarinic cholinergic receptors (M1)**
    *   **Alpha-1 adrenergic receptors**
    *   **Histamine H1 receptors**

#### Pharmacological Profile & Relative Activity
Compared to high-potency antipsychotics, thioridazine possesses a distinct activity profile across different physiological parameters:

| Pharmacological Activity | Relative Intensity | Underlying Mechanism |
| :--- | :--- | :--- |
| **Extrapyramidal symptoms** | Low (+) | Strong anticholinergic activity balances dopamine blockade in the striatum |
| **[[Sedation]]** | High (+++) | Strong histamine H1 receptor blockade |
| **Hypotension** | High (+++) | Strong alpha-1 adrenergic receptor blockade |
| **Antiemetic effect** | Weak (±) | Weak action on the chemoreceptor trigger zone |
| **Anticholinergic effects** | High (+++) | Strong muscarinic receptor blockade |

#### Adverse Effects
The side effects of thioridazine are notable, frequently dose-related, and directly linked to its broad receptor-binding profile.

*   **Ocular Toxicity:**
    *   Uniquely causes pigmentary retinopathy at high doses, leading to diminished [[visual acuity]] and a characteristic symptom described as **"brown vision"**.
    *   May also cause loss of visual accommodation due to antimuscarinic effects.
*   **Cardiovascular Effects:**
    *   Carries a very high risk of **QT interval prolongation**, which can provoke fatal [[cardiac arrhythmias]] (such as torsades de pointes).
    *   Causes prominent orthostatic hypotension resulting from alpha-adrenergic blockade.
*   **Autonomic / Anticholinergic Effects:**
    *   Extremely high propensity for dry mouth, blurred vision, [[constipation]], and urinary hesitancy.
    *   Urinary retention is a specific concern in elderly males with underlying [[benign prostatic hyperplasia]].
*   **Sexual Dysfunction:**
    *   Notable for causing inhibition of ejaculation (or retrograde ejaculation), primarily due to its potent alpha-adrenergic blocking properties.
*   **Central Nervous System:**
    *   Marked drowsiness, lethargy, and mental confusion upon initiation.
    *   Advantageously, it has a lower risk of extrapyramidal symptoms (like acute dystonia or parkinsonism) compared to high-potency typicals.

#### Memory Aid: Thioridazine Side Effects
**"THIOR"**
*   **T** - **T**hioridazine
*   **H** - **H**eart issues (QT prolongation, [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]])
*   **I** - **I**nhibition of ejaculation
*   **O** - **O**rthostatic hypotension
*   **R** - **R**etinopathy (brown vision)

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
