---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 502
---

# Dapoxetine

The provided sources do not contain any specific information about the antidepressant drug dapoxetine. 

However, the sources do discuss the broader class of selective serotonin reuptake inhibitors (SSRIs), which includes similar medications. SSRIs are frequently associated with sexual dysfunction as an adverse effect, specifically causing delayed ejaculation and anorgasmia. Because they reliably delay climax, SSRIs have an established secondary clinical use in the treatment of premature ejaculation. 

Please note that specific details regarding dapoxetine's unique pharmacokinetics, dosing, or precise FDA indications are not represented in the given sources, and you may want to independently verify that information.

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
