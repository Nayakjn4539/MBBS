---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 514
---
# Thyroxine

### Synthesis of Thyroid Hormones

Thyroxine (T4) and [[Triiodothyronine]] (T3) are the major [[thyroid hormones]] synthesized from the aromatic amino acid [[Tyrosine]]. The synthesis and secretion take place within the [[thyroid gland]] and involve a large, iodinated glycoprotein known as [[Thyroglobulin]]. 

The biochemical steps of synthesis include:
*   **Uptake of Iodine:** The thyroid gland actively concentrates [[iodine]] from the blood. This step is stimulated by Thyroid Stimulating Hormone (TSH) and competitively inhibited by thiocyanate and perchlorate.
*   **Organification (Iodination):** Tyrosine residues within Thyroglobulin are iodinated to form Monoiodotyrosine (MIT) and Diiodotyrosine (DIT).
*   **Coupling Reactions:** 
    *   Coupling of two Diiodotyrosine (DIT) molecules yields Thyroxine (T4).
    *   Coupling of one Monoiodotyrosine (MIT) and one Diiodotyrosine (DIT) yields Triiodothyronine (T3).
*   **Proteolysis and Secretion:** The secretion of T3 and T4 into the bloodstream requires the endocytosis of Thyroglobulin by follicular epithelial cells, followed by proteolysis catalyzed by [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]]. Free iodine from uncoupled MIT and DIT is recycled by deiodinase enzymes.

*Mnemonic for Coupling:*
*   **1 + 2 = 3** (1 MIT + 1 DIT = T3)
*   **2 + 2 = 4** (1 DIT + 1 DIT = T4)

> [!warning] Diagram Alert
> Flowchart of Thyroid Hormone Synthesis demonstrating Iodine uptake, incorporation into Thyroglobulin, iodination to MIT and DIT, coupling reactions, and proteolytic release of T3 and T4

### Transport and Peripheral Metabolism

Once released into the circulation, thyroid hormones are highly bound to specific plasma proteins. 

*   **Transport Proteins:** Most circulating T3 and T4 are bound to [[Thyroxine-binding globulin]] (TBG), Thyroxine-binding pre-albumin (TBPA), and [[Albumin|Serum albumin]]. TBG has the highest relative binding affinity for T4.
*   **Peripheral Activation:** Thyroxine (T4) acts largely as a prohormone and has a longer half-life of 4–7 days. It is deiodinated in peripheral tissues to the biologically more active Triiodothyronine (T3), which has a half-life of roughly 1 day.
*   **Enzyme Cofactor:** The peripheral conversion of T4 to T3 is catalyzed by Deiodinase, which is a unique [[selenium]]-containing enzyme. 

### Catabolism and Excretion

The breakdown and clearance of thyroid hormones involve conjugation and deamination pathways:
*   **Conjugation:** T3 and T4 are conjugated with [[glucuronic acid]] or sulfate in the liver to increase solubility. These conjugated metabolites are primarily excreted through the [[bile]], and to a lesser extent, the urine.
*   **Deamination:** Deamination of T4 produces Tetraiodothyroacetic acid (Tetrac), while deamination of T3 yields Triiodothyroacetic acid (Triac). Both metabolites possess only a fraction of the biologic activity of their parent compounds. 

### Metabolic Functions of Thyroid Hormones

Thyroid hormones profoundly influence the overall metabolic machinery of the body:
*   **Calorigenic Effect:** They significantly increase the [[Basal Metabolic Rate]] (BMR) and cellular metabolism, inducing thermogenesis. 
*   **Protein Metabolism:** At physiological doses, they stimulate RNA synthesis and promote protein anabolism, which is essential for normal growth and development. However, at pathologically high concentrations, they induce protein catabolism, leading to negative nitrogen balance, muscle weakness, and weight loss.
*   **Carbohydrate & Lipid Metabolism:** They increase [[gluconeogenesis]], carbohydrate oxidation, and the mobilization of [[fatty acids]].

### Clinical Correlates & Disorders

| Disorder/Entity | Pathophysiology & Features | Laboratory Findings |
| :--- | :--- | :--- |
| *[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]]** | Overproduction of thyroid hormones often due to [[Graves Disease\|Graves' Disease]] (autoimmune), toxic multinodular [[goiter]], or toxic adenoma. Presents with weight loss, tachycardia, fine tremors, heat intolerance, sweating, diarrhea, and exophthalmos. | Elevated Free T4 and T3; Decreased Thyroid Stimulating Hormone (TSH). |
| *[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]** | Insufficient production due to [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]], iodine deficiency, or prior thyroidectomy/radiation. Presents with fatigue, cold intolerance, constipation, diminished reflexes, dry skin, and [[myxedema]]. | Decreased Free T4; Elevated Thyroid Stimulating Hormone (TSH) (in primary hypothyroidism). |
| **[[Iodine#Goitrogens\|Goitrogens]]** | Dietary or pharmacological compounds that decrease the utilization of iodine, leading to compensatory goiter. Examples include Thiocyanates (found in cabbages, tapioca) and Thiourea (mustard seeds). | Variable; can cause secondary Hypothyroidism due to blocked hormone synthesis. |
| **Thiouracil** | An antithyroid drug used in the treatment of Hyperthyroidism. It directly inhibits the organic binding of iodide required for the formation of iodothyronines. | Therapeutic lowering of elevated T3/T4. |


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
