---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 143.1
Date: 2026-03-17
Time: 08:48
video link:
---
**Brill-Zinsser disease** is a recurrent, chronic manifestation of epidemic typhus, which is caused by the bacterium Rickettsia prowazekii. Following an initial, primary episode of epidemic typhus, the infectious organisms are not entirely cleared from the body. Instead, they can persist in the human host for many months or even years as a latent infection without producing any noticeable clinical symptoms. After this prolonged period of dormancy, the disease can reactivate and relapse, presenting clinically as Brill-Zinsser disease.
While the patient is experiencing this relapsed state, human lice can acquire the Rickettsia organisms by feeding on the patient and can subsequently transmit the infection to other susceptible humans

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
