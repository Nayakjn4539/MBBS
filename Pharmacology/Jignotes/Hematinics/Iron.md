---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 658
---

# Iron

### Iron Distribution in the Body
Total body iron in an adult male is approximately 4 grams. This amount is compartmentalized into essential functioning components and storage forms.

| Compartment | Tissue/Location | Iron Content (mg) |
| :--- | :--- | :--- |
| **[[Hemoglobin]]** | [[Red Cells\|Erythrocytes]] | ~2600 (approx. 65%) |
| **[[Myoglobin]] and [[Enzyme\|Enzymes]]** | Muscle, Liver, and other tissues | ~425 (Myoglobin: 400 mg; Enzymes: 25 mg) |
| **Storage (Ferritin & Hemosiderin)** | Liver, [[Spleen]], Bone marrow | ~758 (Liver: 410 mg; Spleen: 48 mg; Bone marrow: 300 mg) |
| **[[Iron\|Transferrin]]** | [[Plasma]] and [[Extracellular fluid]] | ~8 |

### Absorption of Iron
Dietary iron primarily exists in the ferric form (Fe3+). 

*   **Site of Absorption:** Maximum absorption occurs in the [[Parts of GI System|duodenum]] and upper jejunum.
*   **Reduction Step:** Acidic conditions in the stomach help reduce ferric iron (Fe3+) to the more soluble [[Iron|ferrous iron]] (Fe2+) form for absorption.
*   **Mucosal Block / Ferritin Curtain:** The [[intestinal mucosa]] regulates iron absorption based on body stores. Once inside the intestinal mucosal cells, ferrous iron can either be transported into the plasma or oxidized back to ferric iron to combine with the protein apoferritin and form ferritin. The iron trapped as ferritin in these cells is eventually lost when the mucosal cells shed (every 2-4 days), acting as a physiological barrier to excess absorption known as the ferritin curtain.

> [!warning] Diagram Alert
> flowchart showing dietary ferric iron reduced to ferrous iron in the stomach, entering the duodenal mucosal cell, and either combining with apoferritin to form ferritin or entering the plasma to bind with transferrin

#### Factors Affecting Iron Absorption
*   **Enhancers:** 
    *   Ascorbic acid ([[Vitamin C]]) promotes the reduction of Fe3+ to Fe2+ and increases absorption by at least 30%.
    *   Meat promotes hydrochloric acid secretion and provides readily absorbable heme iron.
    *   *Mnemonic for Enhancers:* **MAC** (**M**eat, **A**cidic conditions, **C** [Vitamin C]).
*   **Inhibitors:** 
    *   Substances that form insoluble complexes with iron impede its absorption. These include phosphates (e.g., egg yolk), oxalates, phytates (in maize and wheat), [[milk]], antacids, and [[tetracyclines]].
    *   *Mnemonic for Inhibitors:* **MAP PT** (**M**ilk, **A**ntacids, **P**hosphates, **P**hytates, **T**etracyclines).

### Transport of Iron
*   It is carried in the plasma strictly bound to transferrin, a beta-globulin transport protein.
*   Each transferrin molecule has two binding sites for ferric iron.
*   Under normal physiological conditions, these binding sites are approximately 30% saturated.
*   The total plasma iron pool is around 3 to 4 mg, but the daily turnover is very high (about 30 mg).

### Utilization and Metabolism
*   Most of the iron leaving the plasma each day is directed toward the bone marrow for hemoglobin synthesis by erythroblasts (red cell precursors).
*   These erythroblasts possess transferrin receptors on their cell surfaces. They bind the iron-loaded transferrin, extract the iron, and then release the empty transferrin back into circulation.
*   The largest source of iron entering the plasma comes from the recycling of old erythrocytes. Mononuclear phagocytes (macrophages) degrade time-expired red blood cells and release the salvaged iron back into the plasma.
*   The hepatic protein hepcidin serves as the master regulator of iron homeostasis, modulating its absorption and release from macrophages.

### Storage of Iron
Iron not immediately utilized is sent to storage depots, predominantly in the reticuloendothelial system (macrophages of the liver, spleen, and bone marrow) and in [[Bilirubin Metabolism|hepatocytes]]. 

It is stored in two forms:
1.  **Ferritin**: The primary, soluble storage form. It is formed when ferrous iron is taken up by the protein shell apoferritin, oxidized, and deposited as ferric iron in the core. A single ferritin molecule can store up to 4500 iron atoms. It provides readily available iron when needed.
2.  **Hemosiderin**: An insoluble, degraded form of ferritin where the iron cores of multiple ferritin molecules have aggregated.

### Excretion and Loss
*   The human body has no active physiological mechanism for excreting excess iron.
*   Iron balance is primarily maintained by tightly controlling [[Phosphorus#Intestinal Absorption|intestinal absorption]].
*   A small amount of iron (approximately 1 mg/day in normal adult men) is lost passively through the shedding of intestinal mucosal cells (which contain ferritin), in [[bile]], [[sweat]], and urine, and via desquamated skin.
*   In menstruating women, iron loss is higher (average loss is an additional 0.5 to 2 mg/day) due to blood loss. 
*   Pregnancy and lactation impose an even greater requirement for iron due to increased physiological demands.
*   Because each milliliter of [[blood]] contains approximately 0.6 mg of iron, even minor chronic bleeding can substantially increase the body's iron requirements.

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
