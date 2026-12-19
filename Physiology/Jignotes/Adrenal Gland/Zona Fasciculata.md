---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 893
---

# Zona Fasciculata

### Functional Anatomy and Histology
The zona fasciculata is the middle and thickest layer of the [[adrenal cortex]], comprising approximately 75% to 80% of the total cortical volume. 
*   **Location:** It lies situated beneath the outermost [[zona glomerulosa]] and above the innermost [[zona reticularis]].
*   **Cellular Arrangement:** The cells are arranged in long, straight, parallel cords or fascicles (bundles) that are separated by sinusoidal capillaries.
*   **Microscopic Appearance:** The cells of this zone are large and polyhedral. They contain abundant lipid droplets (primarily cholesterol esters used for steroid hormone synthesis). Because these lipids are extracted during routine histological preparation, the cells appear pale and highly vacuolated, often earning them the name **spongiocytes**. 

> [!warning] Diagram Alert
> histological cross-section of the adrenal gland showing the capsule, zona glomerulosa, zona fasciculata, zona reticularis, and medulla

### Hormones Secreted
The primary function of the zona fasciculata is the synthesis and secretion of [[glucocorticoids]], which are vital for life and play a major role in metabolism and the body's response to stress.
*   **Major Hormone:** [[Cortisol]] (hydrocortisone) is the predominant and most potent glucocorticoid secreted in humans.
*   **Minor Hormones:** Corticosterone is also produced in smaller amounts. Additionally, the cells of this zone secrete trace amounts of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] (like [[dehydroepiandrosterone]] or DHEA), though the bulk of androgen production occurs in the underlying zona reticularis.

### Biosynthesis and Key Enzymes
Steroidogenesis in the zona fasciculata begins with [[cholesterol]] and requires specific enzymes.
*   **[[Cholesterol desmolase]] (CYP11A1):** Converts cholesterol to pregnenolone (the rate-limiting step).
*   **17 alpha-hydroxylase (CYP17):** Converts pregnenolone to 17-hydroxypregnenolone and progesterone to 17-hydroxyprogesterone. Its presence here is crucial, as the zona glomerulosa lacks this enzyme.
*   **21 beta-hydroxylase (CYP21A2):** Essential for both mineralocorticoid and glucocorticoid pathways.
*   **11 beta-hydroxylase (CYP11B1):** Catalyzes the final step, converting 11-deoxycortisol to cortisol. *This enzyme is exclusively expressed in the zona fasciculata* and is distinct from the aldosterone synthase found in the zona glomerulosa.

> [!warning] Diagram Alert
> biosynthetic pathway of cortisol from cholesterol highlighting the enzymes 17-alpha-hydroxylase, 21-beta-hydroxylase, and 11-beta-hydroxylase

### Regulation of Secretion
The secretory activity of the zona fasciculata is strictly under the control of the hypothalamic-pituitary-adrenal axis (HPA axis).
1.  **Hypothalamus:** Secretes [[corticotropin-releasing hormone]] (CRH) in response to stress and circadian rhythms.
2.  **Anterior Pituitary:** CRH stimulates the corticotropes in the anterior pituitary to synthesize and release [[adrenocorticotropic hormone]] (ACTH).
3.  **Adrenal Cortex:** ACTH acts on the melanocortin-2 receptors (MC2R) on the cells of the zona fasciculata, activating the cAMP/Protein Kinase A pathway to stimulate cholesterol delivery to the mitochondria and upregulate [[steroidogenesis]].
4.  **Negative Feedback:** High levels of circulating cortisol exert negative feedback on both the anterior pituitary (inhibiting ACTH release) and the Adrenal Gland (inhibiting CRH release).

### Physiological Actions of Cortisol
Glucocorticoids act via intracellular glucocorticoid receptors to alter gene transcription, exerting profound systemic effects:
*   **Carbohydrate Metabolism:** Promotes [[gluconeogenesis]] in the liver, decreases peripheral glucose utilization (anti-insulin effect), and elevates blood glucose levels (diabetogenic effect).
*   **Protein Metabolism:** Stimulates protein catabolism in extrahepatic tissues (like skeletal muscle) to provide amino acids for gluconeogenesis.
*   **Fat Metabolism:** Enhances [[lipolysis]] in adipose tissue, mobilizing free fatty acids.
*   **Permissive Actions:** Essential for [[catecholamines]] (epinephrine and norepinephrine) to exert their full vasoconstrictive and bronchodilatory effects.
*   **Immunosuppressive & Anti-inflammatory:** Suppresses immune responses, decreases the number of circulating eosinophils and lymphocytes, and inhibits inflammatory mediators (e.g., prostaglandins and leukotrienes).
*   **Stress Response:** Extremely vital for the body to cope with physical, emotional, and biological stress.

### Applied Physiology / Clinical Aspects

| Pathology | Description | Key Features |
| :--- | :--- | :--- |
| **[[Cushing's Syndrome]]** | Hypersecretion of cortisol. | Moon face, buffalo hump, central obesity, purple abdominal striae, hyperglycemia, osteoporosis, muscle wasting, and immunosuppression. |
| **Addison's Disease** | Primary adrenal insufficiency (hyposecretion of all cortical hormones, including cortisol). | Hypoglycemia, weight loss, hypotension, hyperpigmentation (due to high ACTH levels), poor stress tolerance. |
| **[[Congenital Adrenal Hyperplasia]]** | Genetic defects in steroidogenic enzymes (e.g., 21 beta-hydroxylase deficiency). | Decreased cortisol production causes loss of negative feedback $\rightarrow$ excess ACTH $\rightarrow$ bilateral adrenal hyperplasia and shunting of precursors into the androgen pathway (virilization). |

> **Mnemonic for Adrenal Cortex Zones and Hormones:**
> **G.F.R. = Salt, Sugar, Sex**
> *   **G**lomerulosa $\rightarrow$ **Salt** ([[Mineralocorticoids]] like aldosterone)
> *   **F**asciculata $\rightarrow$ **Sugar** (Glucocorticoids like cortisol)
> *   **R**eticularis $\rightarrow$ **Sex** (Adrenal androgens)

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
