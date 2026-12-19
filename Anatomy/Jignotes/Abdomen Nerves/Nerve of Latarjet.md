---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 605
---

# Nerve of Latarjet

### Origin and Formation
The **nerves of Latarjet** (anterior and posterior) are major gastric branches of the vagus nerve that supply the stomach. They are direct continuations of the vagal trunks as they pass into the abdomen. 

*   **Anterior Nerve of Latarjet:** Arises from the Anterior vagal trunk (which is the continuation of the left vagus nerve).
*   **Posterior Nerve of Latarjet:** Arises from the Posterior vagal trunk (which is the continuation of the right vagus nerve).

### Course and Distribution
Both nerves run parallel to each other along the stomach.
*   **Path:** They course downwards along the lesser curvature of the stomach.
*   **Branches:** 
    *   The **anterior nerve of Latarjet** gives off ascending and descending gastric branches to the anterior surface of the stomach and the pylorus. It is accompanied by the hepatic branch.
    *   The **posterior nerve of Latarjet** supplies the posterior surface of the stomach.
    *   A notable branch associated with the posterior vagal trunk is the **Criminal nerve of Grassi**, which supplies the fundus of the stomach.

> [!warning] Diagram Alert
> Anterior and posterior vagal trunks showing the anterior and posterior nerves of Latarjet along the lesser curvature of the stomach

### Functional Anatomy
*   **Parasympathetic Supply:** The nerves of Latarjet carry preganglionic parasympathetic fibers to the stomach.
*   **Action:** They act as the "nerves of filling" or digestion. They are secretomotor to the gastric glands (stimulating gastric acid and pepsin secretion) and motor to the smooth muscles of the stomach wall (enhancing gastric motility and peristalsis).

### Clinical Anatomy
*   **Vagotomy:** The nerves of Latarjet are of immense surgical importance in the treatment of chronic peptic ulcer disease. Surgical sectioning of these nerves reduces gastric acid secretion.
    *   *Truncal Vagotomy:* Cutting the main vagal trunks denervates the entire stomach (including the pylorus, leading to delayed gastric emptying) and other abdominal viscera.
    *   *Highly Selective Vagotomy:* Only the specific branches of the nerves of Latarjet supplying the acid-producing body and fundus of the stomach are severed. The main terminal branches supplying the pyloric antrum and sphincter are preserved to maintain normal gastric emptying (the "crow's foot" branches).
*   **The Criminal Nerve of Grassi:** If this specific posterior branch is missed and left intact during a highly selective vagotomy, it continues to stimulate acid secretion in the gastric fundus, leading to recurrent peptic ulcers.

### Mnemonic
To remember the origin of the vagal trunks and their corresponding nerves of Latarjet, remember the acronym **LARP**:
*   **L**eft vagus forms the **A**nterior vagal trunk (Anterior nerve of Latarjet)
*   **R**ight vagus forms the **P**osterior vagal trunk (Posterior nerve of Latarjet)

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
