---
status: pending
tags: []
subject: Gynaecology
topic: Urinary Fistulae And Stress Incontinence
up: 255
---

# Vesico-vaginal Fistula

### Definition
A Vesicovaginal Fistula (VVF) is an abnormal fistulous communication extending between the [[urinary bladder]] and the [[vagina]], allowing the continuous involuntary discharge of urine into the vaginal vault. It is the most common type of urogenital fistula.

### Etiology and Pathogenesis
The causes vary significantly based on the socioeconomic setting.

#### 1. Obstetric Causes (Most common in developing countries)
*   **Mechanism:** [[Obstructed labor]] leads to prolonged compression of the soft tissues (bladder base, urethra, and vaginal wall) between the fetal head and the maternal pubic symphysis.
*   **Pathology:** This pressure causes ischemia $\rightarrow$ necrosis $\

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
