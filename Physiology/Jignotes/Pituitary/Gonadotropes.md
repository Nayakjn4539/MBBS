---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 855
---
# Gonadotropes

**Gonadotropes** are specialized endocrine cells located in the **Anterior Pituitary** gland (pars distalis). They are integral components of the hypothalamo-pituitary-gonadal axis and are responsible for synthesizing and secreting the gonadotropins, which regulate the reproductive systems in both males and females.

### Characteristics of Gonadotropes
*   **Proportion:** They constitute approximately **20%** of the total secretory cells in the anterior pituitary.
*   **Staining:** Gonadotropes typically stain as **basophils**.
*   **Embryological Development:** The differentiation of gonadotropes from embryonic precursor cells requires specific transcription factors, notably **PROP-1** and **steroidogenic factor-1 (SF-1)**. 

### Hormones Secreted
Gonadotropes synthesize and secrete two major glycoprotein hormones:
1.  **[[Follicle-stimulating hormone]] (FSH)**
2.  **[[Luteinizing hormone]] (LH)**

*Important Note on Structure:* Both FSH and LH are glycoproteins that share a **common alpha (Î±) subunit** (which is also identical to the alpha subunits of [[Thyroid-stimulating hormone|TSH]] and [[human chorionic gonadotropin|hCG]]). The biological specificity of each hormone is determined by its **unique beta (Î²) subunit**.

### Regulation of Secretion
The release of gonadotropins is tightly controlled by inputs from the hypothalamus and feedback from the gonads.
*   **Stimulation:** The primary stimulus for both FSH and LH is **[[Gonadotropin-releasing hormone]] (GnRH)**. GnRH is synthesized by parvocellular neurons in the Adrenal Gland and travels via the hypothalamo-hypophyseal portal vessels to bind to specific receptors on the gonadotropes.
*   **Inhibition (Negative Feedback):** 
    *   **In Males:** [[Testosterone]] (secreted by Leydig cells) exerts negative feedback on both the hypothalamus (decreasing GnRH) and the pituitary (decreasing LH). **[[Inhibin]]** (secreted by Sertoli cells) specifically inhibits the secretion of FSH.
    *   **In Females:** [[Estrogen]] and [[Progesterone]] exert negative feedback during most of the menstrual cycle to inhibit GnRH, LH, and FSH. Inhibin from the ovaries also selectively suppresses FSH.
*   **Positive Feedback:** In females, a sustained, high concentration of estrogen during the late follicular phase paradoxically triggers a massive release of LH, known as the **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]**, which is essential for ovulation.

> [!warning] Diagram Alert
> Hypothalamic-pituitary-gonadal axis showing the regulation of FSH and LH secretion by GnRH and gonadal hormones

### Functions of Gonadotropins

| Hormone | Functions in Females | Functions in Males |
| :--- | :--- | :--- |
| **Follicle-stimulating hormone (FSH)** | - Stimulates the development and maturation of the [[graafian follicle]]. <br> - Stimulates the secretion of Estrogen from the ovary (granulosa cells). <br> - Plays a vital role in [[oogenesis]]. | - Acts on **[[Sertoli cells]]** in the seminiferous tubules to stimulate the production of Androgen-binding protein (ABP). <br> - Stimulates and maintains [[spermatogenesis]]. |
| **Luteinizing hormone (LH)** | - The **LH surge** directly stimulates [[ovulation]]. <br> - Promotes the formation of the **[[corpus luteum]]**. <br> - Stimulates the secretion of Progesterone and estrogen from the corpus luteum. | - Acts on **[[Leydig cells]]** (interstitial cells) in the testes to stimulate the synthesis and secretion of **Testosterone**. <br> - Indirectly promotes spermatogenesis via testosterone production. |

### Clinical Significance
*   **Hypogonadotropic hypogonadism:** A condition characterized by the failure of the anterior pituitary to secrete adequate amounts of FSH and LH. This can be due to hypothalamic defects (e.g., [[Kallmann syndrome]], where GnRH-secreting neurons fail to migrate properly) or pituitary damage, resulting in delayed puberty, primary amenorrhea, or infertility.
*   **Combined pituitary hormone deficiency:** Rare genetic mutations in transcription factors like the *PROP1* gene can result in the failure of gonadotropes to differentiate, leading to a lack of gonadotropins, alongside deficiencies in GH, TSH, and prolactin. Affected individuals display dwarfism, hypothyroidism, and infertility. 
*   **SF-1 Mutations:** Mutations in the *SF1* gene can cause a loss of functional gonadotropes in the pituitary gland, severely disrupting gonadal function.

> **Mnemonic:** 
> To remember the hormones of the Anterior Pituitary, think of **FLAT PEG**:
> **F**SH, **L**H, **A**CTH, **T**SH, **P**rolactin, **E**ndorphins, **G**H.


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
