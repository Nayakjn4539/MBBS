---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 854
---

# Thyroid-Stimulating Hormone

### Thyroid-Stimulating Hormone ([[Thyroid-Stimulating Hormone|TSH]])

**Thyroid-Stimulating Hormone** (also known as **Thyrotropin**) is a major polypeptide hormone that plays a critical role in controlling the growth, development, and secretory function of the [[thyroid gland]]. 

#### Source and Structure
*   **Source:** Secreted by [[thyrotropes]] (a type of basophil cell) located in the anterior pituitary gland ([[adenohypophysis]]). Thyrotropes make up approximately 5% of the total secretory cells in the anterior pituitary.
*   **Structure:** It is a glycoprotein hormone with a molecular weight of approximately 28,000. 
*   **Subunits:** It is composed of two distinct non-covalently linked subunits:
    *   **Alpha subunit (Î±):** Contains 96 amino acids. It is non-specific and structurally identical to the Î±-subunit found in [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (Luteinizing Hormone), [[Follicle-Stimulating Hormone]] (FSH), and [[Human Chorionic Gonadotropin]] (hCG).
    *   **Beta subunit (Î²):** Contains 110 amino acids. This subunit is unique to TSH and confers specific biological activity and receptor specificity. 

#### Mechanism of Action
*   **Receptor:** TSH binds to the TSH receptor, which is a G-protein-coupled receptor (GPCR) located on the basolateral membrane of thyroid follicular cells.
*   **Second Messengers:** 
    *   Binding primarily activates adenylyl cyclase via the Gs protein, leading to an increase in intracellular [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]).
    *   It also activates phospholipase C (PLC), increasing intracellular [[calcium]] and diacylglycerol (DAG).

#### Physiological Actions on the Thyroid Gland
TSH stimulates almost every aspect of thyroid gland function, anatomy, and metabolism. 

*Mnemonic to remember TSH actions: **T-S-H***
*   **T**raps iodide (Increases [[iodide trapping]] and pumping)
*   **S**ynthesizes hormones (Promotes organification and coupling)
*   **H**ypertrophies the gland (Increases follicle size and vascularity)

**Detailed Actions:**
1.  **Increased Iodide Trapping:** Upregulates the activity of the [[sodium-iodide symporter]] (NIS) on the basolateral membrane, increasing the active transport of iodide into the thyroid cell.
2.  **[[Thyroglobulin]] Synthesis:** Stimulates the transcription and translation of the thyroglobulin gene, leading to increased secretion of thyroglobulin into the colloid.
3.  **Hormone Synthesis:** Increases the activity of [[thyroid peroxidase]], promoting the oxidation of iodide to iodine, the iodination of [[tyrosine]] residues (organification), and the coupling reactions that form [[thyroxine]] (T4) and [[triiodothyronine]] (T3).
4.  **Hormone Secretion:** Stimulates the endocytosis (pinocytosis) of the colloid and the subsequent lysosomal proteolysis of thyroglobulin to release free T3 and T4 into the bloodstream.
5.  **Trophic Effects:** Promotes hypertrophy and hyperplasia of thyroid follicular cells (changing their shape from flattened to cuboidal/columnar) and increases the blood supply to the thyroid gland. 

#### Regulation of TSH Secretion
The secretion of TSH is strictly governed by the Hypothalamic-Pituitary-Thyroid Axis.

*   **Stimulation:** [[Thyrotropin-releasing hormone]] (TRH) is synthesized in the paraventricular nucleus of the [[Adrenal Gland\|hypothalamus]]. It is transported via the hypothalamo-hypophyseal portal vessels to the anterior pituitary, where it stimulates the synthesis and release of TSH.
*   **Negative Feedback Inhibition:** Elevated circulating levels of free T3 and T4 exert a strong negative feedback on both the anterior pituitary (repressing TSH synthesis) and the hypothalamus (decreasing TRH release). *Note: The pituitary gland expresses Type 2 deiodinase (D2), which converts circulating T4 into intracellular T3 to execute this negative feedback.*
*   **Other Inhibitory Factors:** High levels of [[somatostatin]], [[Dopamine Precursor - Levodopa|dopamine]], and [[glucocorticoids]], as well as severe stress, can inhibit TSH secretion.

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamic-Pituitary-Thyroid axis, depicting TRH stimulating the anterior pituitary to release TSH, which stimulates the thyroid gland to release T3 and T4. Include inhibitory negative feedback arrows from T3/T4 back to the anterior pituitary and hypothalamus.

#### Applied Physiology & Clinical Significance

**1. Diagnostic Use of Serum TSH**
Because of the highly sensitive negative feedback loop, serum TSH is the single most reliable first-line screening test for evaluating thyroid function. 

| Thyroid Condition | Free T3 / T4 Levels | Serum TSH Level | Pathophysiological Reason |
| :--- | :--- | :--- | :--- |
| **Primary[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]]** | High | Low | Excess T3/T4 suppresses anterior pituitary TSH release |
| **Primary[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]** | Low | High | Lack of T3/T4 removes negative feedback; pituitary overproduces TSH |
| **Secondary Hypothyroidism** | Low | Low | Primary defect is in the pituitary gland (inability to produce TSH) |
| **Secondary Hyperthyroidism** | High | High | TSH-secreting pituitary tumor directly driving the thyroid gland |

**2. [[Graves Disease|Graves' Disease]] (Toxic Goiter)**
*   An autoimmune disorder where the body produces thyroid-stimulating immunoglobulins (TSI) or Long-Acting Thyroid Stimulator (LATS).
*   These autoantibodies structurally mimic TSH and continuously bind to and activate the TSH receptor.
*   **Result:** The thyroid gland becomes hyperactive and hypertrophied, producing massive amounts of T3 and T4. The actual endogenous TSH levels drop to near zero due to intense negative feedback.

**3. [[Goiter]]**
*   Chronically elevated levels of TSH (e.g., secondary to dietary iodine deficiency leading to low T3/T4) cause constant trophic stimulation of the thyroid gland.
*   **Result:** Massive enlargement of the thyroid gland, clinically termed an endemic goiter. 

**4. Measurement & Recombinant Use**
*   Recombinant human TSH can be administered clinically in patients with thyroid cancer after thyroidectomy. It stimulates any remaining thyroid tissue or metastatic thyroid cancer cells to take up radioactive iodine for imaging or ablation.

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
