---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Histaminics
up: 128
---

# Overview of H2, H3, and H4 receptor antagonists

### H2 Receptor Antagonists

[[H2 receptor antagonists]] (also commonly referred to as H2 blockers) competitively block the actions of [[histamine]] at H2 receptors. While these receptors are present in various tissues, their primary clinical utility lies in the potent inhibition of gastric acid secretion. 

> [!warning] Diagram Alert
> mechanism of H2 receptor antagonists on the gastric parietal cell showing blockade of histamine binding and downstream reduction of cAMP and hydrogen ion secretion

#### Mechanism of Action
* They act as reversible, competitive antagonists of histamine at the basolateral membrane of [[parietal cells]]. ([[Famotidine]] exhibits partial noncompetitive antagonism due to its stronger receptor binding).
* They dose-dependently suppress both basal and nocturnal acid secretion (by approximately 70%) as well as secretion stimulated by food, [[acetylcholine]], or [[gastrin]]. 
* They are highly selective agents and do not exert effects on H1 receptors or other autacoid targets.

#### Pharmacokinetics
* **Absorption:** They have adequate oral absorption, but overall bioavailability is around 60-80% due to first-pass hepatic metabolism.
* **Distribution:** They can cross the placental barrier and reach [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]]; however, penetration through the Blood-Brain Barrier is poor due to their hydrophilic nature.
* **Excretion:** They are eliminated largely unchanged in the urine and [[bile]]; dose reduction is required in patients with [[Acute renal failure|renal failure]].

#### Clinical Uses
* Promoting the healing of gastric ulcers and [[duodenal ulcers]].
* Treatment of uncomplicated [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) and heartburn.
* Prophylaxis for stress ulcers in critically ill patients.

#### Important Drugs
*Mnemonic to remember the H2 blockers:* **C**alm **R**elief **F**or **N**ighttime (acid)
*   **C** = [[Cimetidine]]
*   **R** = [[Ranitidine]]
*   **F** = Famotidine
*   **N** = Nizatidine

| Drug | Key Features |
|---|---|
| **Cimetidine** | The oldest agent. It acts as a weak antiandrogen and can cause [[gynecomastia]] and impotence with long-term use. It is a potent inhibitor of cytochrome P450 enzymes, leading to numerous [[drug interactions]]. |
| **Ranitidine** | More potent than cimetidine. *Note: Some preparations were withdrawn due to contamination issues*. |
| **Famotidine** | The most potent H2 blocker. Available in both IV and oral formulations. |
| **Nizatidine** | Similar to ranitidine; nearly 100% bioavailable. *Note: Some preparations were withdrawn due to contamination issues*. |

#### Adverse Effects & Drug Interactions
* **Common/Minor:** [[Acute Diarrhoeal Diseases|Diarrhea]], headache, drowsiness, fatigue, muscular pain, and [[constipation]].
* **Central Nervous System:** Confusion, delirium, hallucinations, and slurred speech; these are primarily seen in the elderly or with intravenous administration.
* **Endocrine:** Dose- and time-dependent gynecomastia and impotence (specific to cimetidine) which resolve upon discontinuation.
* **Hematological:** Rare reports of [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[vitamin B12 deficiency]] with prolonged use.

### H3 Receptor Antagonists

H3 receptors predominantly function as presynaptic autoreceptors on histamine-releasing neurons and as heteroreceptors on nerve terminals releasing other neurotransmitters. They are mostly concentrated in the [[central nervous system]] (CNS).

#### Mechanism and Therapeutic Potential
* **Mechanism:** Blockade of H3 receptors enhances the release of histamine and other neurotransmitters in the brain.
* **Prototype Drug:** Thioperamide is a selective H3 receptor antagonist.
* **Clinical Targets:** Due to their role in the CNS, H3 antagonists have been actively researched for treating cognitive disorders, regulating the sleep-wake cycle, and managing obesity.

### H4 Receptor Antagonists

H4 receptors are the most recently identified histamine receptors and have a restricted distribution, located primarily on [[Neutrophil Structure and Function|eosinophils]], mast cells, and other inflammatory cells.

#### Mechanism and Therapeutic Potential
* **Mechanism:** They mediate cellular responses involved in the [[Termination of Acute Inflammatory Response|inflammatory response]] and chemotaxis.
* **Clinical Targets:** While the pharmacology is still developing, H4 receptor antagonists hold significant therapeutic potential for treating chronic allergic conditions, asthma, and other immune-mediated inflammatory diseases.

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
