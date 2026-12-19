---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 892
---

# Zona Glomerulosa

### Anatomy and Location
The zona glomerulosa is the thin, outermost layer of the [[adrenal cortex]], situated immediately beneath the connective tissue adrenal capsule. The adrenal cortex as a whole originates from mesoderm and makes up 80-90% of the total adrenal gland mass. 

> [!warning] Diagram Alert
> Histological cross-section of the adrenal gland showing the outer capsule, zona glomerulosa, zona fasciculata, zona reticularis, and the inner adrenal medulla

**Mnemonic to remember the layers of the Adrenal Cortex and their products:**
> **"GFR corresponds to Salt, Sugar, Sex"**
> *   **G**lomerulosa = **Salt** ([[mineralocorticoids]])
> *   **F**asciculata = **Sugar** ([[glucocorticoids]])
> *   **R**eticularis = **Sex** ([[Adrenal Hormones#Adrenal Androgens|adrenal androgens]])

### Hormone Synthesis and Enzymatic Profile
The primary function of the zona glomerulosa is the synthesis and secretion of mineralocorticoids, the most important of which in humans is [[aldosterone]]. 

#### Biosynthetic Pathway
The production of aldosterone relies on a specific sequence of enzymatic reactions starting from [[cholesterol]]:
1. Cholesterol is converted to pregnenolone (stimulated by [[Adrenocorticotropic Hormone|ACTH]] and angiotensin II).
2. Pregnenolone â†’ [[progesterone]].
3. Progesterone â†’ 11-deoxycorticosterone.
4. 11-deoxycorticosterone â†’ corticosterone.
5. Corticosterone is finally converted to aldosterone.

#### Unique Enzymatic Features
The zona glomerulosa is distinct from the other cortical layers due to its highly specific enzyme expression profile:
*   **Present:** It exclusively expresses **aldosterone synthase** (also known as **CYP11B2** or P450C11AS), which catalyzes the final steps of converting corticosterone to aldosterone.
*   **Absent:** It lacks **17Î±-hydroxylase** (CYP17), meaning it is entirely incapable of synthesizing [[cortisol]] or adrenal androgens (like DHEA).

### Regulation of Secretion
The secretion of aldosterone by the zona glomerulosa is tightly regulated by specific feedback loops designed to maintain [[Blood Volume Measurement|blood volume]] and electrolyte balance:
*   **Primary Stimulators:** 
    *   **Angiotensin II (A II):** Secreted as part of the [[renin-angiotensin-aldosterone system]] in response to hypovolemia or [[Postural Hypotension|hypotension]].
    *   **Extracellular [[Potassium]] (K+):** Even slight increases in plasma potassium directly stimulate the zona glomerulosa to release aldosterone, initiating its excretion.
*   **Secondary/Permissive Stimulator:**
    *   **Adrenocorticotropic hormone (ACTH):** While primarily regulating the [[zona fasciculata]], ACTH exerts a permissive effect on the zona glomerulosa by stimulating the initial rate-limiting step (conversion of cholesterol to pregnenolone).

### Physiological Actions of Aldosterone
Once secreted into the bloodstream, aldosterone acts primarily on the kidneys (specifically the [[principal cells]] and [[intercalated cells]] of the [[distal convoluted tubule]] and [[collecting duct]]).
*   **[[Sodium]] Reabsorption:** Upregulates epithelial [[Ion channels and pores|sodium channels]] (ENaC) to retain sodium and water, expanding [[extracellular fluid]] volume and increasing [[blood pressure]].
*   **Potassium Excretion:** Increases potassium secretion into the tubular lumen via ROMK channels, preventing [[hyperkalemia]].
*   **Hydrogen Excretion:** Promotes the excretion of [[Chemical acid-base buffer systems|hydrogen ions]], aiding in acid-base balance.

### Clinical Pathology and Dysfunctions

| Condition | Etiology / Pathophysiology | Key Clinical Features |
| :--- | :--- | :--- |
| **[[Primary Hyperaldosteronism\|Conn's syndrome]]** (Primary Aldosteronism) | An adenoma or [[hyperplasia]] of the zona glomerulosa leading to unregulated, excessive aldosterone secretion. | [[Cardiovascular Diseases\|Hypertension]], [[hypokalemia]], and metabolic [[alkalosis]]. |
| **Glucocorticoid-remediable aldosteronism (GRA)** | An autosomal dominant disorder resulting from an uneven crossing over between the CYP11B1 and CYP11B2 genes on chromosome 8. The resulting hybrid gene places aldosterone synthase under the control of ACTH in the zona fasciculata. | Hypertension that is uniquely suppressed by administration of glucocorticoids (which inhibit ACTH release). |
| **[[adrenocortical hypofunction - Addison's disease\|Addison's disease]]** | Autoimmune or destructive loss of the entire adrenal cortex, causing a primary deficiency in mineralocorticoids and glucocorticoids. | Contraction of extracellular volume, severe hypotension, [[hyponatremia]], and life-threatening hyperkalemia. |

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
