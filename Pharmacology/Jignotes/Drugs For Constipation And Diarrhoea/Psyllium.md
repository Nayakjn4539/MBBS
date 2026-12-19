---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 828
---

# Psyllium

### Psyllium (Ispaghula / Isabgol)

Psyllium husk is a highly effective, natural agent utilized primarily in the management of gastrointestinal disorders. It is derived from the seeds of the plantago herb (*Plantago ovata*) and is widely known as ispaghula or isabgol in many regions. It is a prominent member of the bulk-forming laxatives category. 

#### Mechanism of Action
Psyllium acts as an indigestible dietary fibre that modifies the physical properties of the stool and the local colonic environment:
*   **Water Absorption:** It contains a hydrophilic mucilloid that strongly attracts and retains water within the intestinal lumen.
*   **Stool Modification:** By retaining water, it increases the total volume and lowers the viscosity of the intestinal contents, resulting in the formation of a large, soft, and solid stool.
*   **Colonic Fermentation:** The mucilloid undergoes significant fermentation in the colon, which stimulates an increase in the colonic bacterial mass, further adding to fecal bulk.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of bulk forming laxatives from water absorption to bowel movement

#### Clinical Indications
*   **[[Constipation]]:** Used widely in commercial products for the treatment of general constipation.
*   **Spastic Constipation (Irritable Bowel):** It is the first-choice laxative for patients presenting with hard, rounded, stone-like stools, commonly associated with [[irritable bowel syndrome]]. It is often taken over weeks or months to regulate bowel habits.
*   **[[Colostomy]] Care:** Bulk-forming agents like psyllium are beneficial for improving stool consistency in patients with a colostomy.

#### Pharmacokinetics and Onset of Action
*   **Onset Time:** The therapeutic effect is not immediate; it generally takes between 12 and 72 hours (1 to 3 days) to produce a laxative effect.
*   **Absorption:** Dietary fibres like psyllium are unabsorbable by the human digestive tract.

#### Dosage and Administration
*   **Standard Dose:** The usual dose ranges from 2.5 to 4 g (equivalent to 1–3 teaspoons).
*   **Titration:** The dose is usually titrated upward gradually until the desired bowel consistency and frequency are achieved.
*   **Fluid Requirement:** It must be administered in at least 250 mL of fluid (like fruit juice). Adequate water intake is critically stressed during therapy to prevent choking or intestinal obstruction.

#### Adverse Effects & Drug Interactions
*   **Bloating and Flatulence:** The most common side effect is bloating, largely due to colonic fermentation of the soluble fiber. This symptom usually decreases with continued use over time.
*   **Allergy:** All bulk laxatives, including psyllium, have the potential to cause allergic reactions.
*   **Drug Interactions:** Because of its bulky and hydrophilic nature, psyllium may interfere with the absorption of other concurrently administered drugs.

### Summary Table: Psyllium Overview

| Feature | Description |
| :--- | :--- |
| **Origin** | Seed of *Plantago ovata* (Ispaghula/Isabgol) |
| **Drug Class** | Bulk-forming laxatives |
| **Key Component** | Hydrophilic mucilloid |
| **Primary Indication** | Constipation, notably spastic constipation |
| **Onset of Action** | 12 to 72 hours (1–3 days) |
| **Major Side Effect** | Bloating (due to colonic fermentation) |
| **Administration Note** | Must be taken with generous amounts of water |

#### Fun Mnemonic to Remember Psyllium
**"BULK"**
*   **B**loating is the most common side effect (from fermentation).
*   **U**nabsorbable fibre (retains water in the gut).
*   **L**owers stool viscosity to form a large, soft mass.
*   **K**eep hydrating! (Must be taken with 250 mL of water/juice).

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
