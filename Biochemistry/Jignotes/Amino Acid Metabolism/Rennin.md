---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 470
---
# Rennin

Rennin is a specialized proteolytic enzyme that plays a critical role in protein digestion during the early stages of life. 

#### Key Characteristics of Rennin
*   **Target Substrate:** It specifically digests casein, which is the primary milk protein.
*   **Location of Action:** The enzyme is active within the stomach. 
*   **Target Population:** It is uniquely significant in infants to efficiently process and digest breast milk or formula.
*   **Essential Cofactor:** The enzymatic action of Rennin on casein strictly requires the presence of [[Calcium]] ions (Ca++). 

> [!warning] Diagram Alert
> Flowchart showing the conversion of milk casein into a digested protein clot by Rennin in the presence of Calcium ions in the infant stomach

#### High-Yield Exam Summary

| Feature | Description |
| :--- | :--- |
| **Enzyme** | Rennin |
| **Substrate** | Casein (Milk protein) |
| **Location** | Stomach |
| **Active Age Group** | Infants |
| **Required Mineral** | Calcium (Ca++) |

***Mnemonic to easily remember Rennin's function:***
**"Rennin Cares for Children's Calcium"**
*   **R**ennin (The Enzyme)
*   **C**asein (The Substrate)
*   **C**hildren (Found in Infants)
*   **C**alcium (The Required Ion)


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
