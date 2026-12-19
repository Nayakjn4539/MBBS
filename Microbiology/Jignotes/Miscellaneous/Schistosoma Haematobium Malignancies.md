---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 636
---

# Schistosoma Haematobium Malignancies

### [[Schistosoma haematobium]] Associated [[Xeroderma Pigmentosum#Malignancies|Malignancies]]

#### Overview
Chronic infection with **Schistosoma haematobium** (a type of blood fluke) is strongly associated with the development of malignancies, particularly involving the [[urinary bladder]]. 

#### Types of Bladder Carcinoma
The chronic irritation and granulomatous pathological changes induced by the deposition of parasite eggs in the bladder wall can lead to malignant transformation. 

*   **[[Squamous cell carcinoma]]**: This is the *most common type* of malignancy associated with *Schistosoma haematobium* infection. It is typically seen in patients with a **high to moderate worm burden**.
*   **Transitional cell carcinoma**: This type of carcinoma may also occur, but it is generally seen in areas with a **lighter worm load**.

#### Predisposing Factors
The progression to carcinoma in chronic schistosomiasis is often multifactorial. Important predisposing factors that contribute to the development of these malignancies include:
*   Intake of **nitroso compounds**.
*   Presence of **secondary bacterial infections** within the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract|urinary tract]].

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
