---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 869
---

# Anticholinergics as antisecretory drugs

### **Anticholinergics as Antisecretory and Antimotility Drugs**

**Mechanism of Action**
*   Anticholinergic drugs (also referred to as atropinic drugs or muscarinic receptor antagonists) act primarily by reducing bowel motility and diminishing [[intestinal secretion]]. 

**Clinical Efficacy and Indications**
*   **Secretory Diarrhea:** These agents generally possess poor efficacy in the treatment of secretory diarrhoeas.
*   **Drug and Nervous System-Induced Diarrhea:** They may offer clinical benefit in managing [[diarrhoea]] induced by specific drugs (such as neostigmine and [[metoclopramide]]) or by nervous system overactivity.
*   **Symptomatic Relief:** They can provide symptomatic relief in conditions like dysenteries and diverticulitis.

**Role in Combination Therapy**
*   Anticholinergic drugs are rarely employed as primary monotherapy for diarrhoea due to their widespread pharmacological actions on other organ systems.
*   Small, subtherapeutic doses of [[atropine]] (an anticholinergic agent) are frequently formulated in combination with opioid antimotility drugs such as [[diphenoxylate]] or difenoxin.
*   **Abuse Deterrence:** The primary clinical rationale for adding atropine to these synthetic opioids is to discourage drug habituation, abuse, and deliberate overdosage. If a patient attempts to consume high doses of the medication for euphoric central nervous system effects, the atropine component produces highly unpleasant adverse effects.

**Adverse Effects**
*   Systemic anticholinergic effects restrict their broad utility as standalone agents for gastrointestinal disorders.
*   Overdosage or high-dose consumption (especially from combination pills) leads to classic toxicity signs, including nausea, dry mouth, and blurred vision.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of anticholinergic drugs on the enteric nervous system and their inhibitory effects on bowel motility and intestinal secretion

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
