---
status: pending
tags: []
subject: Forensic Medicine
topic: Identification
up: 43.1
Date: 2026-07-21
Time: 01:07
video link:
---
## Eruption of Temporary (Deciduous) Teeth
At birth, the rudiments of all 20 temporary teeth (4 incisors, 2 canines, and 4 molars in each jaw) are present within the alveolar bone. The eruption of temporary teeth is more regular than that of permanent teeth.

> **Mnemonic for Deciduous Eruption Sequence:** **C**ats **L**ove **M**aking **C**razy **M**eows _(**C**entral incisor $\rightarrow$ **L**ateral incisor $\rightarrow$ First **M**olar $\rightarrow$ **C**anine $\rightarrow$ Second **M**olar)_

|Name of the Temporary Tooth|Average Age of Eruption|Lower Jaw|Upper Jaw|
|:--|:--|:--|:--|
|**Central Incisor**|6 to 8 months|6 to 8 months|7 to 9 months|
|**Lateral Incisor**|8 to 10 months|10 to 12 months|7 to 9 months|
|**First Molar**|12 to 14 months (1 year)|12 to 14 months|12 to 14 months|
|**Canine**|17 to 18 months (1.5 years)|17 to 18 months|17 to 18 months|
|**Second Molar**|24 to 30 months (2 to 2.5 years)|20 to 30 months|20 to 30 months|
## The Period of Mixed Dentition
The period spanning from **6 to 12 years** is anatomically known as the _period of mixed dentition_, during which both temporary and permanent teeth coexist in the jaw.
1. At **6 to 7 years**, the child has exactly **24 teeth** (20 temporary and 4 newly erupted permanent first molars).
2. From **6 to 12 years**, the total number of teeth within the mouth remains constant at **24**, as erupting permanent teeth displace shedding temporary teeth.
3. By **14 years**, the individual typically has **28 permanent teeth** with no deciduous teeth remaining.
4. If the third molars (wisdom teeth) are fully erupted on the OPG, it indicates the individual is strictly **above 17 years of age**.

## Eruption of Permanent Teeth
There are 32 permanent teeth. Developmentally, they are classified into _successional permanent teeth_ (which erupt in place of deciduous teeth, like the premolars) and _superadded permanent teeth_ (which do not have deciduous predecessors, such as all permanent molars).

> **Mnemonic for Permanent Eruption Sequence:** **M**y **I**gloo **I**s **P**retty **P**erfect, **C**ome **M**ake **M**agic _(First **M**olar $\rightarrow$ Central **I**ncisor $\rightarrow$ Lateral **I**ncisor $\rightarrow$ First **P**remolar $\rightarrow$ Second **P**remolar $\rightarrow$ **C**anine $\rightarrow$ Second **M**olar $\rightarrow$ Third **M**olar)_

|Name of the Permanent Tooth|Age of Eruption|Root Calcification Completed|
|:--|:--|:--|
|**First Molar**|6 to 7 years|9 to 10 years|
|**Central Incisor**|6 to 8 years|10 years|
|**Lateral Incisor**|7 to 9 years|11 years|
|**First Premolar (Bicuspid)**|9 to 11 years|12 to 13 years|
|**Second Premolar (Bicuspid)**|10 to 12 years|12 to 14 years|
|**Canine**|11 to 12 years|12 to 13 years|
|**Second Molar**|12 to 14 years|14 to 16 years|
|**Third Molar (Wisdom Tooth)**|17 to 25 years|18 to 25 years|

---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
