---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Histaminics
up: 123
---

### Mechanism of Action of Anti-Histaminics

Anti-histaminics act primarily by blocking the physiological and pathophysiological effects of [[histamine]] at specific [[Histamine#Histamine Receptors|histamine receptors]], which belong to the superfamily of [[G Proteins\|G protein-coupled receptors]] ([[G Proteins|GPCRs]]). The mechanism of action varies significantly depending on the specific receptor subtype targeted (H1 receptor, H2 receptor, H3 receptor, or H4 receptor).

> [!warning] Diagram Alert
> Cellular mechanism of H1 and H2 receptor antagonism by anti-histaminic drugs showing intracellular signaling pathways (cAMP and PLC-IP3-Ca2+)

#### 1. Mechanism of H1 Antagonists
H1 antagonists are primarily utilized to manage allergic reactions, [[urticaria]], and [[anaphylaxis]]. Recent pharmacological evidence classifies many of these agents as inverse agonists rather than pure competitive antagonists, meaning they stabilize the inactive conformation of the H1 receptor.

By inhibiting the H1 receptor, these drugs block the phospholipase C (PLC) and inositol trisphosphate (IP3) pathway, preventing the influx of intracellular [[calcium]]. This results in the following physiological effects:
*   **Vascular Smooth Muscle:** Prevents vasodilation and halts the increase in capillary permeability, thereby suppressing [[edema]] and the flare component of the triple response of Lewis.
*   **Extravascular Smooth Muscle:** Blocks histamine-induced bronchoconstriction and gastrointestinal smooth muscle spasms.
*   **Sensory Nerves:** Suppresses pruritus (itching) and pain triggered by histamine acting on sensory nerve endings.

**Classification and Secondary Mechanisms of H1 Antagonists**

| Feature | First-generation H1 antagonists (e.g., [[diphenhydramine]], [[promethazine]]) | Second-generation H1 antagonists (e.g., cetirizine, fexofenadine) |
| :--- | :--- | :--- |
| **Blood-Brain Barrier (BBB) Penetration** | Highly lipophilic; readily cross the [[Blood-Brain Barrier\|BBB]]. | Poor lipid solubility; do not cross the BBB effectively. |
| **[[Central Nervous System]] Effects** | Cause marked CNS depression resulting in [[sedation]], diminished alertness, and somnolence. | Non-sedating at therapeutic doses. |
| **Receptor Selectivity** | Poor selectivity. Blocks other receptors including [[muscarinic receptors]], alpha-adrenergic receptors, and [[Serotonin#Serotonin Receptors\|serotonin receptors]]. | High selectivity for peripheral H1 receptors. |
| **Additional Properties** | Exhibit local anesthetic properties (by blocking [[Ion channels and pores\|sodium channels]]) and strong anti-emetic effects. | Exhibit mast cell-stabilizing effects and anti-inflammatory properties (reduce cytokine secretion and eosinophil infiltration). |

> **Mnemonic for First-Generation H1 Antagonist Side Effects:**
> Remember **"SAD"**
> **S** - **Sedation** (Crosses BBB to block central H1 receptors)
> **A** - **Anticholinergic effects** (Dry mouth, blurred vision, urinary retention via muscarinic blockade)
> **D** - **Drop in BP** ([[Postural hypotension]] via alpha-adrenergic blockade)

#### 2. Mechanism of H2 Antagonists
H2 antagonists (e.g., [[cimetidine]], [[ranitidine]], [[famotidine]]) are principally used in the management of [[peptic ulcer disease]] and [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD).

*   **Primary Action:** They act as highly selective competitive antagonists at H2 receptors located on the basolateral membrane of [[parietal cells]] in the gastric mucosa. 
    *   *Note:* Famotidine exhibits partly noncompetitive antagonism due to its exceptionally strong binding affinity to the receptor.
*   **Intracellular Effect:** Blockade of the H2 receptor inhibits the activation of adenylyl cyclase, leading to decreased levels of intracellular [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]).
*   **Physiological Outcome:** Suppresses basal, nocturnal, and food-stimulated gastric acid secretion. Furthermore, because histamine plays a permissive role in amplifying responses to other secretagogues, H2 blockade also attenuates the acid-secreting effects of [[acetylcholine]] and [[gastrin]].

#### 3. Mechanism of H3 Antagonists and H4 Antagonists
These are newer classes with emerging therapeutic roles and mostly experimental applications:
*   **H3 Antagonists (e.g., thioperamide):** Target H3 receptors, which predominantly function as inhibitory autoreceptors and heteroreceptors within the central nervous system. Blocking these receptors increases the release of histamine and other neurotransmitters, promoting arousal and wakefulness.
*   **H4 Antagonists:** Target H4 receptors found heavily on immune cells (such as [[Neutrophil Structure and Function|eosinophils]] and mast cells). Their antagonism modifies the [[Termination of Acute Inflammatory Response\|inflammatory response]] and chemotaxis, offering potential therapeutic avenues for chronic inflammatory conditions and [[asthma]].

#### Off-Target Mechanisms (Primarily First-Generation H1 Antagonists)
The mechanism of action of classic anti-histamines extends beyond histamine blockade due to structural similarities with other pharmacological agents:
*   **Anticholinergic action:** Competitive blockade of muscarinic receptors provides therapeutic efficacy in preventing [[motion sickness]] (acting on the [[vestibular apparatus]] and vomiting center) but causes adverse effects like dry mouth and blurred vision.
*   **Alpha-adrenergic blockade:** Leads to smooth muscle relaxation in blood vessels, occasionally causing orthostatic hypotension.
*   **Serotonin antagonism:** Some agents (like cyproheptadine) block 5-HT2 receptors, which can be utilized to stimulate appetite or treat serotonin syndrome.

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
