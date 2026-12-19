---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1119
---

# Remdesivir

### Remdesivir (Trade Name: Veklury)

#### Overview and Chemical Structure
*   **Drug Class**: Antiviral agent / Broad-spectrum filovirus inhibitor.
*   **Chemical Nature**: It is a phosphoramidate prodrug of a pyrrolo[2,1-f][triazin-4-amino] adenine C-nucleoside.
*   **Developmental Code**: Known in early development and studies as GS-5734.

#### Indications and Clinical Uses
**1. [[COVID-19]] (Novel Coronavirus / 2019-nCoV)**
*   Demonstrated effective *in vitro* inhibition of the recently emerged 2019-nCoV (originally evaluated alongside [[chloroquine]]).
*   **Clinical Application**: Indicated for the treatment of adult patients with **severe** COVID-19.
*   **Treatment Duration**: Standard administration typically involves a 5-day or 10-day treatment course.

**2. [[Remdesivir|Ebola Virus Disease]] (EVD)**
*   Developed as a broad-spectrum inhibitor for the [[Ebola virus]] and other emerging viruses.
*   **Efficacy**: Has demonstrated complete therapeutic protection against the development of Ebola virus disease in infected non-human primate models.

#### Drug Interactions & Administration Cautions
*   **Hydroxychloroquine (HCQS)**: When utilized in COVID-19 management protocols, it is advised to **avoid administering Remdesivir concurrently with HCQS over a 1-hour period**. 

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of the phosphoramidate prodrug Remdesivir (GS-5734) into its active adenine C-nucleoside form, detailing its mechanism of viral RNA polymerase inhibition against SARS-CoV-2 and Ebola virus.

#### High-Yield Mnemonic
To easily remember the key facts about this drug, use the mnemonic **"REMDES"**:
*   **R**NA viruses targeted (inhibits filoviruses and coronaviruses).
*   **E**bola virus disease (provides complete protection in primate models).
*   **M**ust avoid giving with HCQS within 1 hour.
*   **D**uration of therapy for COVID-19 is 5 or 10 days.
*   **E**merging viruses (like 2019-nCoV) are its primary target.
*   **S**evere COVID-19 is a primary clinical indication.

*(Note: The provided sources primarily contain bibliographic references and clinical protocol guidelines regarding this drug, restricting available pharmacokinetic and side-effect data strictly to the points listed above.)*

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
