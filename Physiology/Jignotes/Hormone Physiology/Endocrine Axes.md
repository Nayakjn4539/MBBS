---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 815
---

# Endocrine Axes

### Structure of an Endocrine Axis

The endocrine system is predominantly organized into highly regulated pathways known as **endocrine axes**. These axes operate in a classic **three-tiered configuration** that facilitates the amplification of endocrine signals and allows for precise regulatory control over physiological functions.

1. **First Tier (Hypothalamus)**: Contains neuroendocrine neurons that secrete **releasing hormones** (and occasionally **inhibiting hormones**).
2. **Second Tier (Anterior Pituitary Gland)**: Responds to hypothalamic signals by producing and secreting **tropic hormones** into the systemic circulation.
3. **Third Tier (Peripheral Endocrine Gland)**: Stimulated by pituitary tropic hormones to produce **peripheral hormones** which travel to target tissues to exert broad, **pleiotropic actions** on cellular metabolism, growth, and reproduction.

> [!warning] Diagram Alert
> Three-tiered configuration of a generic endocrine axis showing the hypothalamus, anterior pituitary, and peripheral gland with negative feedback loops

### The Major Endocrine Axes

The communication between the hypothalamus, [[pituitary gland]], and downstream organs creates several distinct axes, primarily controlling metabolic and reproductive homeostasis.

| Endocrine Axis | Hypothalamic Hormone (Tier 1) | Pituitary Tropic Hormone (Tier 2) | Peripheral Gland (Tier 3) | Peripheral Hormone |
| :--- | :--- | :--- | :--- | :--- |
| **Hypothalamic-Pituitary-Adrenal axis (HPA)** | [[Corticotropin-releasing hormone]] (CRH) | [[Adrenocorticotropic hormone]] (ACTH) | [[Adrenal cortex]] | [[Cortisol]], [[Adrenal Hormones#Adrenal Androgens\|Adrenal androgens]] |
| **Hypothalamic-Pituitary-Thyroid axis (HPT)** | [[Thyrotropin-releasing hormone]] (TRH) | [[Thyroid-stimulating hormone]] (TSH) | [[Thyroid gland]] | [[Thyroid hormones]] (T3 and T4) |
| **Hypothalamic-Pituitary-Gonadal axis (HPG)** | [[Gonadotropin-releasing hormone]] (GnRH) | [[Luteinizing hormone]] (LH) & [[Follicle-stimulating hormone]] (FSH) | Gonads (Testes / Ovaries) | [[Testosterone]], [[Estrogen]], [[Progesterone]] |
| **Growth Hormone axis** | [[Growth hormone-releasing hormone]] (GHRH) (+) / [[Somatostatin]] (-) | [[Growth hormone]] (GH) | Liver and other tissues | Insulin-like growth factor-1 (IGF-1) |

*Note: The Prolactin axis operates slightly differently as it is under tonic inhibition by [[Dopamine Precursor - Levodopa|dopamine]] (Prolactin-inhibiting hormone) from the hypothalamus and acts directly on the mammary glands rather than stimulating a third-tier endocrine gland.*

### Feedback Regulation of Endocrine Axes

The stability of an endocrine axis relies heavily on **feedback control mechanisms**, ensuring that hormone levels remain within a strict physiological set-point. 

*   **Negative Feedback Loop**: This is the primary regulatory mechanism. The peripherally produced hormone (e.g., cortisol, [[thyroxine]]) circulates back to the brain and directly inhibits the secretion of both the **pituitary tropic hormones** and the **hypothalamic releasing hormones**.
*   **Long-loop feedback**: The peripheral hormone inhibits the anterior pituitary and/or hypothalamus.
*   **Short-loop feedback**: The pituitary tropic hormone inhibits the hypothalamus.

### Clinical Classification of Endocrine Diseases

From a clinical and diagnostic perspective, endocrine diseases are classified based on the specific anatomical tier of the axis where the primary lesion or defect is located. Understanding the axis allows clinicians to interpret hormone panels to locate the defect.

*   **Primary endocrine disease**: A lesion or defect in the **peripheral endocrine gland** (Third Tier). 
    *   *Example:* In primary[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] (e.g., Hashimoto's), the thyroid gland fails to produce thyroid hormones. Due to lack of negative feedback, TSH and [[Thyrotropin-Releasing Hormone\|TRH]] levels are heavily elevated.
*   **Secondary endocrine disease**: A lesion or defect in the **anterior pituitary gland** (Second Tier). 
    *   *Example:* A [[pituitary adenoma]] failing to secrete TSH leads to low thyroid hormones, despite a normal thyroid gland.
*   **Tertiary endocrine disease**: A lesion or defect in the **hypothalamus** (First Tier).
    *   *Example:* Hypothalamic destruction preventing TRH release, sequentially causing low TSH and low thyroid hormones.

> **Mnemonic for Endocrine Disease Classification:**
> Think **P.S.T.** (Primary, Secondary, Tertiary) goes from **Bottom to Top**:
> *   **P**rimary = **P**eripheral gland (The organ doing the final work)
> *   **S**econdary = **S**ecretory pituitary (The middle manager)
> *   **T**ertiary = **T**op (The Hypothalamus, the CEO of the axis)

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
