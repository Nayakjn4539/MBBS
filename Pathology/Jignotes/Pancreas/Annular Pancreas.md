---
status: pending
tags: []
subject: Pathology
topic: Pancreas
up: 663
---

# Annular Pancreas

### **Definition and Pathogenesis**
* An **annular pancreas** is a rare **developmental malformation** involving the **[[exocrine pancreas]]**.
* It is characterized by the pancreatic tissue abnormally forming a ring (annulus) around the **[[Parts of GI System|duodenum]]**.

> [!warning] Diagram Alert
> Anatomical illustration of the head of the pancreas forming a tight ring around the descending portion of the duodenum, demonstrating the potential for bowel obstruction

### **Clinical Consequences**
* The primary clinical significance of an annular pancreas is the risk of **duodenal obstruction**.
* The ring of pancreas can compress the duodenal lumen, leading to restricted gastric emptying, feeding intolerance, and severe bowel obstruction.

### **Important Associations**
An annular pancreas is a notable complication classically associated with **[[Down Syndrome|Down's syndrome]]**. 

| Genetic Disorder | Associated Gastrointestinal Malformations |
| :--- | :--- |
| **Down's syndrome** | 1. **Annular pancreas**<br>2. **[[Hirschsprung disease]]** (aganglionosis leading to an enlarged colon)<br>3. **Duodenal atresia** (leading to intestinal blockage) |

*Mnemonic to remember Down's Syndrome GI Complications:*
Think **"HAD a blocked gut"**:
**H** - **Hirschsprung disease**
**A** - **Annular pancreas**
**D** - **Duodenal atresia**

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
