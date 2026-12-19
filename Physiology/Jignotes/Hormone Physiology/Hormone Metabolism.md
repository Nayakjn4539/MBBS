---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 812
---

# Hormone Metabolism

### Overview of Hormone Metabolism

Hormone metabolism refers to the physiological processes involved in the degradation, inactivation, and disposal of hormones from the body. The concentration of a circulating hormone is determined not only by its rate of secretion but also by its metabolic clearance rate. The time required to reduce the hormone's blood concentration by half is defined as its half-life. 

Hormones are cleared from the plasma via four major mechanisms:
1. **Metabolic destruction** by the tissues (primarily the liver and kidneys).
2. **Tissue binding** at the target cells (often followed by internalization).
3. **Excretion by the liver** into the [[bile]] (and subsequently feces).
4. **Excretion by the kidneys** into the urine.

> [!warning] Diagram Alert
> flowchart showing the pathways of hormone clearance from the blood including tissue degradation, target cell binding, hepatic biliary excretion, and renal urinary excretion

### Role of Plasma Binding Proteins in Metabolism

The circulating form of a hormone directly dictates its susceptibility to metabolic degradation and clearance:
* **Unbound (Free) Hormones**: [[Peptide hormones]] and [[catecholamines]] circulate freely in the plasma. Because they are water-soluble and not protected by carrier proteins, they are rapidly degraded by enzymes in the blood and tissues or quickly excreted by the kidneys. Thus, they have a very short half-life (often minutes).
* **Bound Hormones**: [[Steroid hormones]] and [[thyroid hormones]] are highly lipid-soluble and circulate primarily bound to specific [[plasma proteins]] (e.g., [[thyroxine-binding globulin]], corticosteroid-binding globulin). These proteins act as a reservoir and protect the hormones from rapid renal filtration and hepatic degradation, granting them a significantly longer half-life (hours to days). Only the small fraction of "free" hormone is biologically active and susceptible to immediate metabolism.

### Mechanisms of Metabolism by Hormone Class

#### 1. Steroid Hormones
Steroid hormones (such as [[cortisol]], [[aldosterone]], [[estrogen]], and [[testosterone]]) are primarily metabolized and inactivated in the liver. 
* **Reduction and Conjugation**: The lipid-soluble steroids undergo reduction of their double bonds. They are subsequently conjugated to [[glucuronic acid]] (forming glucuronides) or sulfates. 
* **Solubilization**: This conjugation process renders the inactive steroid metabolites highly water-soluble.
* **Excretion Routes**: 
  * Approximately **75%** of these soluble conjugates enter the circulation, avoid protein binding, are filtered by the glomerulus, and are excreted in the urine. 
  * Approximately **25%** are excreted by the liver directly into the bile and leave the body via the feces.
* **Clinical Example**: Cortisol is acted upon by the enzyme 11beta-hydroxysteroid dehydrogenase, converting it into inactive cortisone. It is further reduced and conjugated in the liver to form tetrahydrocortisol glucuronide, which is excreted in the urine. Liver diseases (e.g., cirrhosis) markedly depress the rate of inactivation, while kidney diseases reduce the excretion of these conjugates.

#### 2. Catecholamines
Catecholamines ([[epinephrine]], [[norepinephrine]], and [[Dopamine Precursor - Levodopa|dopamine]]) have an extremely short half-life and are rapidly degraded by two key enzymes present in the liver, kidneys, and synaptic clefts:
* **Monoamine oxidase (MAO)**: Responsible for oxidative deamination.
* **Catechol-O-methyltransferase (COMT)**: Responsible for methylation.
* **Metabolites**: The degradation of catecholamines yields specific end-products. About 50% appear in the urine as metanephrines and normetanephrines, and 35% are excreted as Vanillylmandelic acid (VMA). The measurement of urinary VMA and metanephrines is a critical diagnostic tool for detecting a[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]] (a catecholamine-secreting tumor of the [[adrenal medulla]]).

#### 3. Peptide and Protein Hormones
Peptide hormones (e.g., [[insulin]], [[glucagon]], [[growth hormone]]) are generally degraded by specific peptidases and proteases found in the blood, extracellular fluid, and target tissues. 
* **Receptor-Mediated Endocytosis**: Many peptide hormones bind to their specific membrane receptors and the entire hormone-receptor complex is internalized by the target cell via endocytosis. 
* **Lysosomal Degradation**: Once inside, the complex fuses with a lysosome, where lysosomal enzymes degrade the hormone into inactive amino acid fragments, and the receptor is often recycled back to the cell membrane.

#### 4. Thyroid Hormones
Thyroid hormones are metabolized slowly due to extensive plasma protein binding. 
* **Deiodination**: The primary metabolic pathway involves the stepwise removal of iodine atoms by deiodinase enzymes. [[Thyroxine]] (T4) is deiodinated in peripheral tissues (especially the liver and kidneys) to form the more biologically active [[Triiodothyronine]] (T3) or the inactive reverse T3 (rT3). 
* **Hepatic Processing**: Ultimately, thyroid hormones undergo hepatic conjugation (similar to steroid hormones) to form glucuronides and sulfates, which are excreted in the bile.

### Summary of Hormone Metabolism and Excretion

| Hormone Class | Primary Site(s) of Metabolism | Key Enzymes Involved | Major End-Products / Excretion Route |
| :--- | :--- | :--- | :--- |
| **Steroid hormones** | Liver | Reductases, Transferases (Conjugation) | Glucuronides, Sulfates / Urine (75%), Bile (25%) |
| **Catecholamines** | Liver, Kidneys, Synapses | Monoamine oxidase (MAO), Catechol-O-methyltransferase (COMT) | Vanillylmandelic acid (VMA), Metanephrines / Urine |
| **Peptide hormones** | Target tissues, Blood | Blood and tissue peptidases, Lysosomal enzymes | Amino acids / Target cell degradation, Urine |
| **Thyroid hormones** | Liver, Kidneys, Target tissues | Tissue deiodinase | Inactive deiodinated forms, Glucuronides / Bile |

> **Mnemonic for Routes of Clearance:**
> **M.E.L.T.** your hormones away!
> **M**etabolism by enzymes (Liver/Blood)
> **E**xcretion (Kidneys/Urine)
> **L**iver/Biliary Excretion (Feces)
> **T**issue binding and cellular internalization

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
