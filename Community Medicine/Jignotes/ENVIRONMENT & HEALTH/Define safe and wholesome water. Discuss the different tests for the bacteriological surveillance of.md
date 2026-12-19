---
status: pending
tags: []
subject: Community Medicine
topic: ENVIRONMENT & HEALTH
up: 312
---

# Define "safe and wholesome water". Discuss the different tests for the bacteriological surveillance of drinking water.

### Safe and Wholesome Water

Water intended for human consumption must be both **safe** and **wholesome**. This is a standard definition in public health engineering and community medicine.

**Definition:**
Water is defined as **safe and wholesome** if it meets the following four criteria:
1.  Free from pathogenic agents.
2.  Free from harmful **chemical substances**.
3.  Pleasant to the taste (i.e., free from color and odor).
4.  Usable for **domestic purposes**.

*Note: Water is considered "polluted" or "contaminated" if it fails to meet these criteria.*



***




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
