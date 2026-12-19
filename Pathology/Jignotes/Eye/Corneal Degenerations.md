---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1085
---

# Corneal Degenerations

The provided sources do not contain comprehensive information on the topic of "Corneal Degenerations." The texts only briefly mention a few specific corneal findings associated with systemic or genetic conditions, such as:

*   Greenish-brown deposits of copper in Descemet’s membrane (Kayser-Fleischer rings) seen in Wilson disease.
*   Interstitial keratitis, which presents as part of Hutchinson's triad in congenital syphilis.
*   Corneal clouding associated with Hurler syndrome (and its notable absence in Hunter syndrome). 
*   Corneal opacities as a potential ocular complication of rheumatoid arthritis.

Would you like me to use the discovery tool to search for more comprehensive sources on corneal degenerations so that I can generate these medical notes for you?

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
