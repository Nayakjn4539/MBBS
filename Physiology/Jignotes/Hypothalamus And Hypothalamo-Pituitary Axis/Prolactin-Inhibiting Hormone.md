---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 840
---

# Prolactin-Inhibiting Hormone

### Prolactin-Inhibiting Hormone (PIH)

**Synonyms:** [[Dopamine Precursor - Levodopa|Dopamine]], Prolactin-Inhibiting Factor (PIF)

**Source and Neural Pathway**
*   **Site of Synthesis:** PIH is predominantly synthesized in the [[arcuate nucleus]] and periventricular nuclei of the Adrenal Gland.
*   **Pathway:** Secreted via the **tuberoinfundibular system** (dopaminergic neurons) whose nerve fibers terminate in the median eminence. 
*   **Transport:** From the median eminence, it enters the **[[hypothalamo-hypophyseal portal system]]** and is carried directly to the anterior pituitary gland (adenohypophysis).

**Mechanism of Action**
*   **Target Cells:** PIH primarily acts on **lactotrophs** (also known as mammotrophs or carminophils) located in the anterior pituitary.
*   **Action:** It exerts a profound *inhibitory* effect on both the synthesis and secretion of **[[prolactin]]**. 

**Unique Feature of Prolactin Regulation**
Unlike most [[anterior pituitary hormones]] (which are primarily *stimulated* by the hypothalamus), prolactin secretion is predominantly under **tonic inhibition** by Prolactin-Inhibiting Hormone. 
*   **Effect of Stalk Transection:** If the pituitary stalk is severed or the hypothalamo-hypophyseal portal system is blocked, the secretion of all other anterior pituitary hormones (e.g., [[Growth Hormone]], Thyroid Stimulating Hormone) drastically *decreases*. However, the secretion of prolactin significantly **increases** because the tonic inhibition by dopamine is removed.

**Regulation and Feedback Mechanism**
*   **Negative Feedback Loop:** Prolactin controls its own secretion through a short-loop negative feedback mechanism. Elevated levels of circulating prolactin stimulate the hypothalamus to increase the secretion of dopamine (PIH) into the median eminence, which in turn suppresses further prolactin release.
*   **Inhibitory Factors (Decreased PIH):** 
    *   **Suckling reflex / Nursing:** Stimulating the mechanoreceptors in the nipple generates neural signals that *inhibit* dopamine secretion in the median eminence. This removal of inhibition causes a rapid surge in prolactin secretion, facilitating [[lactogenesis]] and milk production.
    *   **Other Inhibitors of PIH:** [[Estrogen]] (during pregnancy), stress, and sleep also decrease PIH activity, allowing prolactin levels to rise.

> [!warning] Diagram Alert
> flowchart showing the neuroendocrine reflex of suckling inhibiting dopamine release from the hypothalamus, leading to increased prolactin secretion from the anterior pituitary

**Clinical Physiology and Applied Aspects**

*   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] & Galactorrhea:** 
    *   Excessive prolactin secretion can occur due to a prolactinoma (a lactotroph adenoma), hypothalamic damage, or pituitary stalk compression (which blocks PIH delivery).
    *   **Symptoms:** Causes galactorrhea (inappropriate milk secretion), [[amenorrhea]] in women, and impotence / [[Erectile Dysfunction|hypogonadism]] in men. High prolactin suppresses the secretion of [[Gonadotropin-Releasing Hormone]] (GnRH), leading to reduced [[Follicle-Stimulating Hormone]] (FSH) and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH).
*   **Pharmacological Modulation:**
    *   **Dopamine agonists:** Drugs like **[[bromocriptine]]** mimic PIH and strongly inhibit prolactin secretion. They are the first-line treatment for hyperprolactinemia and prolactinomas.
    *   **Dopamine antagonists:** Prescription drugs that block dopamine receptors (such as the antipsychotics **haloperidol** and **phenothiazines**) remove the tonic inhibition of lactotrophs. As an adverse effect, these medications frequently cause drug-induced hyperprolactinemia.
*   **[[Lactational Amenorrhea]]:** The continuous suppression of dopamine and elevated prolactin during exclusive breastfeeding suppresses GnRH and [[gonadotropins]], often preventing [[ovulation]] and acting as a natural (though unreliable) contraceptive.

> **Mnemonic:** 
> **D**opamine **D**ownregulates **P**rolactin (**DDP**). 
> Remember that the **H**ypothalamus **H**alts **P**rolactin!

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
