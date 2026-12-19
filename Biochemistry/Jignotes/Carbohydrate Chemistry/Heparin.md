---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 177
---

# Heparin

Heparin is a naturally occurring, highly sulfated, unbranched glycosaminoglycan (GAG) or mucopolysaccharide. It is physiologically vital for its anticoagulant properties and its ability to regulate lipid metabolism in the bloodstream. 

#### Chemical Structure and Composition
*   **Repeating Disaccharide Unit:** Composed of an amino sugar and a uronic acid.
    *   **Amino Sugar:** D-glucosamine. Most amino groups are N-sulfated (a few are N-acetylated). It also carries an O-sulfate group on carbon 6. 
    *   **Uronic Acid:** Predominantly L-iduronic acid (IdUA), with smaller amounts of D-glucuronic acid (GlcUA). 
*   **Epimerization:** Initially, the polymer is synthesized with D-glucuronic acid. However, a specific enzyme, 5'-epimerase, converts approximately 90% of the D-glucuronic acid residues into L-iduronic acid after the polysaccharide chain is formed.
*   **Glycosidic Linkages:** Unlike most other GAGs which contain $\beta$-linkages, heparin features **$\alpha$-glycosidic linkages** (specifically $\alpha$-1,4 linkages).
*   **Charge and Acidity:** It contains an average of 2.5 sulfate residues per disaccharide unit. The presence of dense N-sulfate and O-sulfate groups, alongside carboxylate groups, makes heparin the most highly negatively charged molecule in the human body.

> [!warning] Diagram Alert
> chemical structure of heparin showing the repeating disaccharide unit with alpha linkages and multiple sulfate groups

#### Synthesis and Cellular Localization
*   **Intracellular Location:** While almost all other GAGs are extracellular components of the [[Pathogenesis of Atherosclerosis|extracellular matrix]], heparin is unique because it is an strictly **intracellular component**.
*   **Storage:** It is synthesized and stored in the secretory granules of mast cells that line the walls of large arteries, particularly in the liver, [[Anantomical development of lungs|lungs]], and skin.
*   **Core Protein:** It exists as a proteoglycan in vivo. The core protein to which the heparin chains attach is unique, consisting exclusively of alternating [[serine]] and [[glycine]] residues.

#### Functions and Clinical Significance

**1. Anticoagulant Activity (In Vivo and In Vitro)**
*   **Mechanism:** Heparin acts as a powerful anticoagulant by binding to antithrombin III (a plasma serine protease inhibitor). 
*   This binding induces a rapid conformational change in antithrombin III, massively accelerating its ability to bind and inactivate several clotting factors in the coagulation cascade, most notably [[Coagulation Cascade)|Factor Xa]] and [[Direct Thrombin Inhibitors\|thrombin]] (Factor IIa).
*   *Clinical Use:* Widely used therapeutically to prevent intravascular coagulation in conditions like [[deep vein thrombosis]] and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]], and during procedures like hemodialysis and open-heart surgery.

**2. Lipid Clearing Agent (Clearing Factor)**
*   Heparin binds specifically to [[lipoprotein lipase]], an enzyme anchored to the capillary walls.
*   This binding causes the rapid release of lipoprotein lipase into the circulation.
*   The enzyme hydrolyzes the [[triacylglycerols]] present in [[chylomicrons]] and [[Very low density Lipoprotein|VLDL]] (very-low-density lipoproteins), clearing the milky, post-prandial turbidity of lipemic plasma.

#### Heparin Antagonist: Protamine
*   In the event of a heparin overdose or bleeding complications, protamine (or protamine sulfate) is administered as an antidote.
*   **Mechanism:** Protamine is a strongly cationic (basic) polypeptide. It forms a tight, irreversible ionic complex with the highly anionic (acidic) heparin, abruptly preventing heparin from interacting with antithrombin III.

#### Heparin vs. Heparan Sulfate
While chemically similar, these two molecules have distinct biochemical and physiological roles:

| Feature | Heparin | Heparan Sulfate |
| :--- | :--- | :--- |
| **Location** | Intracellular (granules of mast cells) | Extracellular (cell surfaces, basement membrane) |
| **Uronic Acid** | >90% L-iduronic acid | Predominantly D-glucuronic acid |
| **Sulfation** | Highly sulfated (dense N-sulfates & O-sulfates) | Less sulfated (fewer N-sulfates, more N-acetyl groups) |
| **Primary Function** | Systemic anticoagulant, lipid clearing | Cellular receptor, charge-selectivity in [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]] |

#### Memory Aid: Mnemonic
To easily recall the core characteristics of Heparin, use the mnemonic **HEPARIN**:
*   **H**ighly sulfated (most negatively charged GAG)
*   **E**xtracellular? No, *Intracellular* (mast cells)
*   **P**rotease inhibitor activator (binds antithrombin III)
*   **A**lpha-1,4 glycosidic linkages 
*   **R**eleases lipoprotein lipase (lipid clearing factor)
*   **I**duronic acid (predominant uronic acid)
*   **N**-sulfated glucosamine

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
