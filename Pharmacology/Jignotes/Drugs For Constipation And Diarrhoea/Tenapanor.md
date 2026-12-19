---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 846
---

# Tenapanor

#### Overview
Tenapanor is a novel pharmacological agent classified under [[laxatives]], utilized primarily in the management of [[constipation]]. It acts via a unique mechanism that distinguishes it from traditional osmotic laxatives or [[stimulant purgatives]].

#### Mechanism of Action
*   **Target Receptor:** Tenapanor acts by specifically inhibiting the Na-proton exchanger (also known as the Na+-H+ exchanger or NHE). 
*   **Action:** By blocking this specific exchanger in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], it prevents the normal absorption of [[sodium]] from the intestinal lumen into the bloodstream.
*   **Physiological Effect:** The retention of sodium within the gut lumen creates an osmotic gradient that naturally draws water into the intestines. This subsequently increases stool water content, softens the stool, and accelerates intestinal transit time, effectively relieving constipation.

> [!warning] Diagram Alert
> flowchart showing tenapanor blocking the na-proton exchanger in the intestinal epithelium leading to sodium and water retention in the lumen

#### Clinical Indications
*   **Primary Use:** Prescribed for the management of constipation and related bowel motility disorders. It is often categorized alongside other modern pro-motility and secretory approaches for refractory cases of constipation.

#### Comparative Pharmacology: Newer Laxative Agents
To understand where Tenapanor fits in the spectrum of modern laxative drugs, it is helpful to compare it with other novel agents used for similar indications:

| [[Apixaban#Drug Class\|Drug Class]] | Drug Name | [[Bicarbonate Buffer#Mechanism of Action\|Mechanism of Action]] |
| :--- | :--- | :--- |
| **Na-proton exchanger inhibitor** | **Tenapanor** | Inhibits the Na-proton exchanger to increase luminal sodium and water. |
| **Chloride secretory agents** | [[Lubiprostone]] | Activates Type II chloride channels to increase fluid secretion into the gut. |
| **Guanylate cyclase activators** | [[Linaclotide]] | Activates guanylate cyclase, leading to increased fluid secretion. |
| **5-HT4 receptor agonists** | [[Mosapride]], [[Prucalopride]] | Stimulates 5-HT4 receptors to promote gastrointestinal motility and [[peristalsis]]. |

#### Mnemonic
***"TENA-panor keeps Na IN"***
*   **TENA**: Tenapanor
*   **Na IN**: Keeps **Na** (Sodium) **IN** the intestinal lumen by blocking the Na-proton exchanger.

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
