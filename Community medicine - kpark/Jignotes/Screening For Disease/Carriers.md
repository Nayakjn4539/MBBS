---
status: Done
tags: []
subject: Community medicine - kpark
topic: Screening For Disease
up: 37.2
Date: 2026-03-31
Time: 20:22
video link:
---
# Carriers
They harbour the infection and transmit diseases.

## Types and Features:

| Carrier      | Feature                                                                                 | Diseases with carrier state                                            |
| ------------ | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Incubatory   | Transmits During Incubation Phase (before signs and symptoms develop)                   | Diptheria<br>Measles<br>Mumps<br>Polio<br>Pertusis<br>HBV<br>Influenza |
| Convalescent | Transmits During Convalescence Phase (recovery period after signs and symptoms resolve) | Diptheria<br>Typhoid<br>Cholera<br>Dysentry<br>Pertusis                |
| Chronic      | Transmits for more than 3 months                                                        | Malaria<br>Meningitis<br>Typhoid<br>Dysentry<br>HBV<br>Gonorrhea       |
| Healthy      | Arises from Subclinical Case/Non Virulent or weak Strain                                | Polio<br>Typhoid<br>Cholera<br>Diptheria<br>Meningitis                 |

## Disease with Carrier State
Carrier State is a condition where a person or an animal harbors a specific infectious agent(bacteria, virus or parasite) without showing symptoms of disease.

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
