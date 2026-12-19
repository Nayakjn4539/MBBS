---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 904
---

# Androstenedione

### Structure and Source
**Androstenedione** is a 19-carbon steroid hormone primarily classified as an **adrenal androgen**. 
*   **Location of Synthesis:** It is primarily synthesized and secreted by the **[[zona reticularis]]**, the innermost layer of the **[[adrenal cortex]]**. A smaller proportion is also synthesized in the **gonads** (testes and ovaries).
*   **Chemical Nature:** It is a weak androgen that acts as a vital precursor (prohormone) for the peripheral conversion into more potent sex steroids, namely **[[testosterone]]** and **[[estrogens]]**.

> [!warning] Diagram Alert
> Histological cross-section of the adrenal gland showing the outer capsule, the three cortical zones (glomerulosa, fasciculata, reticularis), and the inner medulla, highlighting the zona reticularis as the source of androstenedione

### Biosynthesis Pathway
The synthesis of androstenedione in the adrenal cortex follows a specific enzymatic cascade starting from **[[cholesterol]]**. 

1.  **Cholesterol** is converted to **Pregnenolone** (via *[[cholesterol desmolase]]*).
2.  **Pregnenolone** undergoes hydroxylation to **17Î±-Hydroxypregnenolone** (via *17Î±-hydroxylase*).
3.  **17Î±-Hydroxypregnenolone** is converted to **[[Dehydroepiandrosterone]]** (**DHEA**) (via *17,20-lyase*).
4.  **DHEA** is then converted to **Androstenedione** (via *3Î²-hydroxysteroid dehydrogenase*).
*   *Alternative minor pathway:* [[Progesterone]] $\rightarrow$ 17Î±-Hydroxyprogesterone $\rightarrow$ Androstenedione.

| Precursor Molecule | Enzyme Required | Product Formed |
| :--- | :--- | :--- |
| **Cholesterol** | Cholesterol desmolase | **Pregnenolone** |
| **Pregnenolone** | 17Î±-hydroxylase | **17Î±-Hydroxypregnenolone** |
| **17Î±-Hydroxypregnenolone** | 17,20-lyase | **Dehydroepiandrosterone** (**DHEA**) |
| **DHEA** | 3Î²-hydroxysteroid dehydrogenase | **Androstenedione** |

> [!warning] Diagram Alert
> Flowchart of adrenal steroidogenesis pathway highlighting the synthesis of Androstenedione from Cholesterol in the zona reticularis, detailing the specific enzymes involved

> **Mnemonic for Adrenal Cortex Layers and Products:** 
> **"GFR - Salt, Sugar, Sex"**
> *   **G**lomerulosa $\rightarrow$ Salt (**[[Mineralocorticoids]]** / [[Aldosterone]])
> *   **F**asciculata $\rightarrow$ Sugar (**[[Glucocorticoids]]** / [[Cortisol]])
> *   **R**eticularis $\rightarrow$ Sex (**[[Adrenal Hormones#Adrenal Androgens|Adrenal androgens]]** / Androstenedione)

### Transport and Peripheral Conversion
*   **Transport in Blood:** Androstenedione circulates in the blood bound to carrier proteins such as **sex hormone-binding globulin** (**SHBG**) and **[[albumin]]**.
*   **Peripheral Conversion:** Because it is a weak androgen, its primary physiologic importance lies in its peripheral conversion in tissues like adipose tissue, skin, and muscle:
    *   Converted to **Testosterone** via the enzyme *17Î²-hydroxysteroid dehydrogenase*.
    *   Converted to **Estrone** and subsequently **Estradiol** via the enzyme *aromatase*.

### Physiological Functions
While androstenedione has intrinsic androgenic activity, it is very weak (roughly 20% of the potency of testosterone). Its functional significance relies on its role as a prohormone:
*   **In Females:** It is the primary source of peripheral **testosterone**. It is responsible for the development of secondary sexual characteristics such as the growth of **axillary hair** and **pubic hair** during **[[adrenarche]]**. It also plays a key role in maintaining female **libido**.
*   **In Males:** Its androgenic contribution is minimal compared to the massive amounts of **testosterone** produced by the **[[Leydig cells]]** of the testes. However, peripheral aromatization of adrenal androstenedione serves as a minor source of circulating **estrogens** in men.

### Regulation of Secretion
*   **Stimulus:** The secretion of androstenedione is exclusively stimulated by **[[Adrenocorticotropic hormone]]** (**ACTH**) released from the **anterior pituitary gland**.
*   **Lack of Feedback:** Unlike cortisol, androstenedione and other adrenal androgens **do not** exert significant negative feedback on the **Adrenal Gland** to inhibit **[[Corticotropin-releasing hormone]]** (**CRH**) or on the anterior pituitary to inhibit ACTH. 

### Clinical Significance and Applied Physiology

#### 1. Congenital Adrenal Hyperplasia (CAH)
*   **Pathophysiology:** CAH most commonly results from **21Î²-hydroxylase deficiency** or **11Î²-hydroxylase deficiency**. The lack of these enzymes prevents the synthesis of cortisol. 
*   **Mechanism:** The absence of cortisol removes the negative feedback on the anterior pituitary, leading to massive hypersecretion of **ACTH**. The excess ACTH overstimulates the adrenal cortex, shunting all steroid precursors into the unrestrained androgen pathway, producing excess **androstenedione** and **DHEA**.
*   **Clinical Features:** 
    *   **Females:** Causes **virilization** and **[[ambiguous genitalia]]** at birth (female pseudohermaphroditism).
    *   **Males:** Leads to **[[precocious puberty]]** (early development of secondary sexual characteristics but small testes).

#### 2. Adrenogenital Syndrome
*   Excessive production of **adrenal androgens** (including androstenedione) due to adrenal tumors or hyperplasia. In adult females, it can cause severe **[[hirsutism]]**, deepening of the voice, acne, **clitoromegaly**, and **[[amenorrhea]]**.

#### 3. Polycystic Ovary Syndrome (PCOS)
*   Women with **[[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]]** often have elevated levels of **androstenedione** alongside ovarian androgens. This hyperandrogenism drives clinical symptoms like acne, **hirsutism**, and male-pattern baldness.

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
