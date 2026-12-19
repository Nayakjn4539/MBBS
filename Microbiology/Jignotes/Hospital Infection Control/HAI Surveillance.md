---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 427
---

# HAI Surveillance

### Hospital Acquired Infection (HAI) Surveillance Parameters

HAI surveillance is a critical component of the hospital infection control programme aimed at identifying, reporting, and analyzing [[nosocomial infections]]. The four key parameters strictly monitored under HAI surveillance are:

*   **CAUTI** (Catheter-associated urinary tract infection)
*   **CLABSI** (Central line-associated bloodstream infection)
*   **VAP** (Ventilator-associated pneumonia)
*   **SSI** (Surgical site infections)

*Note: Open wound infections are explicitly excluded from the standard key parameters of HAI surveillance.*

### Device-Associated Infection Criteria

For an infection to be classified as a **device-associated infection** (such as CAUTI or CLABSI) under surveillance definitions, specific chronological criteria must be met:
*   The medical device must be present in place for **at least 3 calendar days** (i.e., > 2 calendar days) before the onset of infection.
*   *Clinical Example:* If a patient admitted to the hospital develops a fever after the placement of a urinary catheter for >2 days, and the urine culture reveals *[[Escherichia coli]]* ($\ge 10^5$ CFU/mL), the correct surveillance diagnosis is **Healthcare-associated CAUTI**.

### Ventilator-Associated Events (VAEs)

Surveillance for ventilator-associated events follows a tiered algorithm based on objective criteria. All conditions within the VAE algorithm require the patient to meet the **worsening oxygenation criteria** (an increase in the daily minimum positive end-expiratory pressure or fraction of inspired oxygen). The tiered events include:
1.  **VAC** (Ventilator-associated condition)
2.  **IVAC** (Infection-related ventilator-associated complication)
3.  **PVAP** (Possible ventilator-associated pneumonia)

*All of the above events must meet the worsening oxygenation criteria as the foundational baseline for diagnosis.*

### Role of Hospital Infection Control Committee (HICC)

The **[[Hospital Infection Control Committee]] (HICC)** is responsible for supervising the implementation of the hospital infection control programme. Its functions regarding surveillance include:
*   Maintaining active **HAI surveillance** using the four key parameters mentioned above.
*   Developing a structured system for identifying, reporting, analyzing, investigating, and controlling hospital acquired infections.
*   Monitoring **antibiotic usage** and developing **antibiotic policies** to address [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] patterns detected during surveillance.
*   Evaluating and identifying multi-drug resistant organisms (**MDROs**) causing outbreaks, such as *[[Pseudomonas aeruginosa]]* or [[Staphylococcal infections|MRSA]], which often contaminate hospital environments and equipment.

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
