---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1013
---

# Testosterone Synthesis

### [[Testosterone]] Synthesis and Metabolism

**Source and Location**
*   **Primary Source:** Testosterone is principally synthesized by the [[Leydig cells]] (also known as interstitial cells of Leydig).
*   **Anatomical Location:** Leydig cells are located in the interstitial spaces between the seminiferous tubules within the testes. They constitute approximately 20% of the mass of adult testes.
*   **Secondary Source:** Small quantities of [[androgens]] (like [[dehydroepiandrosterone]] and [[androstenedione]]) are also synthesized by the [[adrenal cortex]].

**Biosynthetic Pathway**
Testosterone is a C19 steroid hormone with a hydroxyl group in the 17-position. It is synthesized entirely from [[cholesterol]] through a series of enzymatic reactions. 

1.  **Cholesterol to Pregnenolone:** The precursor cholesterol is converted into pregnenolone.
2.  **Pregnenolone to Intermediate Androgens:** Pregnenolone is subjected to sequential modifications (hydroxylation and side-chain cleavage) driven by the enzyme 17Î±-hydroxylase. 
3.  **Intermediate Steps:** This forms 17Î±-hydroxypregnenolone, which is then converted into dehydroepiandrosterone (DHEA). DHEA is subsequently converted into androstenedione.
4.  **Final Conversion:** Androstenedione is finally reduced to form testosterone.
*Note: Unlike the adrenal cortex, Leydig cells lack 11-hydroxylase and 21-hydroxylase enzymes, hence they do not produce glucocorticoids or mineralocorticoids.*

> [!warning] Diagram Alert
> flowchart of the biosynthetic pathway of testosterone from cholesterol including intermediate metabolites like pregnenolone, 17-hydroxypregnenolone, DHEA, and androstenedione

**Transport in Blood**
Following secretion from the testes, testosterone is transported in the systemic circulation in three distinct forms:
*   **Bound to Albumin:** Approximately 60% is loosely bound to [[albumin]].
*   **Bound to SHBG:** About 38% is tightly bound to a beta-globulin known as sex hormone-binding globulin (SHBG).
*   **Free Form:** Only about 2% circulates in the unbound, free form, which is the biologically active fraction capable of entering target cells.

### Peripheral Conversion and Metabolism

Within specific target tissues, testosterone undergoes peripheral conversion to amplify its effects or alter its cellular action.

| Enzyme | Substrate | Product | Target Tissues / Action |
| :--- | :--- | :--- | :--- |
| **5Î±-reductase** | Testosterone | **[[Dihydrotestosterone]] (DHT)** | Found in the [[prostate gland]], skin, and male external genitalia. DHT has twice the biological activity of testosterone. |
| **Aromatase** | Testosterone | **Estradiol** | Found in adipose tissue and [[Sertoli cells]]. Converts androgens into estrogens. |

### Mechanism of Action

Because it is highly lipophilic, testosterone functions primarily via the activation of [[intracellular receptors]]:
1.  **Cellular Entry:** Free testosterone diffuses passively across the [[cell membrane]] of the target cell.
2.  **Enzymatic Conversion (Optional):** In tissues like the prostate gland, it is first converted into dihydrotestosterone by 5Î±-reductase.
3.  **Receptor Binding:** The hormone binds to a specific cytoplasmic nuclear receptor (the androgen receptor).
4.  **Gene Transcription:** The hormone-receptor complex translocates into the [[nucleus]], binds to target DNA sequences, and stimulates DNA-RNA transcription. 
5.  **Protein Synthesis:** This process ultimately upregulates cellular protein synthesis, driving the functional and growth-promoting (anabolic) effects of the hormone.

### Regulation of Secretion (HPA Axis)

The synthesis and release of testosterone are tightly regulated by the hypothalamo-pituitary-testes axis using classic negative feedback loops.

1.  **Hypothalamic Stimulation:** The Adrenal Gland secretes [[gonadotropin-releasing hormone]] (GnRH) in a pulsatile fashion.
2.  **Pituitary Secretion:** GnRH acts on the anterior pituitary gland, stimulating the basophil cells to secrete two [[gonadotropins]]: [[luteinizing hormone]] (LH) and [[follicle-stimulating hormone]] (FSH).
3.  **Testicular Activation:** 
    *   **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]** travels via the bloodstream to the testes and binds to receptors on the Leydig cells. It stimulates testosterone synthesis via the adenylyl cyclase-cAMP pathway.
4.  **Negative Feedback:** High circulating levels of testosterone (and its metabolites) exert negative feedback. They inhibit the hypothalamus from releasing GnRH and suppress the anterior pituitary from releasing LH.

> **Mnemonic:** 
> **L**H stimulates **L**eydig cells (to produce testosterone).
> F**S**H stimulates **S**ertoli cells (to support **S**permatogenesis).

> [!warning] Diagram Alert
> schematic representation of the hypothalamo-pituitary-testes axis showing GnRH stimulating LH and FSH, LH stimulating Leydig cells, and the negative feedback loops by testosterone back to the hypothalamus and pituitary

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
