---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 852
---

# Sodium Potassium Tartarate

Based on the provided sources, there is no specific information regarding "Sodium Potassium Tartarate" (also known as Rochelle salt) in the context of drugs for constipation and diarrhoea. 

However, the sources do comprehensively cover the broader class of **osmotic and saline laxatives**, which is the pharmacological category to which this salt belongs. Below is a summary of this class based on the provided text:

### Osmotic and Saline Laxatives

**Mechanism of Action**
* Osmotic laxatives include non-absorbable salts and sugars such as magnesium sulfate, magnesium hydroxide, magnesium citrate, sodium phosphate, and lactulose. 
* Because these substances are poorly absorbed, they exert an osmotic effect that draws and retains water within the intestinal lumen. 
* The accumulated fluid increases the volume of the intestinal contents and distends the bowel wall, which in turn accelerates bowel motility and stimulates a bowel movement.

**Therapeutic Uses**
* **Constipation:** Osmotic laxatives are frequently recommended as first-line treatment strategies for patients with functional and chronic constipation, especially when bulk-forming agents are inadequate.
* **Bowel Preparation:** High dosages of osmotic/saline laxatives (such as sodium phosphate) are used for rapid cathartic effects to thoroughly cleanse the bowel prior to surgery or colonoscopy.
* **Drug Poisoning:** Saline purgatives (like magnesium sulfate or sodium sulfate) are sometimes administered orally along with adequate fluid intake to speed up the excretion of ingested poisons from the gut.

**Adverse Effects and Contraindications**
* **Electrolyte and Fluid Imbalance:** Chronic use or excessive purging can lead to severe loss of water and electrolytes. This can cause volume depletion, leading to secondary aldosteronism.
* **Specific Ion Toxicities:** Repeated use of sodium-containing enemas or laxatives can cause hypocalcemia, while hypotonic solutions can lead to hyponatremia. 
* **Cardiac Precautions:** Sodium salts should generally be avoided in cardiac patients due to the risk of fluid retention and cardiovascular strain. 

*(Note: The specific details regarding Sodium Potassium Tartarate are not from your sources and you may want to independently verify that information. Clinically, Sodium Potassium Tartarate functions identically to the other saline purgatives mentioned above by osmotically retaining water in the colon to produce a cathartic effect.)*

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
