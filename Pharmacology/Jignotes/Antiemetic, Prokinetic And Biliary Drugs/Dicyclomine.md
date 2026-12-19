---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 791
---

# Dicyclomine

**Overview and Classification**
*   Dicyclomine is primarily classified as an antimuscarinic agent. 
*   It acts clinically as an antispasmodic agent to relieve smooth muscle contractions in the gastrointestinal tract and other organ systems.

**Mechanism of Action**
*   As an antimuscarinic drug, it competitively blocks the action of [[acetylcholine]] at [[muscarinic receptors]]. 
*   This specific receptor blockade leads to the relaxation of smooth muscles, thereby reducing spasms, hypermotility, and associated pain. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of dicyclomine blocking muscarinic receptors leading to gastrointestinal smooth muscle relaxation

**Therapeutic Indications**
Dicyclomine is utilized in the management of various gastrointestinal and spasmodic conditions:
1.  **Abdomen pain**: Widely used to relieve smooth muscle cramps and spasms in the gastrointestinal tract.
2.  **Infectious diarrhoea**: Helps in reducing associated abdominal discomfort and hypermotility.
3.  **[[Dysmenorrhea]]**: Effective in alleviating pelvic and lower abdominal smooth muscle spasms associated with menstruation.
4.  **[[Peptic ulcer disease]]**: Categorized among the pharmacological agents used in the management of peptic ulcers, serving as an adjunct therapy to modulate gastric motility.

**Dosage and Route of Administration**
| Parameter | Clinical Guidelines |
| :--- | :--- |
| **Route of Administration** | Oral |
| **Standard Dosage** | 10–20 mg |

*Mnemonic for Clinical Uses of Dicyclomine*
To easily remember the indications for dicyclomine, use the mnemonic **PAID**:
*   **P** - Peptic ulcer disease
*   **A** - Abdomen pain (most common)
*   **I** - Infectious diarrhoea
*   **D** - Dysmenorrhea

**Related Pharmacology Context**
*   Dicyclomine belongs to the same broad functional category of gastrointestinal antispasmodics as glycopyrrolate and [[scopolamine]].
*   Because its mechanism of action relies on muscarinic blockade, prescribers must be mindful of class-wide antimuscarinic side effects typical of this category (such as dry mouth, [[urinary retention]], and [[constipation]]).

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
