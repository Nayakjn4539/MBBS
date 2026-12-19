---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1022
---

# Ovarian Follicle Development

# Stages of Ovarian Follicular Development

The development of the ovarian follicle is a continuous process that begins during fetal life and culminates in the release of a mature ovum during the [[ovulation]] phase of the [[menstrual cycle]].

> [!warning] Diagram Alert
> sequence of ovarian follicular development from primordial follicle to graafian follicle

### 1. Primordial Follicle
*   **Origin:** Present at birth just under the ovarian capsule. 
*   **Structure:** Consists of an immature oocyte surrounded by a single layer of flattened epithelial cells (pre-granulosa cells).
*   **State:** These follicles remain dormant until puberty. At the start of each monthly cycle, a cohort of these follicles is recruited to grow.

### 2. Primary Follicle
*   **Cellular Changes:** The flattened cells surrounding the oocyte become cuboidal and proliferate to form a multi-layered structure of [[granulosa cells]].
*   **Zona Pellucida:** A thick, glycoprotein-rich layer called the zona pellucida begins to form between the oocyte and the granulosa cells.

### 3. Secondary Follicle (Preantral Phase)
*   **Growth:** During each monthly cycle, about 20-25 secondary follicles begin to grow in both ovaries.
*   **Stromal Differentiation:** The surrounding ovarian stroma differentiates into two distinct layers:
    *   **Theca interna:** A highly vascularized inner layer of glandular cells.
    *   **Theca externa:** A fibrous outer capsule of connective tissue.

### 4. Tertiary Follicle (Antral Phase)
*   **Antrum Formation:** A fluid-filled cavity called the antrum appears within the mass of granulosa cells.
*   **Follicular Fluid:** The granulosa cells secrete a fluid rich in [[estrogen]], known as liquor folliculi, which fills the antrum.
*   **Receptor Upregulation:** Follicular estrogen increases the number of FSH receptors on the granulosa cells, making them highly sensitive to [[follicle-stimulating hormone]] (FSH).

### 5. Graafian Follicle (Mature Preovulatory Follicle)
*   **Size:** The fully mature [[Graafian follicle]] reaches a size of 10 to 20 mm.
*   **Dominance:** Usually, only one follicle achieves this stage and becomes the dominant follicle, while the others undergo programmed cell death (apoptosis) known as follicular atresia.
*   **Oocyte Position:** The oocyte is pushed to one side of the follicle and is surrounded by a mound of granulosa cells known as the cumulus oophorus. The innermost layer of these cells immediately surrounding the zona pellucida is called the corona radiata.

---

# Structure of a Mature Graafian Follicle

| Structure | Description & Function |
| :--- | :--- |
| **Theca externa** | The outermost fibrous connective tissue capsule that provides structural support to the follicle. |
| **Theca interna** | The vascularized inner layer that secretes [[androgens]] (like [[androstenedione]]) under the influence of [[luteinizing hormone]] ([[Luteinizing Hormone\|LH]]). |
| **Granulosa cells** | Cells lining the antrum that convert thecal androgens into estrogen via the enzyme aromatase under the influence of FSH. They also secrete [[inhibin]]. |
| **Antrum** | The central cavity filled with liquor folliculi, which contains high concentrations of estrogen, nutrients, and enzymes. |
| **Zona pellucida** | A tough, translucent glycoprotein membrane surrounding the oocyte, essential for sperm binding and preventing polyspermy during fertilization. |
| **Corona radiata** | The innermost layer of cumulus oophorus cells that directly surrounds the zona pellucida and provides vital proteins to the oocyte. |

---

# Hormonal Regulation of Follicular Growth

The growth and maturation of the ovarian follicle are tightly regulated by the [[hypothalamo-pituitary-ovarian axis]]. This mechanism is often referred to as the **Two-Cell, Two-Gonadotropin Theory**.

*   **Role of Luteinizing Hormone (LH):**
    *   Binds to receptors on the theca interna cells.
    *   Stimulates the production of androgens from [[cholesterol]].
*   **Role of Follicle-Stimulating Hormone (FSH):**
    *   Binds to receptors on the granulosa cells.
    *   Stimulates the conversion of thecal androgens into estrogen via aromatase activity.
    *   Promotes the proliferation of granulosa cells and the accumulation of liquor folliculi.
*   **Role of Estrogen:**
    *   Acts locally to increase FSH receptors on granulosa cells (positive feedback within the follicle).
    *   Systemically, rising levels of estrogen eventually trigger the [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] from the anterior pituitary, which is required for ovulation.
*   **Role of Inhibin:**
    *   Secreted by granulosa cells, it provides negative feedback to the anterior pituitary to selectively suppress FSH secretion, ensuring only the most sensitive (dominant) follicle survives.

> [!warning] Diagram Alert
> flowchart showing the two-cell, two-gonadotropin theory of estrogen synthesis in the ovarian follicle

> **Mnemonic for Follicular Stages:**
> **P**lease **P**rovide **S**ome **T**ertiary **G**raafian follicles!
> *   **P**rimordial
> *   **P**rimary
> *   **S**econdary
> *   **T**ertiary (Antral)
> *   **G**raafian (Mature)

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
