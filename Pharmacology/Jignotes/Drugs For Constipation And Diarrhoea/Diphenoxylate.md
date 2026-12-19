---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 871
---

# Diphenoxylate

### Overview & Mechanism of Action
Diphenoxylate is a synthetic opioid that is structurally related to meperidine. It is widely utilized as an effective antidiarrheal agent.

*   **Mechanism:** It acts primarily as an agonist at the mu opioid receptors located within the [[enteric nervous system]]. 
*   **Effect on Motility:** Activation of these receptors inhibits excitatory cholinergic pathways, leading to a suppression of both propulsion and peristalsis. This significantly prolongs the transit time of intestinal contents, thereby increasing water absorption and increasing the viscosity of the bowel contents.
*   **Potency:** As an antidiarrheal, it is somewhat more potent than [[morphine]]. 

> [!warning] Diagram Alert
> mechanism of action of diphenoxylate and difenoxin on enteric nervous system and intestinal motility

### The Co-formulation Strategy (Abuse Deterrent)
Unlike peripherally restricted opioids (such as [[loperamide]]), diphenoxylate can cross the Blood-Brain Barrier and produce euphoria and other typical [[central nervous system]] effects when taken at high doses (e.g., 40–60 mg/day). Because it is a Schedule V controlled substance with a potential for abuse, it is strictly formulated with a subtherapeutic dose of an anticholinergic agent:
*   **Standard Preparation:** 2.5 mg diphenoxylate combined with 25 μg atropine sulfate per tablet.
*   **Purpose:** Deliberate overdosage to achieve an opioid "high" will simultaneously induce severe, unpleasant anticholinergic effects (e.g., weakness, nausea, dry mouth, blurred vision) caused by the [[atropine]], effectively discouraging habituation and abuse.

### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Extensively and rapidly absorbed after oral administration. |
| **Metabolism** | Rapidly deesterified in the liver to its principal active metabolite, difenoxin (diphenoxylic acid). |
| **Peak Plasma Levels** | Achieved within 1 to 2 hours post-administration. |
| **Half-life (t1/2)** | Approximately 12 hours for the active metabolite (difenoxin). |

### Therapeutic Uses and Dosage
*   **Indication:** Symptomatic management of acute and chronic [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Adult Dosage:** Initially, two tablets (5 mg total) are given, followed by one tablet (2.5 mg) every 3 to 4 hours. The total dose must not exceed 20 mg/day. Acute diarrhea usually improves within 48 hours; if chronic diarrhea does not improve within 10 days at the maximum daily dose, the medication is unlikely to be effective.
*   **Pediatric Dosage:** An oral solution (2.5 mg per 5 mL) is available but must be used extremely cautiously. The initial dose is 0.3 to 0.4 mg/kg per day administered in four divided doses (maximum 10 mg/day). 

### Adverse Effects & Toxicity
*   **Gastrointestinal:** Severe [[constipation]] and risk of [[paralytic ileus]] upon overdosage.
*   **Neurological:** CNS depression (which is especially pronounced and dangerous in children), drowsiness, and dizziness.
*   **Anticholinergic Symptoms:** Overuse triggers atropine toxicity, leading to dry mouth, blurred vision, [[tachycardia]], and [[urinary retention]].
*   **Severe Complications:** In patients with active [[inflammatory bowel disease]] (e.g., [[ulcerative colitis]]), the use of diphenoxylate can precipitate toxic megacolon, a life-threatening complication.

### Contraindications
*   **Active Colitis:** Strictly contraindicated in severe inflammatory bowel disease due to the high risk of toxic megacolon.
*   **Young Children:** Generally avoided or used with extreme caution in pediatric populations due to their high susceptibility to CNS depression and paralytic ileus.
*   **Infectious Diarrhea:** Should be avoided if an invasive bacterial infection or pseudomembranous colitis is suspected, as inhibiting motility impedes the clearance of pathogens and toxins.

### Mnemonic for Quick Recall
Remember **DIP-A** to recall the core concepts of Diphenoxylate:
*   **D** – **D**erivative of meperidine
*   **I** – **I**nhibits peristalsis (treats diarrhea)
*   **P** – **P**rodrug-like (converted to active difenoxin)
*   **A** – **A**dded atropine (to prevent abuse)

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
