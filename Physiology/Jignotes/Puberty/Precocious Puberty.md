---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 999
---

# Precocious Puberty

Precocious puberty refers to the abnormally early onset of sexual maturation and pubertal changes. It is broadly classified into two main types: true precocious puberty and precocious pseudopuberty.

### 1. True Precocious Puberty
In true precocious puberty, there is a premature activation of the normal pubertal pattern, involving the release of [[gonadotropins]] and the maturation of the gonads.
*   **Pathophysiology:** This condition is typically caused by the early interruption of the neural pathways that normally hold pulsatile [[Gonadotropin-Releasing Hormone|GnRH]] (Gonadotropin-Releasing Hormone) secretion in check. 
*   **Causes:**
    *   **Constitutional (Idiopathic):** No identifiable underlying pathology can be determined. This is the most common form, especially in girls.
    *   **Cerebral Disorders:** Lesions involving the posterior hypothalamus, which include:
        *   Brain tumors (e.g., [[Pituitary Gland#Craniopharyngioma|craniopharyngioma]]).
        *   Infections of the [[central nervous system]].
        *   Developmental abnormalities.
        *   Pineal tumors (these cause precocity only when they produce secondary damage to the Adrenal Gland).
    *   **Gonadotropin-independent precocity**.

### 2. Precocious Pseudopuberty
In precocious pseudopuberty, patients develop secondary sexual characteristics due to high levels of circulating sex steroids, but there is absolutely no [[spermatogenesis]] or true ovarian development. The hypothalamic-pituitary-gonadal axis is not fully activated.
*   **Pathophysiology:** Driven by autonomous, ectopic, or exogenous sources of [[androgens]] or [[estrogens]].
*   **Causes:**
    *   **Adrenal Disorders:**
        *   Congenital virilizing adrenal hyperplasia.
        *   Androgen-secreting tumors (causes precocious changes in males).
        *   Estrogen-secreting tumors (causes precocious changes in females).
    *   **Gonadal Disorders:**
        *   Leydig cell tumors of the testis.
        *   [[Granulosa cell tumours#Granulosa Cell Tumors|Granulosa cell tumors]] of the ovary.

> [!warning] Diagram Alert
> Flowchart classifying the causes of precocious puberty into true precocious puberty and precocious pseudopuberty with their respective etiologies

### Sex-Specific Differences in Precocious Puberty

#### In Males
*   **Pseudopuberty triggers:** Small Leydig cell tumors are a notable cause. They can secrete up to 100 times the normal quantities of [[testosterone]]. This causes rapid growth of skeletal muscle and bones, but early uniting of the epiphyses results in a shorter final adult height. Excessive development of male [[external genitalia]] also occurs.
*   **Adrenal causes:** Congenital virilizing adrenal hyperplasia or a virilizing adrenal tumor in a prepubertal boy causes rapid development of male sexual organs alongside other virilizing characteristics.

#### In Females
*   **Constitutional:** True precocious puberty with no identifiable pathology (constitutional) is much more common in girls than in boys.
*   **Pseudopuberty triggers:** Granulosa cell tumors of the ovary and estrogen-secreting tumors of the adrenal gland drive premature breast development and female contours without actual ovarian follicular maturation.

### Comparison: True Precocious Puberty vs. Precocious Pseudopuberty

| Feature | True Precocious Puberty | Precocious Pseudopuberty |
| :--- | :--- | :--- |
| **Hormonal Driver** | Early GnRH and gonadotropin secretion | Ectopic/autonomous androgens or estrogens |
| **Gonadal Maturation** | Present (ovarian development / spermatogenesis) | Absent (no spermatogenesis or true ovarian development) |
| **Hypothalamic Involvement** | Yes (premature activation or cerebral lesion) | No |
| **Common Causes** | Constitutional, Hypothalamic tumors, Infections | Leydig cell tumors, Granulosa cell tumors, [[Congenital adrenal hyperplasia]] |

### ðŸ’¡ Mnemonic for Causes of Precocious Pseudopuberty
Remember **"LAG"**:
*   **L**eydig cell tumors (males)
*   **A**drenal disorders (CAH, androgen/estrogen tumors)
*   **G**ranulosa cell tumors (females)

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
