---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 759
---

# Anticholinergs as Peptic Ulcer Treatment

### Mechanism of Action in Acid Suppression

Anticholinergic drugs, specifically Antimuscarinic agents, reduce stomach acidity by interfering with the parasympathetic stimulation of the gastrointestinal tract. Their mechanism involves blocking the action of [[Acetylcholine]] (ACh) at specific receptor sites:

*   **M3 Receptor Blockade:** Anticholinergics block the M3 receptors located directly on the [[Parietal cells]], preventing the vagal-mediated stimulation of Gastric acid secretion.
*   **M1 Receptor Blockade:** They block M1 receptors located on the [[Enteric nervous system]] ganglion cells and Enterochromaffin-like cells (ECL cells). Blocking M1 receptors inhibits the local release of [[Histamine]], which is normally a potent amplifier of acid secretion.

> [!warning] Diagram Alert
> schematic diagram illustrating the regulation of the acid-secreting gastric parietal cell highlighting vagal innervation acetylcholine release M1 receptors on ECL cells M3 receptors on parietal cells and the site of action for antimuscarinic drugs

### Classification of Anticholinergics for Peptic Ulcers

#### 1. Non-Selective Antimuscarinic Agents
Historically, traditional non-selective anticholinergics were used to suppress acid, but their systemic effects severely limited their clinical utility.

*   **Examples:** [[Atropine]], [[Propantheline]], and Oxyphenonium.
*   **Pharmacological Profile:** These drugs reduce the overall volume of Gastric juice and decrease pepsin content. However, they do not significantly elevate the gastric pH unless food is present in the stomach to dilute the newly secreted acid. They are also less effective at completely inhibiting stimulated gastric secretion compared to basal secretion.
*   **Clinical Limitations:** To achieve the effective doses required for ulcer healing, non-selective agents invariably produce intolerable Anticholinergic side effects. Due to their widespread receptor blockade, they cause profound [[Xerostomia]] (dry mouth), [[Tachycardia]], [[Urinary retention]], blurred vision, and [[Constipation]].

#### 2. Selective M1 Receptor Antagonists
To bypass the severe systemic side effects of non-selective agents, selective M1 antagonists were developed specifically to target gastric secretion.

*   **Examples:** [[Pirenzepine]] and Telenzepine.
*   **Pharmacological Profile:** 
    *   **Pirenzepine:** A tricyclic drug structurally similar to [[Imipramine]], it exhibits a high selectivity for M1 receptors over M2 and M3 receptors. 
    *   **Telenzepine:** An analogue of pirenzepine that shares its M1 selectivity but acts with a higher potency.
*   **Efficacy:** At therapeutic doses of 100–150 mg/day, Pirenzepine produces healing rates for [[Duodenal ulcers]] and Gastric ulcers that are comparable to those achieved by [[H2 Receptor Antagonists]] such as [[Cimetidine]] and [[Ranitidine]]. They also provide benefit in preventing the recurrence of ulcers.
*   **Side Effect Profile:** Because they selectively target M1 receptors and have limited penetration into the [[Central nervous system]] (CNS), central muscarinic disturbances are avoided. Peripheral side effects like dry mouth, constipation, and visual disturbances are relatively rare and significantly less marked than with non-selective agents. Side effects necessitate drug withdrawal in less than 1% of patients.

### Summary of Anticholinergic Agents in Peptic Ulcer Disease

| Drug Class | Agents | Primary Receptor Target | Side Effect Profile |
| :--- | :--- | :--- | :--- |
| **Non-Selective Antimuscarinics** | Atropine, Propantheline, Oxyphenonium | M1, M2, M3 | Severe and dose-limiting (intolerable at therapeutic doses) |
| **Selective M1 Antagonists** | Pirenzepine, Telenzepine | M1 | Mild and relatively low incidence (<1% withdrawal rate) |

### Current Clinical Status

Despite their historical usage (primarily in Europe, Japan, and Canada), Anticholinergic drugs are currently considered obsolete in the routine management of [[Peptic Ulcer Disease]] and are not currently utilized in the U.S. for this indication. 

The introduction of highly efficacious, fast-acting, and safer [[Proton Pump Inhibitors]] (PPIs) and H2 Receptor Antagonists has effectively rendered both selective and non-selective antimuscarinic drugs redundant, sending them into clinical oblivion for ulcer management.

### Mnemonic
To easily remember the specific anticholinergics historically utilized for peptic ulcer disease, remember that **P**eptic **U**lcers **P**refer **T**o **A**void **A**cid:
*   **P**irenzepine (Selective M1)
*   **P**ropantheline (Non-selective)
*   **T**elenzepine (Selective M1)
*   **A**tropine (Non-selective)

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
