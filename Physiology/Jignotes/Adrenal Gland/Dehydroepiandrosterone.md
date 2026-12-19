---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 903
---

# Dehydroepiandrosterone

### **Dehydroepiandrosterone (DHEA) and DHEAS**

**Dehydroepiandrosterone (DHEA)** and its sulfated derivative **Dehydroepiandrosterone sulfate (DHEAS)** are weak androgen precursors primarily secreted by the inner layer of the [[adrenal cortex]]. While they have minimal direct androgenic activity themselves, they serve as critical circulating prohormones that are converted into potent sex steroids in peripheral tissues.

#### **Source and Location**
*   **Anatomical Site:** Secreted by the **[[zona reticularis]]** (the innermost zone) of the adrenal cortex.
*   **Cellular Characteristic:** The cells in this zone specialize in the synthesis of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] using [[cholesterol]] as the primary base substrate.

**Mnemonic for Adrenal Cortex Zones & Secretions:**
**"GFR - Salt, Sugar, Sex"**
*   **G**lomerulosa â†’ Salt ([[Aldosterone]])
*   **F**asciculata â†’ Sugar ([[Cortisol]])
*   **R**eticularis â†’ Sex (**DHEA** and [[Androstenedione]])

#### **Biosynthesis Pathway**
The synthesis of DHEA requires a specific cascade of steroidogenic enzymes. 

| Precursor Molecule | Enzyme Required | Product |
| :--- | :--- | :--- |
| Cholesterol | [[Cholesterol desmolase]] | Pregnenolone |
| Pregnenolone | 17Î±-Hydroxylase | 17-Hydroxypregnenolone |
| 17-Hydroxypregnenolone | 17,20-Lyase | **Dehydroepiandrosterone (DHEA)** |
| **Dehydroepiandrosterone** | Sulfo-kinase | **DHEA sulfate (DHEAS)** |
| **Dehydroepiandrosterone** | 3Î²-Hydroxysteroid dehydrogenase | Androstenedione |

> [!warning] Diagram Alert
> Flowchart outlining the steroidogenic pathway from cholesterol to DHEA and its subsequent conversion into testosterone and estrogens

#### **Physiological Functions and Mechanism of Action**
*   **Peripheral Conversion:** DHEA and DHEAS act largely as prohormones. Upon reaching peripheral target tissues (like adipose tissue, skin, and prostate), they are converted into highly active androgens ([[Testosterone]], [[Dihydrotestosterone]]) and estrogens (Estradiol, Estrone).
*   **Role in Women:** The adrenal gland is the primary source of circulating androgens in females. DHEA is responsible for the development of secondary sexual characteristics in females, such as the growth of axillary hair and pubic hair during [[adrenarche]], and contributes to female libido.
*   **Role in Men:** In adult males, the contribution of adrenal DHEA is minimal compared to the vast amount of testosterone produced directly by the [[Leydig cells]] of the testes. 
*   **Secretion Pattern:** Secretion is partially under the control of [[Adrenocorticotropic hormone]] (ACTH) from the anterior pituitary gland. 

#### **Role in the [[Fetoplacental Unit]]**
DHEA plays a massive and unique role during intrauterine development and pregnancy.
*   The fetal adrenal gland is highly active and secretes massive quantities of DHEAS.
*   Some fetal DHEAS undergoes **16-hydroxylation** in the fetal adrenal and fetal liver to form **16-hydroxydehydroepiandrosterone sulfate (16-OHDHEAS)**.
*   These precursors are transported to the placenta.
*   Because the placenta lacks certain enzymes to make estrogen from scratch, it relies on fetal DHEAS to synthesize Estradiol, and fetal 16-OHDHEAS to synthesize **Estriol**.
*   **Clinical Marker:** Maternal urinary or serum Estriol levels can be clinically monitored as an index of the health and viability of the [[Human Chorionic Gonadotropin|fetus]] and placenta.

#### **Clinical Significance and Applied Physiology**
*   **[[Congenital Adrenal Hyperplasia]] (CAH) / Adrenogenital Syndrome:** A deficiency in certain enzymes (most commonly 21Î²-hydroxylase or 11Î²-hydroxylase) blocks the synthesis of cortisol and aldosterone. The lack of negative feedback from cortisol causes an overproduction of ACTH, which drives the adrenal cortex to massively overproduce intermediate steroids. These are shunted into the androgen pathway, leading to extremely high levels of DHEA and Androstenedione.
    *   *Features:* Causes severe virilization (masculinization) of female genitalia at birth (ambiguous genitalia), [[hirsutism]], and [[precocious puberty]] in males.
*   **[[Adrenal Insufficiency]] (Addison's Disease):** Destruction of the adrenal cortex leads to a loss of all adrenal steroids, including DHEA, which leads to loss of axillary and pubic hair in women, alongside systemic symptoms of glucocorticoid and mineralocorticoid lack.
*   **Adrenal Tumors:** Virilizing adrenal tumors can secrete vast amounts of DHEA and DHEAS, resulting in rapid-onset masculinization in females, including voice deepening, clitoromegaly, and male-pattern baldness.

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
