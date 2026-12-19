---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 701
---

# Absorption of Water

### Overview of Gastrointestinal Water Balance
The gastrointestinal (GI) tract handles a massive volume of fluid daily, combining what we consume with what our own body secretes to aid digestion.

*   **Total Daily Input**: Approximately **9 Liters**.
    *   **Dietary Intake**: ~1.5 to 2.0 Liters.
    *   **Endogenous Secretions**: ~7.0 Liters (Salivary: 1.5L, Gastric: 2.5L, Biliary: 0.5L, Pancreatic: 1.5L, Intestinal: 1.0L).
*   **Total Daily Absorption**: Approximately **8.8 Liters**.
    *   **Jejunum**: ~5.5 Liters.
    *   **Ileum**: ~2.0 Liters.
    *   **Colon** (Large Intestine): ~1.3 Liters.
*   **Net Excretion**: Only about **200 mL** is lost in the feces under normal healthy conditions.

### Mechanism of Water Absorption
*   **Passive Osmosis**: Water absorption is entirely a passive process driven by **osmotic gradients**. Water moves freely into or out of the gastrointestinal lumen until the osmotic pressure of the intestinal contents equals that of the plasma (approx. **290 mOsm/kg H2O**).
*   **Solute-Coupled Transport**: The absorption of water is strictly dependent on the absorption of electrolytes and nutrients. The active transport of **[[sodium]] ($Na^+$)** is the primary driving force. As sodium, chloride, [[glucose]], and [[amino acids]] are absorbed across the intestinal epithelium into the interstitial fluid, the local osmolarity in the paracellular spaces increases, drawing water out of the lumen via osmosis.
*   **"Water Follows Sodium"**: This is the fundamental, golden rule of GI water absorption. 
*   **Osmotic Equilibration**: If a highly hypertonic meal is ingested, water initially shifts *from* the blood *into* the [[Parts of GI System|duodenum]] and upper jejunum until the chyme becomes isotonic. Subsequent absorption of solutes then draws the water back into the blood.

### Segmental Differences in Water Absorption
#### 1. Small Intestine
*   **Leaky Epithelium**: The small intestine has relatively "leaky" tight junctions, which allow for rapid, large-volume, isosmotic fluid shifts.
*   The **jejunum** is the major site of water absorption, accounting for over 60% of the total absorbed volume.
*   In the interdigestive period (between meals), fluid absorption can still occur via the coupled uptake of $Na^+$ and $Cl^-$ mediated by the **NHE-3** ($Na^+/H^+$ antiporter) and a $Cl^-/HCO_3^-$ antiporter in the apical membrane.

#### 2. Large Intestine (Colon)
*   **Tight Epithelium**: The colon has "tighter" tight junctions, preventing the back-diffusion of ions and allowing it to transport sodium against a much higher concentration gradient than the small intestine.
*   **Desiccation of Stool**: The colon absorbs about 90% of the fluid presented to it by the ileum (approx. 1.5 to 2.0 Liters/day enters the colon). This process is crucial for desiccating the stool and preventing excessive body water loss.
*   **Aldosterone Effect**: In the colon, sodium is absorbed via the **epithelial sodium channel (ENaC)**, which is stimulated by **[[aldosterone]]** to increase sodium and secondary water reclamation during states of dehydration or sodium depletion.

> [!warning] Diagram Alert
> Flowchart showing daily fluid volumes entering the GI tract from diet and specific endogenous secretions, and the corresponding volumes absorbed in the jejunum, ileum, and colon, ending with the final 200mL fecal excretion

### Clinical Significance
*   **Osmotic Diarrhea**: Occurs when unabsorbable, osmotically active solutes remain in the bowel lumen (e.g., [[lactose]] in lactase deficiency, or hypertonic laxatives). These solutes retain water in the lumen, preventing its absorption and causing diarrhea.
*   **Secretory Diarrhea**: Pathogens like *Vibrio cholerae* produce toxins (e.g., cholera toxin) that strongly stimulate apical chloride channels (like **CFTR**), causing massive secretion of chloride, sodium, and water into the lumen, easily overwhelming the colon's absorptive capacity.
*   **[[Oral Rehydration Therapy]] (ORT)**: Capitalizes on the **sodium-glucose cotransporter (SGLT-1)**. By providing an oral solution of glucose and sodium, the active cotransport of these molecules forcefully drives the osmotic absorption of water, effectively treating severe dehydration even while secretory diarrhea is ongoing.

### Mnemonic
To remember the relative water absorption volumes by GI segment from greatest to least:
**J**ust **I**nhale **C**ool **S**hakes
*   **J**ejunum (Most)
*   **I**leum
*   **C**olon
*   **S**tool (Least)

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
