---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 826
---

# Bulk Forming Agents

### Overview and Mechanism of Action
Bulk forming agents, also known as **bulk laxatives**, are first-line pharmacological options for the management of [[constipation]].
*   **Composition:** They primarily consist of indigestible **vegetable fibre** and **hydrophilic colloids**. 
*   **Mechanism:** These agents absorb water in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], which adds to the bulk of the intestinal contents. This increases the volume and lowers the viscosity of the contents, resulting in the formation of a large, soft, semisolid to solid stool. The increased bulk distends the bowel wall, stimulating normal [[peristalsis]].
*   **Onset of Action:** They are not immediate-acting; they typically require **1 to 3 days** to exert their clinical effect.

### Examples of Bulk Forming Agents
*   **[[Bulk Forming Agents|Dietary fibre]]:** Consists of cell walls and unabsorbable parts of fruits and vegetables.
*   **Bran:** The residue left when flour is made from cereals. It contains 40% fibre but is highly unpalatable. It requires consumption in large quantities and is prone to causing flatulence.
*   **Ispaghula (Psyllium husk):** A very common soluble fibre widely used for various types of constipation.
*   **[[Psyllium]]**
*   **Methylcellulose**
*   **Sodium carboxymethylcellulose**

*Mnemonic to remember common bulk forming agents:* **"Please Bring More Cabbage"**
*   **P** = Psyllium / Ispaghula
*   **B** = Bran
*   **M** = Methylcellulose
*   **C** = Carboxymethylcellulose

### Clinical Indications
Adding fibre to the diet or prescribing bulk laxatives is considered a safe and natural way of treating constipation, particularly in individuals on a low-fibre diet. Specific indications include:
*   **[[Irritable Bowel Syndrome]] (IBS):** Long-term administration of bulk laxatives or a fibre-rich diet can overcome prominent symptoms of IBS (both constipation and [[diarrhoea]]) because the added bulk reduces pressure development within the intestines.
*   **Spastic constipation (Irritable bowel):** Characterized by hard, rounded, stone-like stools that are difficult to pass. **Ispaghula** or other soluble fibres taken over weeks to months are the first choice. *(Note: [[Stimulant purgatives]] are contraindicated here)*.
*   **Atonic constipation (Sluggish bowel):** Often seen due to advanced age, debility, or laxative abuse. If non-drug measures (plenty of fluids, exercise, regular bowel habits) fail, bulk forming agents can be prescribed.
*   **Bedridden patients:** Patients immobilized due to [[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], fractures, or postoperative states are prone to sluggish bowel movements. Bulk forming agents are given on a regular schedule to *prevent* constipation in these individuals.

### Adverse Effects and Precautions
While generally safe, patients must be educated on proper administration to avoid complications:
*   **Fluid requirement:** **Adequate water intake** must be strictly emphasized with all bulk laxatives to prevent [[Intestinal Obstruction in neonate|intestinal obstruction]] or faecal impaction.
*   **Gastrointestinal effects:** Can cause flatulence and bloating, especially agents like bran.
*   **Allergic reactions:** All bulk laxatives possess the potential to cause allergy.
*   **[[Drug interactions]]:** Bulk laxatives may interfere with the absorption of other concomitantly administered drugs.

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
