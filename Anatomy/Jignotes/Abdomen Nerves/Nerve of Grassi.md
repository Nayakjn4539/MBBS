---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 604
---

# Nerve of Grassi

### Nerve of Grassi (Criminal Nerve)

The **Nerve of Grassi** is a highly significant anatomical and surgical branch of the abdominal autonomic nerve supply, primarily regulating acid secretion in the stomach. 

#### Origin and Anatomical Course
* **Source:** It is a branch of the posterior vagal trunk. 
* **Formation:** The posterior vagal trunk is the direct abdominal continuation of the right [[vagus nerve]].
* **Associated Branches:** It arises alongside the posterior nerve of Latarjet and the celiac branch. 

#### Major Vagal Branches in the Abdomen
To understand the anatomical context of the Nerve of Grassi, it is helpful to look at the primary divisions of the vagal trunks as they enter the abdomen:

| Vagal Trunk | Origin | Key Branches |
| :--- | :--- | :--- |
| **Anterior Vagal Trunk** | Continuation of the Left Vagus nerve | Hepatic branch, Anterior nerve of Latarjet |
| **Posterior Vagal Trunk** | Continuation of the Right Vagus nerve | Celiac branch, Posterior nerve of Latarjet, **Nerve of Grassi** |

#### Clinical Anatomy and Applied Significance
* **Surgical Importance:** A vagotomy is a surgical procedure performed to deliberately sever the vagal nerve supply to the stomach in order to significantly reduce gastric acid secretions. 
* **The "Criminal" Nerve:** The Nerve of Grassi is notoriously known among surgeons as the *criminal nerve of Grassi*. It branches off high up and can be easily missed during a highly selective vagotomy.
* **Consequences of Sparing:** If the surgeon fails to identify and cut this specific nerve branch, it will continue to provide parasympathetic stimulation to the stomach. This leads to continuous acid secretion and a high risk of recurrent peptic ulcer disease.

> [!warning] Diagram Alert
> course of the posterior vagal trunk and the branching of the nerve of grassi to the stomach

#### Mnemonic to Remember
* **"Criminals hide in the Back"**: The **Criminal** Nerve of Grassi comes from the **Back** (**Posterior** vagal trunk) and avoids getting "caught" (cut) during a vagotomy!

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
