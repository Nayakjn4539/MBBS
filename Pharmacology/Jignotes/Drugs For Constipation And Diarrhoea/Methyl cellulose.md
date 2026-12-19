---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 830
---

# Methyl cellulose

#### Classification
*   **Pharmacological Class:** Bulk-forming laxative / Bulk laxative
*   **Nature:** It is a semi-synthetic, colloidal, hydrophilic derivative of [[cellulose]]. 

#### Mechanism of Action
*   **Bulk-forming agents** like methyl cellulose contain indigestible fibers that reach the colon largely unchanged. It remains poorly fermentable in the large intestine. 
*   It absorbs water and swells, adding significant bulk to the intestinal contents.
*   This mechanism increases the volume and lowers the viscosity of the intestinal contents, resulting in the formation of a large, soft, semisolid to solid stool.
*   The increased bulk mechanically stimulates [[peristalsis]] and promotes bowel movement.
*   **Onset of Action:** It typically requires 1–3 days to produce a laxative effect.

#### Dosage and Administration
*   **Standard Dose:** A dose of 4–6 g/day is satisfactory in most individuals, often divided as approximately 2 g three times a day.
*   **Administration:** It must always be swallowed with adequate amounts of water (never taken dry) to prevent esophageal obstruction and ensure proper hydration of the stool.

#### Indications
*   **Functional constipation**: It is a safe and natural way of treating [[constipation]] in individuals on a low-fiber diet.
*   **[[Irritable bowel syndrome]] (IBS)**: Long-term administration can help overcome symptoms of IBS. It is also useful in IBS-related diarrhea because it absorbs excess water, helping to form almost solid to 'formed' stools.
*   **Convalescence**: Useful in conditions where straining at stools must be avoided (e.g., [[haemorrhoids]], anal fissures, or post-[[Myocardial Infarction)|myocardial infarction]]).
*   **[[Colostomy]]**: Can improve stool consistency in patients with a colostomy.

#### Adverse Effects and Precautions
*   **Gastrointestinal issues:** Bloating and flatulence are the most common side effects, though they usually decrease with time.
*   **Drug Interactions:** Bulk laxatives may interfere with the absorption of other concurrently administered drugs.
*   **Allergy:** All bulk laxatives carry a slight risk of causing allergic reactions.
*   **Contraindications:** It should be strictly avoided in patients with intestinal stenosis or adhesions in the gut.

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
