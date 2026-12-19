---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 841
---

# Docusates

### Docusate

**Overview**
Docusate is classified as a surfactant laxative or stool softening agent used in the management of bowel motility disorders. It is widely utilized to soften the stool and ease defecation, primarily serving a prophylactic role rather than acting as a rapid treatment for acute [[constipation]].

**Mechanism of Action**
* Acts primarily as an anionic surfactant.
* Lowers the surface tension of the stool.
* Promotes water absorption and lipid penetration into the feces, which ultimately leads to a softer stool mass that is significantly easier to pass.

> [!warning] Diagram Alert
> mechanism of action of docusate lowering surface tension and allowing water penetration into feces

**Clinical Indications**
Docusate is generally indicated to *prevent* constipation rather than to treat severe, acute episodes. It is especially beneficial for:
*   **Bedridden patients**: To counteract sluggish bowel movements caused by prolonged immobility.
*   **Postoperative patients**: To prevent the need for straining during defecation, which could compromise surgical incisions.
*   **Myocardial infarction** patients: Easing stool passage prevents dangerous cardiovascular stress and Valsalva maneuvers.
*   **[[Stroke and Rheumatic Heart Disease|Stroke]]** or **bone fracture** patients: Where immobility and potential neurological deficits strongly predispose individuals to constipation.
*   *Note:* It is frequently utilized as an alternative to bulk-forming agents or osmotic laxatives (like [[lactulose]]) for maintaining regular bowel habits in these susceptible groups.

**Comparison of Docusate with Other Laxative Agents**

| Laxative Class | Drug Examples | Primary Mechanism of Action |
| :--- | :--- | :--- |
| **[[Stool Softeners]] / Surfactants** | Docusate | Lowers surface tension; promotes water absorption directly into the feces. |
| **Bulk-forming agents** | Bran, Methylcellulose, [[Psyllium]] | Increases stool bulk and retains water to mechanically stimulate [[peristalsis]]. |
| **Osmotic laxatives** | Lactulose, [[Sodium phosphate]], Polyethylene glycol | Draws water into the intestinal lumen via a high [[osmotic pressure]] gradient. |
| **Stimulant laxatives** | [[Bisacodyl]], [[Senna]], Castor oil | Directly irritates/stimulates the [[enteric nervous system]] and promotes fluid secretion. |

**Mnemonic for Docusate**
*Remember the acronym **DOCUSATE** to easily recall its clinical profile on an exam:*
*   **D** - Detergent action (surfactant property)
*   **O** - [[Osmosis]] enhancer (promotes water absorption into the stool)
*   **C** - Constipation prevention
*   **U** - Uncomplicated mechanism (lowers surface tension)
*   **S** - Stool softening agent
*   **A** - Avoids straining (crucial for myocardial infarction and postoperative patients)
*   **T** - Transit made comfortable
*   **E** - Emollient laxative classification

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
