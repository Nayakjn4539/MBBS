---
status: Done
tags: []
subject: Community medicine - kpark
topic: Concept Of Health And Disease
up: 7.1
Date: 2026-03-27
Time: 21:46
video link:
---
# **Sullivan's Index (Disability-Free Life Expectancy)**

Sullivan's Index, also known as Disability-Free Life Expectancy (DFLE), is a composite health indicator that incorporates both morbidity and mortality data to measure the overall health status of a community. It specifically measures the expectation of life free of any disability.

#marrow
>[!Think]
>Why is Sullivan's Index not mortality indicator?
>QID 273271

**Mathematical Formula** The index is calculated by subtracting the probable duration of bed disability and the inability to perform major daily activities from the overall life expectancy.

$$Sullivan's\ Index = Life\ Expectancy - \left( \text{Duration of bed disability} + \text{Inability to perform major activities} \right)$$

**Key Characteristics and Importance**

- **Comprehensive Measurement:** It is considered one of the most advanced health indicators currently available because it goes beyond simple survival metrics (like crude death rate or basic life expectancy) and accounts for the quality of life.
- **Age-Structure Independent:** The index reflects the current health of a population adjusted for mortality levels and is completely independent of the population's age structure.
- **Direct Indicator of Well-being:** By focusing on the years lived without restrictions or sickness, it serves as a direct indicator of the true health, well-being, and functional capacity of a community.

**Practical Example** To illustrate how it is applied in public health statistics: In the USA in 1965, the overall expectation of life was 70.2 years, whereas the expectation of life free of disability (Sullivan's Index) was 64.9 years. This indicated that an average individual could expect to spend approximately 5.3 years of their life living with a disability.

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
