---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 838
Date: 2026-07-15
Time: 08:05
video link:
---

### 5-HT4 Agonists

5-HT4 agonists are a class of prokinetic agents and [[laxatives]] primarily utilized to treat gastrointestinal motility disorders such as chronic constipation, gastroparesis, and [[irritable bowel syndrome]]. 

#### Mechanism of Action
5-HT4 receptors are physiologically located in the brain, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], [[bladder]], and [[heart]]. 
*   In the gastrointestinal tract, activation of prejunctional 5-HT4 receptors on intrinsic myenteric interneurons enhances the release of the excitatory [[Neurotransmitter Exocytosis|neurotransmitter]] [[acetylcholine]]. 
*   This local release of acetylcholine stimulates gastrointestinal smooth muscle motility, induces peristaltic movements, and decreases the transit time of gastrointestinal contents down the length of the tract. 
*   These agents also improve the tone of the [[lower esophageal sphincter]], augmenting forward propulsion.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of 5-HT4 agonists binding to prejunctional receptors on enteric neurons, leading to increased acetylcholine release and subsequent enhanced peristalsis and accelerated GI transit

#### Individual Agents

**1. [[Prucalopride]]**
*   **Pharmacology:** A highly selective 5-HT4 receptor agonist.
*   **Clinical Use:** Marketed for the treatment of chronic constipation in women when other laxatives fail to provide adequate relief, and for constipation-predominant irritable bowel syndrome. 
*   **Dose:** 2 mg once daily (elderly patients should start with 1 mg once daily).
*   **Safety Profile:** Unlike older agents in this class, prucalopride has low affinity for 5-HT1B/1D receptors and cardiac potassium channels. Consequently, it is free from cardiovascular risks and does not cause QT prolongation. 

**2. [[Cisapride]]**
*   **Pharmacology:** The first approved agent with prokinetic activity, exhibiting pan-prokinetic action (from esophagus to colon) via 5-HT4 receptor activation and weak 5-HT3 antagonism. Also stimulates cAMP-dependent chloride secretion in the colon, increasing water content in stools.
*   **Clinical Use:** Highly effective for [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] due to its ability to improve lower esophageal sphincter tone.
*   **Toxicity & Status:** Metabolized by CYP3A4, leading to severe [[drug interactions]]. High plasma concentrations activate HERG channels (inward rectifying potassium channels in the heart), causing dangerous QT prolongation and torsades de pointes (ventricular arrhythmia). Due to these fatal risks, its use is banned or highly restricted globally. 

**3. Tegaserod**
*   **Pharmacology:** A 5-HT4 receptor partial agonist acting on the colon.
*   **Clinical Use:** Introduced for constipation-predominant irritable bowel syndrome. 
*   **Toxicity & Status:** Withdrawn from the market after postmarketing surveillance revealed an increased risk of ischemic cardiovascular events, including [[edema]], heart attack, and [[Stroke and Rheumatic Heart Disease|stroke]]. These adverse effects were attributed to its cross-reactivity with 5-HT1B/1D receptors.

**4. Other Agents**
*   **[[Mosapride]]** and **[[Itopride]]** are additional 5-HT4 agonists utilized as prokinetic agents. 

#### Summary of Clinical Features

| Drug | Receptor Profile | Clinical Indication | Notable Adverse Effects / Status |
| :--- | :--- | :--- | :--- |
| **Prucalopride** | Selective 5-HT4 agonist | Chronic constipation, IBS-C | Headache, dizziness, fatigue, [[Chronic abdominal pain\|abdominal pain]], [[Epidemiology & control of acute diarrheal disease\|diarrhea]] (generally subside during use); *Cardiac Safe* |
| **Cisapride** | 5-HT4 agonist, weak 5-HT3 antagonist | Gastroesophageal reflux disease, gastroparesis | QT prolongation, Torsades de pointes; *Banned/Restricted* |
| **Tegaserod** | Partial 5-HT4 agonist | Constipation-predominant IBS | Myocardial infarction, stroke; *Withdrawn* |

*Note: Common minor side effects for this class include diarrhea, abdominal cramps, flatulence, and headache.*

**Mnemonic to remember 5-HT4 Agonists used for GI motility:**
**C**onstipation **P**rompts **M**e **T**o **I**ntervene
*   **C** - Cisapride
*   **P** - Prucalopride
*   **M** - Mosapride
*   **T** - Tegaserod
*   **I** - Itopride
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
