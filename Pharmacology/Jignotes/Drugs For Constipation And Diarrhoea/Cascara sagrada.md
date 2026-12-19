---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 837
---

# Cascara sagrada

**Class**: Stimulant laxatives (also known as irritant laxatives).

#### Mechanism of Action
*   **Direct Stimulation**: Cascara sagrada directly affects [[Absorption of Carbohydrates|enterocytes]], enteric neurons, and gastrointestinal smooth muscle.
*   **Low-Grade Inflammation**: It induces a localized, low-grade inflammation specifically in the large intestine.
*   **Fluid Accumulation and Motility**: This process inhibits salt and water absorption, promotes the accumulation of water and electrolytes in the intestinal lumen, and stimulates intestinal motility (peristalsis) to facilitate bowel evacuation.

#### Pharmacokinetics
*   **Onset of Action**: Generally takes **6 to 8 hours** to produce a laxative effect after oral administration.

#### Clinical Indications
*   **[[Constipation]]**: Used as a second-line agent for the short-term management of acute or chronic constipation, typically when patients do not respond to first-line strategies like dietary fiber, fluid intake, or osmotic laxatives.

#### Adverse Effects
*   **Melanosis coli**: Regular or prolonged use can cause a characteristic dark pigmentation of the colonic mucosa.
*   **Urine Discoloration**: May cause a harmless **pink or yellow-brown discoloration** of the urine.
*   **Abdominal Cramps**: Excessive purging and griping pain can occur in some individuals due to exaggerated peristalsis.
*   **Fluid and Electrolyte Imbalance**: Overdosage or chronic use can lead to significant loss of water and electrolytes (which can manifest as [[hypokalemia]] and secondary aldosteronism).
*   **Atonic colon (Cathartic colon)**: Habitual use for prolonged periods can damage the myenteric plexus, resulting in an atonic, non-functioning colon and dependency on laxatives for bowel movements.

#### Important Precautions and Guidelines
*   **Duration of Therapy**: To avoid laxative dependence and the development of an atonic colon, the use of cascara sagrada should be restricted to short-term therapy (**maximum of 10 consecutive days**) at the lowest effective dosage.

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
