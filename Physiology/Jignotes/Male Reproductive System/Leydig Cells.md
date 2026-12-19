---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1007
---

# Leydig Cells

### Leydig Cells (Interstitial Cells)

Leydig cells, discovered by Franz von Leydig in 1850, are specialized endocrine cells located in the testes. They are the primary cells responsible for male [[steroidogenesis]] and play a critical role in the development and maintenance of male secondary sexual characteristics.

> [!warning] Diagram Alert
> microscopic cross-section of human testis showing the seminiferous tubules and the interstitial cells of Leydig situated in the spaces between the tubules

#### Anatomical Location and Structure
*   **Location:** They are situated in the connective tissue spaces (the interstitial space) between the seminiferous tubules within the testes. 
*   **Mass:** They constitute approximately 20% of the total mass of the adult testes.
*   **Histology:** Leydig cells are rich in [[mitochondria]] and [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]], which are essential organelles for the synthesis of [[Lipids|lipid]]-based [[steroid hormones]]. They are typically found closely associated with a rich capillary network to easily secrete hormones directly into the bloodstream.

#### Functions
*   **Primary Secretion:** The main function of Leydig cells is to synthesize and secrete [[testosterone]], the primary circulating male androgen.
*   **Secondary Secretions:** In addition to testosterone, they also secrete small amounts of other [[androgens]], such as [[dehydroepiandrosterone]] and [[androstenedione]].
*   **Support of Spermatogenesis:** The high local concentration of testosterone produced by Leydig cells diffuses into the adjacent seminiferous tubules to stimulate and maintain [[spermatogenesis]]. 

#### Regulation of Secretion 
The activity of Leydig cells is strictly regulated by the [[hypothalamo-pituitary-testicular axis]]:
1.  The [[Adrenal Gland\|hypothalamus]] secretes [[gonadotropin-releasing hormone]] (GnRH).
2.  GnRH stimulates the anterior pituitary to secrete [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]).
3.  LH acts directly on Leydig cells by binding to specific receptors, stimulating them to produce and secrete testosterone.
4.  **Negative Feedback:** Elevated levels of circulating testosterone feed back to the hypothalamus and anterior pituitary to inhibit further secretion of GnRH and LH, maintaining hormonal homeostasis.

> **Mnemonic:**
> Remember the hormonal targets in the testes with matching letters:
> **L**H stimulates **L**eydig cells.
> F**S**H stimulates **S**ertoli cells.

#### Lifecycle and Developmental Changes
The activity and presence of Leydig cells fluctuate significantly throughout a male's lifetime:
*   **Fetal and Neonatal Period:** They are numerous and highly active in the male infant for the first few months of life, secreting large quantities of testosterone needed for early genital development.
*   **Childhood:** They become almost nonexistent and secrete virtually no testosterone.
*   **Puberty and Adulthood:** Under the influence of rising LH levels, Leydig cells proliferate and become highly active again, driving puberty and remaining active throughout adulthood.

#### Clinical and Applied Aspects
| Clinical Condition | Pathophysiology | Clinical Features |
| :--- | :--- | :--- |
| **Leydig Cell Tumors** | Rare, mostly benign testicular tumors arising from the interstitial cells. | Results in the secretion of massive quantities of testosterone (and sometimes [[estrogens]]), causing [[precocious puberty]] in children or [[gynecomastia]] in adults. |
| **Primary Hypogonadism** | Failure of Leydig cells to produce adequate testosterone, despite high levels of LH. | Delayed puberty, loss of libido, infertility, and lack of secondary sexual characteristics. |
| **Radiation/Heat Resistance** | Leydig cells are highly resilient to environmental stressors compared to other testicular cells. | When the germinal epithelium is destroyed by X-ray treatments or excessive heat, Leydig cells typically survive and continue to secrete testosterone. |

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
