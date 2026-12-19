---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 245
---

# Enumerate the Minimum Need Programme

### **Minimum Needs Programme (MNP)**

**Launch and Objectives**
*   **Launched**: The MNP was introduced in the first year of the **_Fifth Five-Year Plan (1974–1978)_**. 
*   **Core Objective**: To ensure a basic minimum standard of life for all sections of people, particularly the underprivileged and underserved rural populations, and to reduce inter-regional disparities.
*   **Delivery Strategy**: Facilities under the MNP are provided as a package to an area through an _intersectoral approach_ to achieve a greater, synergistic impact.

---

### **Components of the Minimum Needs Programme**

The programme started with essential components targeting rural upliftment, and later expanded in subsequent Five-Year Plans to include energy, sanitation, and food distribution.

| Plan Period | Components Added to the Programme |
| :--- | :--- |
| **Fifth Five-Year Plan (1974-78)** | 1. **R**ural Health <br> 2. **R**ural Water Supply <br> 3. **R**ural Electrification <br> 4. **E**lementary Education <br> 5. **N**utrition <br> 6. **E**nvironmental improvement of Urban Slums <br> 7. **H**ouses for landless labourers |
| **Sixth Five-Year Plan (1980-85)** | 8. **A**dult Education |
| **Seventh Five-Year Plan (1985-90)** | 9. **R**ural Domestic Energy <br> 10. **R**ural Sanitation <br> 11. **P**ublic Distribution System (PDS) |

---

### **Mnemonic to Remember the Core 8 Components**

Here is a funny and easy-to-remember mnemonic to recall the primary 8 components of the MNP:
👉 **"<u>H</u>ungry <u>W</u>olves <u>E</u>at <u>E</u>very <u>A</u>dult, <u>N</u>ot <u>S</u>mall <u>H</u>ounds"**

*   **H**ungry ➔ **H**ealth (_Rural Health_)
*   **W**olves ➔ **W**ater (_Rural Water Supply_)
*   **E**at ➔ **E**lectrification (_Rural Electrification_)
*   **E**very ➔ **E**lementary Education 
*   **A**dult ➔ **A**dult Education
*   **N**ot ➔ **N**utrition
*   **S**mall ➔ **S**lums (_Environmental improvement of Urban Slums_)
*   **H**ounds ➔ **H**ousing (_Houses for landless labourers_)

---

### **Public Health & Clinical Relevance**

*   **Health Infrastructure Development**: The MNP was the primary vehicle providing state sector funding for the establishment and upgradation of **Primary Health Centres (PHCs)**, **Sub-Centres**, and **Community Health Centres (CHCs)**. It set the target of 1 PHC per 30,000 population in plains and 20,000 in tribal/hilly areas.
*   **Social Determinants of Health**: The programme practically applies the concept that health cannot be achieved in isolation. It addresses crucial non-health determinants like safe drinking water, basic sanitation, housing, and nutrition.
*   **Tackling Malnutrition**: Through the MNP, the "Special Nutrition Programme" was expanded, linking it to health, potable water, and sanitation, specifically targeting vulnerable groups like pregnant/lactating mothers and preschool children.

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
