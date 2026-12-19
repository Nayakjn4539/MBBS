---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 652
---

# Ligament of Treitz

### Ligament of Treitz (Suspensory Muscle of the Duodenum)

**Definition and Overview**
The Ligament of Treitz, formally named the *musculus suspensorius duodenii*, is a vital fibromuscular band that suspends and supports the terminal portion of the duodenum. It serves as a major anatomical and surgical landmark in the abdominal cavity, officially demarcating the junction between the duodenum and the jejunum.

**Anatomical Attachments and Course**
The structure acts as a tethering point for the gastrointestinal tract to the posterior abdominal wall and diaphragm. 
*   **Origin (Superior Attachment):** It arises from the right crus of the [[diaphragm]], situated closely to the right side of the esophagus.
*   **Course:** From its diaphragmatic origin, it passes downwards, running vertically *behind* the [[pancreas]].
*   **Insertion (Inferior Attachment):** It firmly attaches to the posterior surface of the duodenojejunal flexure and extends onto the third (horizontal) and fourth (ascending) parts of the duodenum.

> [!warning] Diagram Alert
> Attachment and course of the Ligament of Treitz extending from the right crus of the diaphragm descending behind the pancreas to the duodenojejunal flexure

**Embryological Origin**
Developmentally, the Ligament of Treitz represents the structural remnant of the **superior retention band** of the primitive midgut.

**Functional and Clinical Significance**

| Feature | Anatomical & Clinical Details |
| :--- | :--- |
| **Mechanical Support** | It actively suspends and supports the duodenojejunal flexure, maintaining the structural angle needed to facilitate the smooth passage of intestinal contents from the duodenum into the jejunum. |
| **Surgical Landmark** | Universally utilized by surgeons to quickly locate the duodenojejunal flexure during abdominal surgeries and exploratory laparotomies. |
| **Upper vs. Lower GI Division** | It acts as the definitive anatomical boundary separating the upper gastrointestinal tract from the lower gastrointestinal tract. Gastrointestinal bleeding occurring *above* this ligament is classified as upper GI bleeding, whereas bleeding *below* it is classified as lower GI bleeding. |

**Mnemonic**
To easily remember the attachments and relations of the Ligament of Treitz, think of **"CRPD"** (Crucial Retention Pulls Duodenum):
*   **C**rus (Right crus of the diaphragm serves as its origin)
*   **R**etention band (Its embryological origin is the superior retention band)
*   **P**ancreas (Passes posterior to this organ)
*   **D**uodenojejunal flexure (Serves as its insertion point)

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
