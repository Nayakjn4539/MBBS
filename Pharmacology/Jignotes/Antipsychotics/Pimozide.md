---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 460
---
# Pimozide

**Classification and Chemistry**
*   Pimozide belongs to the pharmacological class of Typical Antipsychotics, which are also widely known as First-Generation Antipsychotics or classical neuroleptics.
*   Chemically, it is categorized under "Others" in the conventional antipsychotic classifications, distinguishing it from standard classes like phenothiazines, thioxanthenes, and [[butyrophenones]].

**Mechanism of Action**
*   **D2 Receptor Antagonism**: Exerts its primary therapeutic effect by competitively blocking excess [[Dopamine Precursor - Levodopa|dopamine]] at the D2 receptors located on postsynaptic neurons.
*   **Target Pathways**: Predominantly acts on the dopaminergic mesolimbic pathway and mesocortical pathway within the [[central nervous system]].
*   By dampening dopamine activity in these specific brain pathways, Pimozide effectively reduces the positive symptoms of [[schizophrenia]] and other psychoses.

> [!warning] Diagram Alert
> Flowchart showing Pimozide blocking D2 receptors in the mesolimbic pathway leading to reduction of positive psychotic symptoms

**Clinical Indications**
*   **Schizophrenia**: Used for the management of acute psychotic episodes and chronic maintenance therapy.
*   **Other Psychoses**: Indicated generally for managing severe psychotic disorders.

**Adverse Effects Profile**
Because Pimozide is a classical neuroleptic, it is associated with several class-wide side effects due to its non-selective blockade of dopamine receptors, [[muscarinic receptors]], and alpha-adrenergic receptors in various brain regions and peripheral tissues.

| Side Effect Category | Clinical Manifestations | Underlying Mechanism |
| :--- | :--- | :--- |
| **Extrapyramidal Symptoms (EPS)** | Acute dystonia (muscle spasms, torticollis), Akathisia (motor restlessness), Parkinsonism (tremor, rigidity), Tardive dyskinesia (lip-smacking, tongue protrusion) | Blockade of D2 receptors in the [[nigrostriatal pathway]]. |
| **Neuroleptic Malignant Syndrome (NMS)** | Extreme muscle rigidity, hyperthermia, altered mental status, unstable blood pressure | Idiosyncratic, potentially fatal reaction to intense dopamine blockade. |
| **Endocrine Effects** | [[Amenorrhea]], galactorrhea, [[gynecomastia]], infertility, [[erectile dysfunction]] | Depression of the [[Adrenal Gland\|hypothalamus]] leading to increased [[prolactin]] levels. |
| **Anticholinergic Effects** | Dry mouth, [[urinary retention]], [[constipation]], loss of visual accommodation | Blockade of muscarinic receptors. |
| **Anti-adrenergic Effects** | Lowered blood pressure, orthostatic hypotension | Blockade of peripheral alpha-adrenergic receptors. |

*Note: The provided sources strictly detail Pimozide as a typical antipsychotic; therefore, the profile above reflects the established class properties of classical neuroleptics. Be aware that outside of the provided sources, Pimozide is distinctly known for its specific indication in Tourette's syndrome and carries a severe risk for QT prolongation, which you may want to independently verify.*

**Mnemonic for Typical Antipsychotic Side Effects:**
*Think of "**A**ntipsychotics **C**ause **E**xtra **P**roblems"*
*   **A** - **A**utonomic instability / **A**nticholinergic effects
*   **C** - **C**ardiovascular effects (Orthostatic hypotension)
*   **E** - **E**xtrapyramidal symptoms (EPS) / **E**ndocrine effects
*   **P** - **P**rolactinemia / **P**arkinsonism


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
