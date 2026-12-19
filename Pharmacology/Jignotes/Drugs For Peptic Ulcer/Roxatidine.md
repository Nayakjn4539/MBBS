---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 758
---

# Roxatidine

### Roxatidine and [[H2 Receptor Antagonists]]

Roxatidine is classified as an H2 receptor antagonist (also known as an H2 blocker), a class of medications primarily utilized in the management of [[peptic ulcer disease]] and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD). While highly specific dosing parameters exclusively for Roxatidine are not explicitly detailed in the provided references, it shares the core pharmacological profile, mechanism of action, and therapeutic indications of the overall H2 receptor antagonists class.

#### Mechanism of Action

- **Receptor Blockade:** H2 receptor antagonists function as competitive antagonists of [[histamine]] directly at the H2 receptors located on the [[parietal cells]] of the gastric mucosa.
- **Acid Suppression:** By blocking these receptors, they dose-dependently suppress all phases of gastric acid secretion, which includes the basal, psychic, neurogenic, and gastric phases.
- **Nocturnal Action:** These agents exhibit a particularly profound and complete suppression of basal nocturnal acid secretion.
- **Permissive Role of Histamine:** The secretory responses to other physiological stimuli, such as [[acetylcholine]] (Cholinergic Transmission), [[gastrin]], [[insulin]], and food, are strongly attenuated. This attenuation occurs because blocking histamine removes its permissive role in amplifying the responses to other secretagogues.

> [!warning] Diagram Alert
> Flowchart showing histamine binding to H2 receptors on parietal cells leading to gastric acid secretion, and the competitive blockade of this process by Roxatidine and other H2 blockers

#### Pharmacological Actions

- **Gastric Secretion:** Alongside reducing acid, these drugs significantly reduce the volume of gastric juice and the overall pepsin content. Although intrinsic factor secretion is reduced, it is not suppressed enough to cause [[vitamin B12 deficiency]], even after prolonged therapeutic use.
- **Target Selectivity:** H2 blockers are highly selective agents; they have no effect on H1 mediated responses or on the actions of other neurotransmitters and autacoids.
- **Gastrointestinal Motility:** These medications have no direct pharmacological effect on gastric motility, esophageal motility, or [[lower esophageal sphincter]] (LES) tone.
- **Vascular Effects:** They can attenuate the late-phase fall in [[blood pressure]] that is triggered by high doses of histamine, a response mediated by relaxant H2 receptors located directly on vascular smooth muscle.

#### Clinical Uses

H2 receptor antagonists are broadly indicated for several acid-peptic disorders:

1.  **Ulcer Healing:** To promote the healing of gastric ulcers and [[duodenal ulcers]].
2.  **Reflux Management:** For the symptomatic treatment of uncomplicated gastroesophageal reflux disease (GERD).
3.  **Stress Ulcers:** To prevent the occurrence of stress ulcers in critically ill patients.
4.  **Drug-Induced Ulceration:** For the prevention of gastric ulceration induced by the use of NSAIDs or other cholinergic and histaminergic drugs.

#### Adverse Effects

H2 receptor antagonists are generally well tolerated by most patients and feature a very low incidence of adverse effects.

- **_Common/Minor Effects:_** Include [[Epidemiology & control of acute diarrheal disease|diarrhea]], headache, drowsiness, fatigue, muscular pain, and [[constipation]].
- **_Central Nervous System (CNS) Effects:_** Symptoms such as confusion, delirium, hallucinations, and slurred speech can occasionally occur. These are primarily observed when the drugs are administered intravenously or in elderly patients.
- **_Hematological Effects:_** Rare reports have associated these drugs with blood disorders, including [[Drug Induced Thrombocytopenia|thrombocytopenia]].

#### Mnemonic for H2 Receptor Antagonists

To remember the common drugs in this class, remember: "**C**an **R**eally **F**ix **N**asty **R**eflux"

- **C** - [[Cimetidine]]
- **R** - [[Ranitidine]]
- **F** - [[Famotidine]]
- **N** - Nizatidine
- **R** - Roxatidine

#### Comparison of Acid-Suppressing Agents

| Drug Class                                | Primary Mechanism                                                      | Key Pharmacological Features                                                                         |
| :---------------------------------------- | :--------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------- |
| **H2 Receptor Antagonists**           | Competitive antagonism at H2 receptors                         | Highly effective against basal nocturnal acid secretion; does not alter GI motility. |
| **[[Proton Pump Inhibitors]]** (PPIs) | Irreversible inhibition of the H+, K+-ATPase (proton pump) | Considered the most potent suppressors of gastric acid secretion.                            |
| **Antacids**                          | Chemical neutralization of gastric acid                        | Weak bases that provide rapid symptomatic relief.                                             |

---


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
