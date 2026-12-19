---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 831
---

# Stimulant Purgatives

### Stimulant Purgatives (Stimulant Laxatives)

**Overview and Mechanism of Action**
*   Stimulant purgatives are a class of [[laxatives]] used to accelerate the motility of the bowel, soften the stool, and increase the frequency of bowel movements.
*   They act primarily by inducing a low-grade inflammation in the large intestine, which stimulates colonic contractions and increases motility.
*   The onset of action typically takes 6 to 8 hours, making them ideal to be administered as a night dose so the effect occurs the following morning.

> [!warning] Diagram Alert
> mechanism of action and site of action of stimulant laxatives in the gastrointestinal tract

**Common Examples**
*   **Diphenylmethane derivatives**: [[Bisacodyl]], [[Sodium picosulfate]].
*   **Anthraquinones / Plant-derived**: [[Senna]], Cascara.

*Mnemonic to remember common stimulant laxatives: **SBC***
*   **S**enna
*   **B**isacodyl
*   **C**ascara

**Clinical Indications**

| Indication | Rationale & Application |
| :--- | :--- |
| **Atonic constipation** (Sluggish bowel) | Indicated when patients show an unsatisfactory response to lifestyle changes, bulk-forming agents, or osmotic laxatives. |
| **Bedridden patients** | Used orally to treat severe [[constipation]] in immobilized individuals (e.g., following a [[Myocardial Infarction)\|myocardial infarction]], [[Stroke and Rheumatic Heart Disease\|stroke]], or in post-operative patients). |
| **Bowel cleansing** | Used for bowel preparation prior to a colonoscopy or radiological X-ray examinations. |

**Prescribing Guidelines**
*   Stimulant laxatives should be administered at the lowest effective dosage.
*   They should be used for the shortest period possible (maximum 10 days for short-term therapy) to achieve regular bowel evacuations and to avoid the high risk of abuse.
*   Treatment cycles may occasionally need to be repeated due to the chronic nature of some forms of constipation.

**Contraindications**
*   **Spastic constipation** / **[[Irritable bowel syndrome]]**: In these conditions, stools are hard, rounded, and stone-like; stimulant purgatives are strictly contraindicated.
*   Patients with red flag signs indicating a more serious illness, such as an acute bowel obstruction.

**Adverse Effects and Complications**
Prolonged use or abuse of stimulant laxatives (the "laxative habit") can lead to severe gastrointestinal and systemic complications:

*   **Gastrointestinal Effects**:
    *   Chronic diarrhea leading to severe [[Chronic abdominal pain|abdominal pain]].
    *   [[Bile Salts|Steatorrhea]] (fat malabsorption).
    *   Protein-losing enteropathy accompanied by [[Plasma Proteins|hypoalbuminemia]].
*   **Fluid and Electrolyte Imbalances**:
    *   Excessive loss of water and critical electrolytes.
    *   Secondary aldosteronism triggered by prominent volume depletion.
*   **Musculoskeletal Effects**:
    *   [[Osteomalacia]] caused by the excessive loss of [[calcium]] in the stool.
*   **Drug-Specific Side Effects**:
    *   **Senna**: Can cause melanosis coli (a benign pigmentation of the colonic wall) and pink or yellow-brown discoloration of the urine.
*   **Dependence**: Significant risk of physical and psychological dependence for the user when used chronically.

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
