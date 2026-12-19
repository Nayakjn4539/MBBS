---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 848
---

# Magnesium Sulfate as osmotic Purgatives

### Overview of [[Magnesium Sulfate]] as an Osmotic Purgative

Magnesium sulfate, commonly known as Epsom salt, is a potent osmotic laxative or saline purgative. When administered orally, it produces a rapid and watery evacuation of the bowel, typically within 1 to 3 hours. 

### Mechanism of Action

*   **Osmotic Effect:** As a nonabsorbable salt, it remains in the intestinal lumen and retains water by osmosis. This increases the volume of intestinal contents, which distends the bowel and mechanically stimulates [[peristalsis]].
*   **Release of [[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Magnesium salts stimulate the release of cholecystokinin, a hormone that further promotes intraluminal fluid and electrolyte accumulation, and enhances intestinal motility. 

> [!warning] Diagram Alert
> Flowchart showing the mechanism of osmotic purgatives: Ingestion of nonabsorbable salts -> Osmotic water retention in lumen -> Bowel distension -> Stimulation of peristalsis -> Defecation

### Therapeutic Indications

Due to its rapid action, it is not used for the routine treatment of chronic constipation. Its main indications include:

*   **Bowel Preparation:** To empty the bowel prior to gastrointestinal surgery, colonoscopy, or radiological examination.
*   **Acute Poisoning:** To flush out unabsorbed poisons or drugs from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], such as in [[food poisoning]] or drug overdose.
*   **Post-Anthelmintic Therapy:** Used as an after-purge following the administration of specific anthelmintic drugs (e.g., for tapeworm infestation) to expel the dead or paralyzed worms.

### Administration and Dosage

*   **Dose:** Typically 20–30 grams given orally.
*   **Timing:** Usually administered early in the morning on an empty stomach.
*   **Method:** Must be taken with plenty of water. It is extremely bitter, so it is often given with fruit juice to mask the unpleasant taste.

### Adverse Effects

*   **Gastrointestinal:** Abdominal cramps, watery stools, and subsequent after-constipation.
*   **Systemic Toxicity ([[Hypermagnesemia]]):** Although poorly absorbed, a small amount of [[magnesium]] can enter the systemic circulation. In normal individuals, this is readily excreted, but if it accumulates, it can cause severe systemic effects. Toxicity manifestations include CNS depression, cardiac depression or heart block, and neuromuscular blockade. 

### Contraindications and Precautions

*   **[[Acute renal failure|Renal failure]]:** Contraindicated in patients with poor renal function due to the high risk of systemic magnesium toxicity (hypermagnesemia) leading to further renal damage.
*   **Young children:** Should be avoided as they are highly susceptible to fluid and electrolyte imbalances and systemic toxicity.

### Mnemonic

To remember the primary uses of Magnesium Sulfate as a purgative, remember **"WASH"**:
*   **W** - **W**orm expulsion (after-purge for tapeworms)
*   **A** - **A**cute poisoning (flushing out toxins)
*   **S** - **S**urgery/Scope preparation (colonoscopy)
*   **H** - **H**ydration required (needs to be taken with plenty of water to prevent dehydration)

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
