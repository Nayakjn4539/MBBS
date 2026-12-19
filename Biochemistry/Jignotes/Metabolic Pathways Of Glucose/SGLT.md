---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 288
---

# SGLT

### Overview of Sodium-Dependent Glucose Transporters (SGLT)

Sodium-Dependent Glucose Transporters (SGLTs) are a family of transmembrane proteins that mediate the intracellular uptake of [[glucose]] and [[galactose]] against their concentration gradients. This process relies on [[secondary active transport]], heavily utilizing the electrochemical gradient of [[sodium]] established by the [[sodium-potassium pump]] (Na+/K+ ATPase).

> [!warning] Diagram Alert
> diagram showing SGLT cotransporting sodium and glucose at the apical membrane of an enterocyte with the sodium-potassium pump at the basolateral membrane

### Mechanism of Action

The transport of [[monosaccharides]] by SGLT is tightly coupled with sodium ions. The sequence of events is as follows:
1. **Binding:** Sodium binds to an extracellular cavity of the transporter protein, which induces a conformational change.
2. **Increased Affinity:** This structural alteration significantly increases the affinity of the transporter for glucose.
3. **Ternary Complex Formation:** Glucose binds to the transporter, forming a ternary complex containing the carrier protein, sodium, and glucose.
4. **Intracellular Release:** A second conformational shift exposes the binding sites to the intracellular environment. Due to the low intracellular concentration of sodium (maintained by the basolateral Na+/K+ ATPase), sodium dissociates from the transporter.
5. **Glucose Release:** The dissociation of sodium reduces the transporter's affinity for glucose, releasing the monosaccharide into the [[cytoplasm]].

**Key Characteristics of SGLT Transport:**
*   **Energetics:** Utilizes secondary active transport. The energy is indirectly supplied by [[Adenosine Triphosphate|ATP]] consumed by the sodium-potassium pump to maintain a low intracellular sodium concentration.
*   **Directionality:** Transport is strictly **unidirectional** (from the lumen into the cell).
*   **Gradientality:** Moves glucose *against* its concentration gradient, while sodium moves *down* its concentration gradient.

### Types of SGLT and Tissue Distribution

While there are multiple members of the SGLT gene family, SGLT-1 and SGLT-2 are the most clinically significant in human [[Cellular Metabolism|metabolism]].

| Feature | [[SGLT\|SGLT-1]] | SGLT-2 |
| :--- | :--- | :--- |
| **Primary Location** | [[Parts of GI System\|Small intestine]] (luminal side), renal tubules | Renal tubules (primarily the [[proximal convoluted tubule]]) |
| **Substrates Absorbed** | Glucose and Galactose | Glucose |
| **Affinity and Capacity** | High affinity, low capacity | Low affinity, high capacity |
| **Associated Gene** | SLC5A1 | SLC5A2 |
| **Clinical Defect** | Glucose-galactose malabsorption | Congenital renal glycosuria |

> **Mnemonic for Location:**
> Remember **"1"** intestine has SGLT-**1** and **"2"** kidneys have SGLT-**2** (though SGLT-1 is also minimally present in the kidneys, SGLT-2 is strictly renal).

### Clinical Applications and Correlates

#### 1. [[Oral Rehydration Therapy]] (ORT)
In conditions causing severe [[Epidemiology & control of acute diarrheal disease\|diarrhea]] (such as [[cholera]]), patients lose massive amounts of fluid and electrolytes. [[Common homemade oral rehydration solution|Oral rehydration solution]] (ORS) is formulated with both glucose and sodium. The presence of both solutes ensures the optimal functioning of SGLT-1 in the intestinal epithelium. Transporting sodium and glucose together drives the osmotic absorption of water into the [[Absorption of Carbohydrates\|enterocytes]], rapidly replenishing intravascular volume.

#### 2. [[Type 2 Diabetes Mellitus]] and SGLT-2 Inhibitors
In patients with [[Diabetes Mellitus]], chronic hyperglycemia occurs. Normally, the kidneys reabsorb all filtered glucose up to the [[renal threshold]] (~180 mg/dL). SGLT-2 inhibitors (known as gliflozins) are a class of oral hypoglycemic agents that block SGLT-2 in the proximal renal tubule. This prevents renal reabsorption of glucose, promoting [[glycosuria]] and effectively lowering blood glucose levels.

#### 3. Glucose-Galactose Malabsorption
A rare inherited metabolic disorder caused by a mutation in the SLC5A1 gene. Patients present with severe, life-threatening osmotic diarrhea and dehydration shortly after birth upon consuming [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]] or formulas containing [[lactose]] (which breaks down into glucose and galactose). Treatment involves a strict diet devoid of glucose, galactose, and lactose, utilizing [[fructose]] as the primary [[Carbohydrates|carbohydrate]] source instead.

#### 4. Familial Renal Glycosuria
A benign inherited condition due to a mutation in the SLC5A2 gene affecting SGLT-2. Patients present with isolated glycosuria despite having normal [[Blood glucose homeostasis|blood glucose levels]] and a normal glucose tolerance test. Because the condition is benign and asymptomatic, it typically requires no treatment.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
