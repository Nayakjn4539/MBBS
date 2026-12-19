---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 894
---

# Zona Reticularis
The zona reticularis is the innermost layer of the [[adrenal cortex]], lying just deep to the [[zona fasciculata]] and immediately surrounding the [[adrenal medulla]]. It is primarily responsible for the synthesis and secretion of adrenal sex steroids, known as [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]].

**Mnemonic for Adrenal Cortex Zones and their products:**
**"GFR - Salt, Sugar, Sex"**
*   **G**lomerulosa = Salt ([[Mineralocorticoids]] / [[Aldosterone]])
*   **F**asciculata = Sugar ([[Glucocorticoids]] / [[Cortisol]])
*   **R**eticularis = Sex (Adrenal Androgens)

#### **Hormones Secreted**
The zona reticularis secretes weak [[androgens]]:
*   **[[Dehydroepiandrosterone]] (DHEA)**
*   **Dehydroepiandrosterone sulfate (DHEAS)**
*   **[[Androstenedione]]**
*   Small amounts of cortisol and [[estrogens]] may also be produced in this layer, although the primary glucocorticoid source remains the zona fasciculata.

#### **Synthesis Pathway**
Hormone synthesis in the zona reticularis utilizes [[cholesterol]] as the primary precursor molecule. 
1.  **Cholesterol** is converted to **Pregnenolone** by the enzyme [[cholesterol desmolase]] (a rate-limiting step stimulated by [[Adrenocorticotropic Hormone|ACTH]]).
2.  Pregnenolone is converted to **17-Hydroxypregnenolone** by the enzyme **17-alpha-hydroxylase**.
3.  17-Hydroxypregnenolone is then converted to **Dehydroepiandrosterone (DHEA)** by the enzyme **17,20-lyase**.
4.  DHEA can be further converted into **Androstenedione**.
5.  Once released into the circulation, these weak androgens can be converted into more potent androgens, such as **[[Testosterone]]**, or into **Estrogens** (like Estradiol) in peripheral target tissues.

> [!warning] Diagram Alert
> Flowchart showing the biosynthetic pathway of adrenal androgens from cholesterol in the zona reticularis, highlighting key enzymes like 17-alpha-hydroxylase and 17,20-lyase

#### **Regulation of Secretion**
*   **Adrenocorticotropic hormone (ACTH):** The secretion of adrenal androgens from the zona reticularis is primarily regulated and stimulated by ACTH, which is released from the anterior pituitary gland. 
*   Unlike cortisol, the adrenal androgens do not exert a strong negative feedback effect on the secretion of ACTH or [[Corticotropin-releasing hormone]] (CRH).

#### **Physiological Functions**
While the adrenal androgens (DHEA and androstenedione) possess only a fraction of the biological activity of testicular testosterone, they play significant roles in specific physiological processes:
*   **In Males:** Testicular secretion of testosterone far outweighs the contribution of adrenal androgens, making the physiological role of the zona reticularis relatively minor in adult males.
*   **In Females:** The zona reticularis serves as a major source of circulating androgens. They are crucial for:
    *   The development of **axillary and pubic hair** during puberty (a process known as adrenarche).
    *   The maintenance of **libido** (sexual drive).
*   **Peripheral Conversion:** They serve as prohormones that are peripherally converted to active testosterone and estrogens to fulfill various cellular roles across different tissues.

#### **Applied Physiology & Clinical Aspects**
*   **Adrenogenital Syndrome (Virilization):** This condition occurs due to an excessive secretion of adrenal androgens. It is most commonly caused by a congenital deficiency of specific adrenal enzymes, notably **21-beta-hydroxylase** or **11-beta-hydroxylase**. 
    *   *Pathophysiology:* The enzymatic block prevents the normal synthesis of cortisol and aldosterone. The lack of cortisol removes the negative feedback inhibition on the pituitary gland, leading to a massive hypersecretion of ACTH. This excess ACTH aggressively stimulates the adrenal cortex, shunting all accumulated steroidogenic precursors into the unblocked androgen synthesis pathway within the zona reticularis.
    *   *Clinical Features:* In females, this leads to **virilization**, which can present with ambiguous genitalia at birth, hirsutism (excessive hair growth), deepening of the voice, and an enlarged clitoris. In prepubertal males, it causes precocious pseudopuberty (early development of secondary sexual characteristics without corresponding testicular enlargement).
*   **Adrenal Tumors:** Androgen-secreting tumors localized to the zona reticularis can also cause virilizing syndromes independent of ACTH stimulation.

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
