---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 91
---

# Lochia

### Definition and Overview
Lochia is defined as the postpartum decidual secretions that are discharged from the genital tract during the puerperium. It is a normal physiological occurrence following delivery as the reproductive organs return to their pre-pregnant state.

### Stages of Lochia
The normal progression of lochia occurs in a specific, sequential order as the [[uterus]] undergoes involution. 

| Stage of Lochia | Characteristics |
| :--- | :--- |
| **Lochia rubra** | The initial stage of postpartum bleeding and decidual secretions. |
| **Lochia serosa** | The intermediate stage following the rubra phase. |
| **Lochia alba** | The final stage of the lochial discharge. |

*Mnemonic to remember the correct sequence of lochia:*
**R**eally **S**imple **A**ssessment = **R**ubra → **S**erosa → **A**lba.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential progression of Lochia Rubra to Lochia Serosa and finally to Lochia Alba during the normal puerperium

### Clinical Evaluation and Monitoring
Routine postnatal evaluation requires strict and daily monitoring of the lochial discharge to ensure normal recovery and to rule out postpartum complications.

*   **Progress Charting:** A composite progress chart must be maintained for the patient during the puerperium. This chart should regularly record the character of the lochia alongside other vital signs (such as pulse, respiration, and temperature), as well as urination, bowel movement, and fluid intake and output.
*   **Assessment Parameters:** During the clinical examination, the clinician must specifically evaluate the lochia for:
    *   *Color*
    *   *Odor*
    *   *Character and Amount*

### Abnormalities and Clinical Significance
Deviations from the normal pattern, color, or smell of lochia can serve as an early warning sign of underlying pathology in the postpartum period.

*   **Malodorous lochia:** If the lochia becomes foul-smelling, it is considered a pathological sign. Malodorous lochia is strongly indicative of a puerperal infection or the presence of retained products of conception.
*   **Management Implications:** Any abnormality in the odor or character of the decidual secretions warrants further clinical evaluation (e.g., checking for puerperal fever, uterine tenderness, or subinvolution) to initiate prompt management.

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
