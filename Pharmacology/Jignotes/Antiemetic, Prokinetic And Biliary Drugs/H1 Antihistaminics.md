---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 792
---
# H1 Antihistaminics

### H1 Antihistaminics in Antiemetic Therapy

First-generation H1 antihistamines are extensively used as antiemetic agents, primarily due to their ability to centrally block H1 receptors and their associated anticholinergic properties. Because they readily cross the Blood-Brain Barrier, these agents effectively suppress the emetic reflex pathways. 

> [!warning] Diagram Alert
> Flowchart illustrating the neuronal pathways of emesis, highlighting the vestibular apparatus, chemoreceptor trigger zone (CTZ), vomiting center, and the specific sites where H1 antihistaminics and anticholinergics exert their blockade

### Mechanism of Action
* **Receptor Antagonism**: These drugs competitively block H1 receptors located in the [[vestibular apparatus]], the [[nucleus of the solitary tract]] (NTS), and the vomiting center in the medulla oblongata.
* **Antimuscarinic Activity**: Their efficacy in preventing [[motion sickness]] is strongly correlated with their central anticholinergic activity. They reduce the excitability of the labyrinthine receptors and depress conduction in vestibular-cerebellar pathways.

### Key Antiemetic Drugs in this Class

| Drug Name | Class / Chemical Derivative | Key Features & Clinical Uses | Duration of Action |
| :--- | :--- | :--- | :--- |
| **[[Diphenhydramine]]** | Ethanolamines | Possesses maximum anticholinergic activity and excellent penetration across the blood-brain barrier. Highly effective for motion sickness. | 12 hours |
| **[[Dimenhydrinate]]** | Ethanolamines | Used primarily for motion sickness and [[vertigo]]. Available for oral or intramuscular administration. | 4–6 hours |
| **[[Promethazine]]** | Phenothiazines | Very strong H1 blocker with potent sedative effects and prominent anticholinergic activity. Useful in severe motion sickness and postoperative nausea. | 4–6 hours |
| **Meclizine** | Piperazines | First-line choice for vertigo and motion sickness. Less sedating than ethanolamines and has a much longer duration of action. | 12–24 hours |
| **Cyclizine** | Piperazines | Useful for motion sickness prophylaxis. | 4–6 hours |
| **[[Doxylamine]]** | Ethanolamines | Penetrates the [[central nervous system]] effectively, causing significant sedation. Sometimes used in combination therapies. | 4-6 hours (up to 12h) |

### Clinical Indications
* **Motion Sickness**: The primary indication for this class of antiemetics. Best results are achieved when administered *prophylactically* (before the onset of travel or motion) rather than after nausea and vomiting have already begun.
* **Vertigo**: Useful in managing symptoms related to inner ear disturbances and vestibular dysfunction. 

### Adverse Effects
* **Central Nervous System Depression**: The most common side effect is [[sedation]], ranging from mild drowsiness to deep sleep and diminished alertness. Patients must be warned against driving or operating heavy machinery.
* **Anticholinergic Effects**: Due to non-selective blockade of [[muscarinic receptors]], patients frequently experience dry mouth, blurred vision, [[urinary retention]], and [[constipation]].
* **Paradoxical CNS Stimulation**: Especially in infants, children, or in cases of overdose, these agents can cause paradoxical excitation, resulting in restlessness, nervousness, delirium, and even convulsions.

*Mnemonic for First-Generation Antihistamine Toxicity/Side Effects:*
**"Blind as a bat, dry as a bone, red as a beet, mad as a hatter, and sleepy as a bear."** (Reflects the prominent anticholinergic and central nervous system depressant/stimulant properties).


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
