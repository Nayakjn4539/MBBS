---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 702
---

# Absorption of Sodium

### Overview of Sodium Absorption
The absorption of sodium is a critical physiological process in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] that prevents the lethal depletion of body sodium reserves. Approximately 99.5% of intestinal sodium is absorbed daily. The absorption of sodium is intimately tied to the absorption of water, [[glucose]], [[amino acids]], and other vital nutrients. 

### Basic Mechanism of Transport (Basolateral Membrane)
The fundamental driving force for sodium absorption across the intestinal epithelium is active transport:
*   **Na+-K+ ATPase pump:** Located exclusively on the basolateral membrane of [[Absorption of Carbohydrates|enterocytes]].
*   **Action:** It actively extrudes 3 Na+ ions out of the cell into the paracellular space and brings 2 K+ ions inside, requiring [[Adenosine Triphosphate|ATP]].
*   **Result:** This dramatically lowers the intracellular sodium concentration (to around 50 mEq/L) compared to the intestinal lumen (around 142 mEq/L) and creates a negative intracellular electrical potential.
*   **Electrochemical Gradient:** This steep concentration and electrical gradient acts as a powerful "vacuum," dragging sodium from the lumen into the interior of the cell through the apical membrane.

> [!warning] Diagram Alert
> Flowchart demonstrating the creation of the electrochemical gradient by basolateral Na+-K+ ATPase and the subsequent movement of sodium and water across the enterocyte

### Apical Transporters (Lumen to Intracellular Space)
The mechanism by which sodium crosses the apical membrane differs depending on the region of the gut and the presence or absence of food. 

#### 1. Co-Transport with Nutrients (Postprandial Phase)
During and immediately after a meal, sodium absorption is heavily coupled to the absorption of organic solutes.
*   **Sodium-glucose co-transporter 1 (SGLT1):** Sodium binds to the carrier protein alongside glucose or [[galactose]]. The gradient of sodium pulls the sugar into the cell against its own gradient. 
*   **Sodium-amino acid co-transporters:** Specific carriers use the sodium gradient to pull various amino acids into the cell. 
*   *Location:* Predominantly in the small intestine ([[Parts of GI System|duodenum]] and jejunum).

#### 2. Electroneutral Transport (Between Meals)
When nutrients are absent from the lumen, sodium is still continuously absorbed to maintain fluid balance.
*   **Sodium/hydrogen exchanger (NHE):** Located in the apical membrane, it pulls sodium into the cell while secreting [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$) into the lumen. 
*   **Coupling:** This operates in tandem with a chloride/bicarbonate exchanger, leading to the net electroneutral absorption of NaCl and water. 
*   *Location:* Distal small intestine and colon.

#### 3. Electrogenic Transport
In the distal parts of the digestive tract, sodium is absorbed without being coupled to another solute.
*   **Epithelial sodium channels (ENaC):** Highly specific apical channels allow sodium to flow directly into the cell down its electrochemical gradient. Chloride ions passively follow through the tight junctions to maintain electrical neutrality. 
*   *Location:* Exclusively in the distal colon.

#### 4. Co-Transport with Short-chain fatty acids
*   **Sodium-monocarboxylate transporters (SMCTs):** In the colon, bacterial fermentation produces short-chain fatty acids (like acetate, propionate, and butyrate). These are co-transported with sodium into the colonocytes to be used as a primary energy source.

### Segmental Distribution of Sodium Absorption

| Segment | Primary Mechanisms of Sodium Entry | Hormonal / Neural Control |
| :--- | :--- | :--- |
| **Jejunum** | Co-transport with glucose (SGLT1) and amino acids; Na+/H+ exchange | Modulated by luminal nutrient load |
| **Ileum** | Coupled Na+/H+ exchange and Cl-/HCO3- exchange | Absorbs remaining meal components |
| **Proximal Colon** | Co-transport via SMCTs (with short-chain fatty acids) | Driven by bacterial fermentation products |
| **Distal Colon** | Electrogenic transport via ENaC | Upregulated by [[aldosterone]] |

### Applied Physiology

*   **[[Oral Rehydration Therapy]] (ORT):** Formulated utilizing the principle of the SGLT1 co-transporter. By giving a patient with severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] a solution containing both salt and glucose, the intestinal epithelium can optimally reabsorb sodium and water, bypassing secretory defects. 
*   **Aldosterone Effect:** During periods of sodium depletion or dehydration, the adrenal cortex secretes aldosterone. This hormone heavily upregulates the expression and activity of ENaC channels in the distal colon, allowing the body to scavenge and reclaim nearly all remaining sodium from the stool.
*   **Secretory Diarrhea:** In conditions like [[cholera]], immature epithelial cells in the [[Crypts of Lieberkühn]] actively secrete large volumes of sodium, chloride, and water into the lumen. If this rapid secretion overwhelms the reabsorptive capacity of the mature villous enterocytes, massive fluid loss and lethal hypovolemia can occur within hours.

> **Mnemonic for Sodium's Apical Entry mechanisms:** 
> **"Sodium Enters via C.H.A.G."**
> **C**hannels (Electrogenic ENaC in the colon)
> **H**ydrogen exchange (Electroneutral NHE)
> **A**mino acid co-transport
> **G**lucose co-transport (SGLT1)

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
