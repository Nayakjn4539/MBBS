---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 848
---

# Lactotropes

### Lactotropes (Mammotropes)

Lactotropes, also known as **mammotropes** or **carminophils**, are specialized endocrine cells located in the anterior pituitary gland (pars distalis). They are primarily responsible for the synthesis and secretion of the hormone **[[Prolactin]]**. 

#### Histology and Morphology
* **Cell Type:** They belong to the class of acidophils (specifically carminophils), meaning they stain strongly with acidic dyes. 
* **Abundance:** They account for **10% to 30%** of the total secretory cells in the anterior pituitary.
* **Proliferation:** The number and size of lactotropes undergo significant hyperplasia (enlargement) during pregnancy and [[Physiology of Lactation|lactation]], driven by high levels of circulating [[estrogen]].

> [!warning] Diagram Alert
> Histological section of the anterior pituitary showing acidophils, basophils, and chromophobes

#### Hormone Synthesis and Secretion
* **Hormone Produced:** Prolactin.
* **Precursor Pathway:** Synthesized as a larger precursor: **Preprolactin** â†’ **Proprolactin** â†’ **Prolactin**.
* **Mechanism of Action:** Prolactin exerts its effects on target tissues via specific cell membrane receptors linked to the **[[JAK-STAT pathway]]**.

#### Regulation of Lactotropes
The secretion of prolactin by lactotropes is unique among [[anterior pituitary hormones]] because it is primarily under **tonic inhibitory control** by the Adrenal Gland.

**Factors Inhibiting Prolactin Secretion:**
* **[[Dopamine Precursor - Levodopa|Dopamine]]** (Prolactin-Inhibiting Hormone / PIH): The primary inhibitor, secreted by the hypothalamus.
* **[[Somatostatin]]**

**Factors Stimulating Prolactin Secretion:**
* **Prolactin-releasing factor (PRF)**
* **[[Thyrotropin-releasing hormone]] (TRH)**
* **[[Oxytocin]]** and **Neurotensin**
* **Sensory Input:** The act of suckling (stimulating mechanoreceptors in the nipple) or the cry of a baby.

> [!warning] Diagram Alert
> Flowchart demonstrating the hypothalamic-pituitary regulation of lactotropes via dopamine inhibition and TRH/suckling stimulation

#### Physiological Effects of Prolactin
The prolactin secreted by lactotropes has multiple widespread effects:
1. **[[Lactogenesis]] (Milk Secretion):** Stimulates milk production in the alveoli of breasts that have been previously primed by estrogen and [[progesterone]].
2. **Reproductive Suppression:** In lactating women, it suppresses the secretion of [[gonadotropins]] (FSH and LH), leading to the inhibition of the [[menstrual cycle]] and [[ovulation]] (a condition known as **[[lactational amenorrhea]]**).
3. **Male Reproduction:** In men, extremely large doses of prolactin can decrease [[spermatogenesis]] and cause impotency.
4. **Other Functions:** 
   * Stimulates [[erythropoiesis]] (RBC production).
   * Promotes maternal behavior towards the newborn.
   * Aids in the differentiation of T lymphocytes (immunological function).
   * Contributes to fetal growth when acting along with placental growth hormone.

#### Clinical Significance
* **Prolactinoma (Hyperprolactinemia):** A benign tumor (adenoma) of the lactotropes causing excess secretion of prolactin. 
  * **In Females:** Excess prolactin suppresses [[Gonadotropin-Releasing Hormone|GnRH]], leading to decreased [[Follicle-Stimulating Hormone|FSH]] and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]. This presents as **[[amenorrhea]]** (absence of menstruation), **galactorrhea** (inappropriate milk secretion), and infertility.
  * **In Males:** High levels cause decreased spermatogenesis, impotency, [[Erectile Dysfunction|hypogonadism]], and [[gynecomastia]].
* **Chiari-Frommel syndrome:** A condition characterized by continuous secretion of milk (galactorrhea) and lack of menstruation (amenorrhea) in the absence of a recent pregnancy, often due to excess prolactin secretion.
* **Pituitary Stalk Interruption:** Damage or severing of the pituitary stalk disrupts the delivery of dopamine from the hypothalamus to the lactotropes. Because lactotropes are under tonic inhibition, this disruption uniquely causes an *increase* in prolactin secretion, while all other anterior pituitary hormones decrease.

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
