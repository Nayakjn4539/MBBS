---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 870
---

# Antimotility Drugs

**Overview**
Antimotility drugs are pharmacological agents primarily used for the symptomatic treatment of non-infectious, mild-to-moderate [[diarrhoea]]. They act by reducing the motility of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], increasing the transit time of the luminal contents, and thereby promoting the absorption of water and electrolytes.

### Classification of Antimotility Drugs
The most effective and widely used antimotility drugs are synthetic opioid agonists.
1. **Peripheral Mu-Opioid Agonists**: [[Loperamide]]
2. **Systemic Opioid Agonists**: [[Diphenoxylate]], Difenoxin, and occasionally [[Codeine]].
3. **Muscarinic Receptor Antagonists**: [[Atropine]] (primarily used in combination with opioids to prevent abuse).

> [!warning] Diagram Alert
> flowchart showing the classification of antidiarrheal drugs highlighting antimotility agents and their site of action in the gi tract

### Mechanism of Action
* **Receptor Binding**: These drugs primarily act as agonists at mu-opioid receptors located in the myenteric plexus of the [[enteric nervous system]].
* **Reduced Motility**: Activation of these receptors suppresses the rhythmic inhibition of muscle tone. This leads to a decrease in propulsive [[peristalsis]] and an increase in resting basal tone, creating nonpropulsive segmental contractions.
* **Increased Absorption**: By delaying the transit of intestinal contents, there is increased contact time with the mucosal surface, allowing for greater water absorption and electrolyte absorption.
* **Decreased Secretion**: Opioids also directly inhibit [[intestinal secretion]] by acting on secretomotor neurons in the submucosal plexus.

### Key Drug Profiles

#### 1. Loperamide
* **Origin**: A derivative of [[morphine]] with highly selective action on the gastrointestinal tract.
* **Pharmacokinetics**: It has very low penetration across the Blood-Brain Barrier because it is an active substrate for the P-glycoprotein efflux transporter. Therefore, it lacks central analgesic or euphoric effects at normal therapeutic doses.
* **Efficacy**: It is 40–50 times more potent than morphine as an antidiarrheal agent.
* **Black Box Warning**: Exceeding the recommended dosage can result in severe cardiac events, including torsades de pointes, [[cardiac arrest]], and death.

#### 2. Diphenoxylate and Difenoxin
* **Origin**: Structural analogs of meperidine. Difenoxin is the active metabolite of diphenoxylate and is somewhat more potent than morphine.
* **Formulation**: They are formulated as fixed-dose combinations with subtherapeutic doses of atropine.
* **Rationale for Atropine**: At therapeutic doses, diphenoxylate has no central nervous system effects. However, at high doses, it can cross the blood-brain barrier and cause euphoria. The added atropine causes unpleasant anticholinergic toxicity (e.g., dry mouth, palpitations, blurred vision) if an overdose is taken, thereby discouraging abuse and habituation. 
* **Regulation**: Listed as Schedule V controlled substances.

### Adverse Effects

| Drug | Common Adverse Effects | Severe/Overdose Toxicity |
| :--- | :--- | :--- |
| **Loperamide** | [[Constipation]], abdominal cramps, nausea | [[Paralytic ileus]], CNS depression (especially in children), torsades de pointes (at high doses) |
| **Diphenoxylate / Difenoxin** | Constipation, dizziness, drowsiness | CNS depression, respiratory depression, anticholinergic toxicity (from atropine) |

### Contraindications and Precautions
* **Infectious Diarrhoea**: Contraindicated in patients with severe dysentery (diarrhea with high fever or blood in the stool) caused by invasive organisms (e.g., *[[Shigella]]*, *[[Enteric Fever|Salmonella]]*, *Campylobacter*), as decreasing motility can delay the clearance of the pathogen and exacerbate the infection.
* **[[Inflammatory Bowel Disease]] (IBD)**: Should be avoided in patients with active [[ulcerative colitis]] or [[Crohn's disease]] due to the high risk of precipitating toxic megacolon.
* **Pediatrics**: Contraindicated in young children (generally under 2-4 years of age) due to an increased sensitivity to CNS depression and the risk of developing paralytic ileus.

### Mnemonic for Antimotility Drugs

**"L-O-A-D"** to remember key concepts of antimotility agents:
* **L** - **Loperamide** (Leading drug, Low CNS entry)
* **O** - **Opioid agonists** (Mechanism of action)
* **A** - **Atropine** added (to Diphenoxylate to prevent Abuse)
* **D** - **Diphenoxylate** / **Difenoxin** (Dangerous in Dysentery)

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
