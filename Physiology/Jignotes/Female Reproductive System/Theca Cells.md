---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1023
---

# Theca Cells

Theca cells are specialized endocrine cells found in the ovary. They form a surrounding layer around the developing ovarian follicle and play a critical role in female reproduction, specifically in the production of [[steroid hormones]] and the structural support of the growing follicle.

#### Structural Divisions
During the development of the secondary follicle and tertiary follicle, the stromal cells surrounding the follicle differentiate into two distinct layers:
*   **Theca Interna**: The inner, highly vascularized, and glandular layer. These cells contain [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) receptors and are primarily responsible for [[steroidogenesis]].
*   **Theca Externa**: The outer layer composed of connective tissue, smooth muscle cells, and collagen. It acts as a protective capsule and provides structural support to the growing follicle. 

#### Role in Steroidogenesis: The Two-Cell, Two-Gonadotropin Theory
The synthesis of [[estrogen]] in the ovary requires the cooperative interaction of both theca cells and adjacent [[granulosa cells]]. This cooperative pathway is known as the **Two-Cell, Two-Gonadotropin Theory**.

1.  **Stimulation by LH:** Luteinizing hormone (LH) secreted by the anterior pituitary binds to receptors exclusively located on the theca interna cells.
2.  **Androgen Synthesis:** Under the influence of LH, theca interna cells convert [[cholesterol]] into [[androgens]] (primarily [[androstenedione]] and [[testosterone]]). 
3.  **Diffusion:** Because theca cells lack the enzyme necessary to convert these androgens into estrogens, the androgens diffuse across the basement membrane into the neighboring granulosa cells.
4.  **Aromatization:** In the granulosa cells, [[follicle-stimulating hormone]] (FSH) stimulates the enzyme aromatase. Aromatase converts the incoming thecal androgens into [[estrogens]] (primarily [[Cholesterol to steroid hormones\|estradiol]]).

> [!warning] Diagram Alert
> flowchart showing the two cell two gonadotropin theory of estrogen synthesis involving theca and granulosa cells

#### Transformation After Ovulation (Luteal Phase)
Following the Luteinizing Hormone and subsequent [[ovulation]], the ruptured ovarian follicle undergoes luteinization to form the [[corpus luteum]]. 
*   The remaining theca interna cells are incorporated into the corpus luteum and transform into **theca lutein cells** (or paralutein cells). 
*   These cells work synergistically with granulosa lutein cells to secrete massive amounts of [[progesterone]] and estrogen, which are essential for maintaining the endometrium for a potential pregnancy.

#### Comparison Table: Theca Cells vs. Granulosa Cells

| Feature | Theca Cells | Granulosa Cells |
| :--- | :--- | :--- |
| **Location** | Outer layers of the ovarian follicle | Inner layers, directly surrounding the oocyte |
| **Stimulating Hormone** | Luteinizing hormone (LH) | Follicle-stimulating hormone (FSH) |
| **Primary Product** | Androgens (androstenedione, testosterone) | Estrogens (estradiol), [[Inhibin]] |
| **Key Enzyme** | Desmolase (converts cholesterol to pregnenolone) | Aromatase (converts androgens to estrogens) |
| **Vascularity** | Highly vascularized (blood supply) | Avascular (until after ovulation) |
| **Post-Ovulation Fate**| Become theca lutein cells | Become granulosa lutein cells |

#### Fun Mnemonic!
To remember the target hormones and cells in both males and females:
*   **"L"** is for **LH** $\rightarrow$ targets **L**eydig cells (males) & makes them act like **L**adies' **Theca cells** (produces androgens).
*   **"F"** is for **FSH** $\rightarrow$ targets **F**ollicular **Granulosa cells** (females) & **S**ertoli cells (males) to stimulate maturation and aromatization. 

Another quick tip for the two-cell theory:
*   **Theca** makes the **T** (Testosterone/Androgens).
*   **Granulosa** makes the **G**lamour (Estrogens).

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
