---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 878
---

# Triiodothyronine

### Characteristics and Overview

Triiodothyronine (T3) is the principal, biologically active [[Thyroid Hormones|thyroid hormone]] responsible for regulating the metabolic rate, growth, and development of the body. Although the thyroid gland secretes significantly more [[Thyroxine]] (T4), T3 is the primary effector at the cellular level.

*   **Potency:** T3 is approximately 3 to 4 times more potent than T4. It binds much more rapidly and avidly to the intracellular Thyroid hormone receptor.
*   **Half-Life:** T3 has a relatively short half-life of approximately 18 hours, compared to the 7-day half-life of T4. 
*   **Secretion Ratio:** Only about 7% to 10% of the total hormonal output directly secreted by the thyroid gland is T3, while about 90% is T4, and less than 1% is inactive [[Reverse triiodothyronine]] (rT3).

### Synthesis and Production

The production of T3 occurs via two primary distinct pathways: direct synthesis within the thyroid follicles and peripheral conversion from T4.

| Pathway | Mechanism | Enzyme Involved | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Direct Thyroid Synthesis** | Formed by the oxidative coupling of one Monoiodotyrosine (MIT) and one Diiodotyrosine (DIT) molecule on the [[Thyroglobulin]] scaffold. | [[Thyroid peroxidase]] | Released into the bloodstream after the proteolysis (digestion) of Thyroglobulin via endocytic vesicles and lysosomes. |
| **Peripheral Conversion** | T4 is converted into T3 by monodeiodination of the outer ring of the T4 molecule. | Deiodinases (Types D1 and D2) | Accounts for ~75% of the daily production of T3 in the body. Provides tissues with precise control over local active hormone levels. |

> [!warning] Diagram Alert
> Flowchart demonstrating the peripheral conversion of T4 to T3 by deiodinase enzymes, and the subsequent intracellular binding of T3 to the TR-RXR heterodimer on DNA

### Transport and Metabolism

Because thyroid hormones are lipophilic and sparingly soluble in aqueous fluids, they rely heavily on carrier proteins for transport through the systemic circulation. 
*   **Protein Binding:** More than 99.5% of circulating T3 is bound to plasma proteins. 
*   **Primary Transporters:** The major transport protein is [[Thyroxine-binding globulin]] (TBG), which binds about 70% of the hormone. Additional transporters include Transthyretin (TTR) (binding 10-15%) and [[Albumin]] (binding 15-20%).
*   **Biologic Activity:** Only the minute fraction of *free T3* (unbound) is metabolically active and capable of exerting negative feedback on the Hypothalamic-pituitary-thyroid axis.

### Mechanism of Action

T3 exerts its effects primarily by altering gene transcription within target cells.
1.  **Cellular Entry:** T3 enters the target cell membrane via carrier-mediated active transport.
2.  **Nuclear Binding:** Once inside the cytoplasm, T3 migrates to the nucleus and binds to the Thyroid hormone receptor (TR).
3.  **Dimerization:** The TR typically forms a heterodimer with the Retinoid X receptor (RXR).
4.  **Gene Transcription:** This TR-RXR complex binds to specific Thyroid hormone response elements (TRE) on the DNA, which activates (or represses) the transcription of large numbers of genes, leading to the synthesis of new structural proteins, enzymes, and transport proteins.

### Physiological Actions

The widespread functions of T3 touch nearly every organ system in the body, primarily aiming to increase baseline metabolism and ensure proper development.

#### Metabolism and Calorigenesis
*   **Basal Metabolic Rate:** Increases the [[Basal metabolic rate]] (BMR) by up to 60-100% above normal when present in extreme excess.
*   **Cellular Metabolism:** Increases oxygen consumption and heat production in almost all tissues (except adult brain, spleen, and testes).
*   **Substrate Turnover:** Promotes both carbohydrate and lipid metabolism. It stimulates [[Gluconeogenesis]], [[Glycogenolysis]], [[Lipolysis]], and protein turnover.

#### Cardiovascular System
*   **Hemodynamics:** Increases [[Cardiac output]], Heart rate, and Stroke volume.
*   **Vascular Resistance:** Promotes peripheral vasodilation, which lowers Systemic vascular resistance and widens pulse pressure.
*   **Receptor Upregulation:** Up-regulates beta-adrenergic receptors, making the heart more sensitive to circulating [[Catecholamines]].

#### Central Nervous System (CNS)
*   **Development:** Absolutely critical for normal brain development, myelination, and cell migration during fetal life and infancy; lack of T3 results in irreversible mental retardation ([[Cretinism]]).
*   **Adult Function:** Enhances general alertness, learning, and memory. Excess T3 causes irritability, restlessness, and anxiety. 

#### Growth and Musculoskeletal System
*   **Bone:** Essential for normal bone growth, promoting endochondral ossification, bone maturation, and the secretion of [[Growth hormone]].
*   **Skeletal Muscle:** Modulates muscle contractility. Excess T3 leads to muscle weakness (thyrotoxic myopathy) due to excessive protein catabolism.

***

**Mnemonic to remember T3 vs T4:**
**T3** is the **T**hree-iodine, **T**hrilling, **T**urbo hormone! 
*(It has **3** iodines, is **Thrilling** because it rapidly stimulates the CNS/Heart, and is **Turbo** because it is 3-4x more potent and acts much faster than T4).*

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
