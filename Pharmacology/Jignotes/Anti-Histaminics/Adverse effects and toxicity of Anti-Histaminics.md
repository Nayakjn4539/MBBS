---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Histaminics
up: 126
---

# Adverse effects and toxicity of Anti-Histaminics

### Adverse Effects of First-Generation Anti-Histaminics

The adverse effects of anti-histaminics (specifically H1 antagonists) are largely determined by their chemical structure, their ability to cross the Blood-Brain Barrier, and their affinity for central H1 receptors. 

#### Central Nervous System (CNS) Depression
*   First-generation antihistamines produce a variable degree of CNS depression.
*   Therapeutic doses commonly cause diminished alertness, slowed reaction times, and somnolence.
*   Individual susceptibility to these agents varies significantly; a specific dose might incapacitate one patient while leaving another completely alert.

#### Antimuscarinic (Anticholinergic) Effects
*   Many of these drugs possess prominent antimuscarinic properties (or anticholinergic effects) which lead to a reduction in ongoing exocrine secretions, resulting in symptoms like dry mouth.

#### Paradoxical CNS Stimulation
*   Occasionally, patients may experience paradoxical CNS stimulation resulting in restlessness, nervousness, and insomnia.
*   Agents like [[doxepin]] can even trigger disorientation and confusion in patients who are not suffering from clinical depression.

### Class-Specific Adverse Effects of First-Generation Agents

Different chemical classes of first-generation antihistamines present distinct adverse effect profiles.

| Chemical Class | Prototype Drug | Key Adverse Effects |
| :--- | :--- | :--- |
| **Ethanolamines** | [[Diphenhydramine]] | Pronounced [[sedation]] and significant antimuscarinic activity; low incidence of gastrointestinal side effects. |
| **Ethylenediamines** | Pyrilamine | High incidence of gastrointestinal side effects; relatively weak central effects. |
| **Alkylamines** | Chlorpheniramine | Less prone to cause drowsiness; higher incidence of CNS stimulation. |
| **Piperazines** | Hydroxyzine | Considerable CNS-depressant effects. |
| **Tricyclic dibenzoxepins** | Doxepin | Strong drowsiness and anticholinergic effects; risk of confusion. |

> **Mnemonic:** To remember the major adverse effects of First-Generation Antihistamines, think of **"SAD CNS"**:
> **S** - Sedation / Somnolence
> **A** - Antimuscarinic effects (Dry mouth, blurred vision)
> **D** - Disorientation
> **C** - Confusion
> **N** - Nervousness (Paradoxical excitation)
> **S** - [[Seizures]] (in overdose)

### Second-Generation Anti-Histaminics

*   Second-generation antihistamines (e.g., fexofenadine) are practically non-sedating because they exhibit poor penetration across the blood-brain barrier.
*   These newer agents cause significantly fewer adverse effects and offer a superior safety profile compared to older generations.
*   They are highly recommended for individuals working in professions where wakefulness and alertness are absolutely critical, such as pilots.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of adverse effects of first-generation antihistamines versus second-generation antihistamines, focusing on blood-brain barrier penetration and central H1 receptor affinity

### Toxicity and Overdose

*   Central excitation is a prominent and striking feature of antihistamine overdose.
*   Administration of toxic doses frequently leads to severe excitement and convulsions, which are especially dangerous and common in infants.
*   Because of their heightened susceptibility to both central and anticholinergic effects, first-generation antihistamines must be used with extreme caution in children and elderly patients (adults over 65 years of age).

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
