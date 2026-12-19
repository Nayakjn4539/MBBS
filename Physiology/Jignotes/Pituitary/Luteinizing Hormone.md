---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 857
---

# Luteinizing Hormone

### [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH)

**Luteinizing Hormone** is a critical peptide hormone that regulates the reproductive system in both males and females. It is part of the Hypothalamic-Pituitary-Gonadal axis.

#### Source and Structure
*   **Source:** Secreted by the basophilic cells of the anterior pituitary (also known as the [[adenohypophysis]]). Specifically, it is produced by cells known as [[gonadotropes]], which account for about 20% of the total secretory cells in the anterior pituitary gland.
*   **Chemical Nature:** It is a glycoprotein hormone. 
*   **Subunit Structure:** It consists of two polypeptide chains:
    *   **Alpha subunit (Î±-subunit):** Identical to the alpha subunit found in [[Follicle-stimulating hormone]] (FSH), [[Thyroid-stimulating hormone]] (TSH), and [[Human chorionic gonadotropin]] (hCG).
    *   **Beta subunit (Î²-subunit):** Unique to LH and confers its specific biological activity and receptor specificity. 

#### Mechanism of Action
LH binds to specific membrane receptors on the surface of its target cells. This binding activates the **Adenylyl cyclase-cAMP pathway**, leading to an increase in intracellular [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]]), which acts as a second messenger to trigger downstream protein phosphorylation and cellular responses (such as [[steroidogenesis]]).

#### Regulation of Secretion
The secretion of LH is primarily controlled by the Adrenal Gland and by feedback mechanisms from the gonads.

*   **Hypothalamic Control:** The hypothalamus secretes [[Gonadotropin-releasing hormone]] (GnRH) in a pulsatile manner, which travels through the hypothalamo-hypophyseal portal vessels to stimulate the anterior pituitary to release LH (and FSH).
*   **Feedback Mechanism in Males:** [[Testosterone]] secreted by the testes exerts a **negative feedback** on both the hypothalamus (decreasing GnRH release) and the anterior pituitary (decreasing LH release).
*   **Feedback Mechanism in Females:**
    *   **Negative Feedback:** During most of the [[menstrual cycle]], circulating [[estrogen]] and [[progesterone]] inhibit LH secretion.
    *   **Positive Feedback:** Just before ovulation, a sustained, high level of estrogen exerts a positive feedback effect on the anterior pituitary, causing a massive release of LH known as the **Luteinizing Hormone**.

> [!warning] Diagram Alert
> Flowchart illustrating the Hypothalamic-Pituitary-Gonadal axis showing GnRH release, LH/FSH stimulation, and negative/positive feedback loops from testosterone, estrogen, and progesterone

#### Physiological Functions

| Target Organ/System | Functions in Females | Functions in Males |
| :--- | :--- | :--- |
| **Target Cells** | Theca interna cells, [[Granulosa cells]], [[Corpus luteum]] | [[Leydig cells]] (Interstitial cells) |
| **Primary Action** | **[[Ovulation]]:** The LH surge triggers the rupture of the [[Graafian follicle]] and the release of the ovum.<br><br>**Luteinization:** Helps form and maintain the corpus luteum after ovulation.<br><br>**Steroidogenesis:** Stimulates the corpus luteum to secrete progesterone and estrogen. Also acts on theca interna cells to produce [[androgens]] (which are later converted to estrogens). | **Testosterone Production:** Acts directly on the Leydig cells to stimulate the synthesis and secretion of testosterone.<br><br>**[[Spermatogenesis]]:** Indirectly promotes sperm development because high local levels of testosterone are required for spermatogenesis. |

#### Clinical and Applied Aspects
*   **Ovulation Prediction:** Because the LH surge occurs 24-36 hours prior to ovulation, the detection of elevated LH levels in the urine is the physiological basis for over-the-counter ovulation predictor kits.
*   **Hypogonadism:** Decreased LH levels (due to pituitary or hypothalamic failure) lead to hypogonadotropic hypogonadism, characterized by low testosterone in men (causing impotency and lack of secondary sex characteristics) and [[amenorrhea]] in women.
*   **[[Menopause]]:** Ovarian failure leads to a dramatic drop in estrogen and progesterone. Due to the loss of negative feedback, blood levels of LH (and especially FSH) become significantly elevated.

> **ðŸ’¡ Mnemonic for LH Functions:**
> Remember the **L**'s of **LH**:
> In Males: **L**H stimulates **L**eydig cells to release testosterone.
> In Females: **L**H causes **L**uteinization (formation of the corpus **L**uteum) and triggers the **L**H surge for ovulation.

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
