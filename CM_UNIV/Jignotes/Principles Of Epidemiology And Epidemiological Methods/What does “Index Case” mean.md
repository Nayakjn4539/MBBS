---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 75
---

# What does “Index Case” mean

### **Definition of Index Case**
An **Index Case** is defined as the *very first case* of a communicable disease that comes to the attention of the investigator or is reported to the health care system. 

<u>*Crucial Distinction:*</u> The index case is **not always** the primary case. Often, a disease has already been circulating in a community before a patient gets sick enough to visit a clinic or before a doctor correctly identifies and reports the condition. 

### **Comparison: Primary vs. Index vs. Secondary Cases**

| Case Type | Definition | Key Characteristic |
| :--- | :--- | :--- |
| **Primary Case** | The absolute *first* case of a communicable disease introduced into the population unit being studied. | The actual biological start of the outbreak in that community. |
| **Index Case** | The *first* case that comes to the notice of the public health investigator or health system. | The start of the *investigation*. |
| **Secondary Case** | Cases that develop directly from contact with the primary case. | Represents the active transmission and spread of the disease. |

**💡 Mnemonic to Remember the Case Types:**
Remember the acronym **P.I.S.** (Like taking the P.I.S. out of a disease outbreak!):
*   **P** - **P**rimary Case: First to **P**op up in the **P**opulation.
*   **I** - **I**ndex Case: First to be **I**nvestigated by the doctor. 
*   **S** - **S**econdary Case: Next to **S**uffer from the **S**pread.

### **Clinical & Epidemiological Relevance**
*   **Outbreak Investigation:** Identifying the index case is the critical trigger for an epidemic investigation. From the index case, epidemiologists work *backwards* (contact tracing to find the true primary case and source of infection) and *forwards* (to find secondary cases and halt transmission). 
*   **Surveillance & Containment:** The moment an index case of a highly contagious or eradicated disease (such as a wild poliovirus or exotic disease) is reported, it instantly triggers a massive public health response, isolation protocols, and containment measures.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of an outbreak. It should show a "Primary Case" infecting multiple people. One of those newly infected people walks into a hospital and is labeled the "Index Case" (triggering the investigator's response), while the other infected individuals are labeled "Secondary Cases".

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
