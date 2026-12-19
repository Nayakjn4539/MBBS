---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1024
---

# Granulosa Cells

**Definition and Location**
*   Granulosa cells are specialized somatic cells found within the ovary.
*   They form the primary cellular component of the ovarian follicle, intimately surrounding the developing oocyte.
*   Throughout follicular development, they undergo morphological changes from a single flat layer of cells to a multi-layered, highly active secretory epithelium.

**Key Functions**
*   **Steroidogenesis:** They are the primary source of circulating [[estrogen]] in the female body. 
*   **Aromatization:** They contain the enzyme aromatase, which is essential for converting [[androgens]] (produced by neighboring [[theca cells]]) into [[Cholesterol to steroid hormones|estradiol]] (an estrogen).
*   **Protein Hormone Secretion:**
    *   **[[Inhibin]]:** Suppresses the secretion of [[follicle-stimulating hormone]] (FSH) from the anterior pituitary via a negative feedback loop.
    *   **[[Feedback mechanism of the HPO axis#Activin|Activin]]:** Stimulates the release of FSH.
*   **Oocyte Support:** They provide a specialized microenvironment for the oocyte, supplying vital nutrients and maturation-enabling factors.

> [!warning] Diagram Alert
> diagram showing the two-cell two-gonadotropin model featuring theca and granulosa cells interacting to produce estrogen

**Hormonal Regulation (The Two-Cell, Two-Gonadotropin Theory)**
The production of estrogen requires a cooperative interaction between granulosa cells and theca interna cells:
1.  **[[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]])** binds to receptors on the theca cells, stimulating them to synthesize androgens (e.g., androstenedione) from cholesterol.
2.  These androgens diffuse across the basement membrane into the granulosa cells.
3.  **Follicle-stimulating hormone (FSH)** binds to receptors on the granulosa cells, stimulating the expression and activity of aromatase. 
4.  Aromatase converts the diffused androgens into [[estrogens]].

**Stages of Development in the Ovarian Follicle**
*   **[[Primordial follicle]]:** The oocyte is surrounded by a single layer of flattened, inactive granulosa cells.
*   **Primary follicle:** Granulosa cells become cuboidal and begin to divide.
*   **Secondary follicle:** Granulosa cells proliferate to form a stratified epithelium (multiple layers) around the oocyte. 
*   **[[Graafian follicle]] (Tertiary):** Fluid accumulates between the granulosa cells to form an antrum. The cells immediately surrounding the oocyte form a specialized cluster called the cumulus oophorus and the innermost layer becomes the corona radiata.

**Post-Ovulation Fate: The [[Corpus Luteum]]**
*   Following [[ovulation]], triggered by the Luteinizing Hormone, the remaining granulosa cells in the ruptured follicle undergo a process called luteinization.
*   They transform into large, lipid-filled granulosa lutein cells, forming the bulk of the corpus luteum.
*   The primary secretory product shifts from estrogen to [[progesterone]] (while still producing some estrogen and [[relaxin]]). This high progesterone level is required to maintain the endometrium for the potential implantation of a fertilized zygote.

**Comparison: Granulosa Cells vs. Theca Cells**

| Feature | Granulosa Cells | Theca Cells |
| :--- | :--- | :--- |
| **Location** | Inner layer of the ovarian follicle | Outer layer of the ovarian follicle |
| **Primary Gonadotropin Receptor** | FSH receptors (acquire LH receptors late in development) | LH receptors |
| **Primary Function** | Converts androgens to estrogens via aromatase | Synthesizes androgens from cholesterol |
| **Post-Ovulation Fate** | Become granulosa lutein cells | Become theca lutein cells |
| **Analogous Male Cell** | [[Sertoli cells]] | [[Leydig cells]] |

> **Mnemonic for Male/Female Analogous Cells:**
> **S-G / L-T**
> *   **S**ertoli = **G**ranulosa (Both are "nurse" cells, support germ cell development, and respond primarily to FSH).
> *   **L**eydig = **T**heca (Both are interstitial cells, produce androgens, and respond primarily to LH).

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
