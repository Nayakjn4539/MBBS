---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 996
---

# Menarche

### Definition and Overview
Menarche refers to the very first menstrual period, marking a definitive milestone in female puberty. It indicates the maturation of the female reproductive system and the functional activation of the hypothalamo-pituitary-gonadal axis.

### Sequence of Events in Female Puberty
Female puberty progresses through a highly predictable sequence of physical and hormonal changes. Menarche is the final major physical milestone in this triad of development.

| Stage in Sequence | Medical Term | Description |
| :--- | :--- | :--- |
| **First** | [[Thelarche]] | The initial development of the breasts. |
| **Second** | [[Pubarche]] | The development of axillary and pubic hair. |
| **Third** | Menarche | The onset of the first menstrual period. |

> **Mnemonic for the sequence of female puberty:**
> **T**he **P**erfect **M**ilestone 
> (**T**helarche â†’ **P**ubarche â†’ **M**enarche)

### Hormonal Regulation of Menarche
The onset of menarche and puberty is governed by complex endocrine shifts:
*   **Adrenarche:** An early increase in the secretion of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] (such as [[dehydroepiandrosterone]]) sensitizes the hypothalamo-pituitary-gonadal axis for pubertal changes.
*   **Pulsatile GnRH Release:** The true trigger for puberty is the onset of pulsatile secretion of [[Gonadotropin-releasing hormone]] (GnRH) from the Adrenal Gland.
*   **Gonadotropin Secretion:** GnRH stimulates the anterior pituitary gland to secrete the [[gonadotropins]]: [[Follicle-stimulating hormone]] (FSH) and [[Luteinizing hormone]] (LH).
*   **Ovarian Response:** Between the ages of 7 and 10, a slow increase in [[estrogen]] and androgen secretion occurs, which then rises much more rapidly in the early teenage years, driving the physical changes that culminate in menarche.

> [!warning] Diagram Alert
> flowchart showing the hormonal regulation of the hypothalamo pituitary gonadal axis leading to menarche

### Characteristics of Early Menstrual Cycles
*   **Anovulation:** The initial menstrual periods following menarche are generally [[anovulatory cycles]] (menstruation occurs without the release of an ovum).
*   **Maturation:** Regular, predictable [[ovulation]] typically begins about one year after menarche once the hormonal feedback loops fully mature.

### Stages of Physical Maturation 
The physical progression leading up to menarche is closely tied to breast development, which occurs in five distinct stages:
1.  **Stage 1:** Preadolescence (no breast development).
2.  **Stage 2:** Appearance of breast buds.
3.  **Stage 3:** General elevation and enlargement of the breasts.
4.  **Stage 4:** Projection of the areolas above the breast contour.
5.  **Stage 5:** Fully developed adult breasts.

### Applied Physiology and Clinical Correlates
*   **Primary Amenorrhea:** A condition where [[menstruation]] (and thus menarche) has never occurred. This can be due to chromosomal abnormalities like [[Turner syndrome]] (associated with ovarian dysgenesis) or [[testicular feminization syndrome]].
*   **Precocious Puberty:** The abnormally early onset of pubertal changes and menarche. This can sometimes be caused by a hypothalamic tumor that results in the premature and excessive secretion of GnRH.
*   **Delayed Puberty:** Failure to reach menarche by the expected age. This can result from a lack of proper hormonal signals, such as an adrenocortical deficiency that deprives the body of the early sensitizing [[androgens]] needed for pubertal onset.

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
