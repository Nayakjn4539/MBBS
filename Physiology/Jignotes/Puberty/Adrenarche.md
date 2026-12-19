---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 997
---

# Adrenarche

### **Overview of Adrenarche**
*   **Adrenarche** is a critical early biochemical event in male puberty characterized by an increased secretion of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] from the adrenal gland.
*   It corresponds to the preadolescent phase (Tanner Stage 1), occurring *before* any visible enlargement of the [[external genitalia]] (such as the penis, scrotum, and testes) or the initial appearance of pubic hair. 

### **Key Hormones Involved**
*   The primary hormone responsible for this phase is **[[dehydroepiandrosterone]] (DHEA)**.
*   These [[androgens]] are synthesized and secreted specifically from the [[zona reticularis]] of the [[adrenal cortex]].

### **Physiological Role and Mechanisms**
The onset of adrenarche acts as a primary hormonal trigger that initiates the cascade of male puberty:
1.  **Maturation of the Brain:** DHEA secreted from the adrenal gland plays a crucial role in the functional maturation of hypothalamic neurons.
2.  **Activation of the Axis:** This neuronal maturation leads to the onset of the pulsatile secretion of [[gonadotropin-releasing hormone]] (GnRH). The pulsatile nature of GnRH is mandatory for initiating true central puberty (gonadarche).
3.  **Sensitization of the System:** The early surge of adrenal androgens sensitizes the entire hypothalamo-pituitary-gonadal axis to subsequent pubertal changes.
4.  **Gonadal Sensitization:** These hormones directly sensitize the gonads (testes) to begin their own massive secretion of sex hormones (like [[testosterone]]) later in puberty.

> [!warning] Diagram Alert
> Flowchart demonstrating the role of adrenal DHEA in the maturation of hypothalamic neurons, leading to pulsatile GnRH release and subsequent activation of the hypothalamo-pituitary-gonadal axis

### **Physical Manifestations**
While the onset of adrenarche itself is a biochemical event that begins before outward physical changes occur, the sustained secretion of these adrenal androgens is responsible for specific secondary sex characteristics as puberty progresses:
*   **Hair Growth:** It specifically stimulates the growth of ambisexual hairs, which primarily include axillary hair and pubic hair.
*   *Diagnostic Clue:* Even in conditions of male [[Erectile Dysfunction|hypogonadism]] (such as eunuchoidism) where testicular androgens are lacking, sparse pubic hair (often in a female pattern) and axillary hair may still develop solely due to this intact adrenocortical androgen secretion.

### **Clinical Significance**

| Condition | Pathophysiological Impact | Clinical Features |
| :--- | :--- | :--- |
| **Adrenocortical deficiency** | Lack of adrenal androgens (like DHEA) fails to adequately sensitize the hypothalamo-pituitary-gonadal axis and gonads. | Results in [[delayed puberty]] or complete dysfunction of the typical pubertal sequence. |
| **Male Hypogonadism** | Lack of testosterone production from the testes, but normal adrenal gland function. | Patients remain tall with small external genitalia, but *still develop* sparse pubic hair and axillary hair because adrenarche functions independently of gonadarche. |

### **Mnemonic**
To remember the key roles and features of Adrenarche, use the mnemonic **DHEA**:
*   **D**evelopment of axillary hair and pubic hair
*   **H**ypothalamic neuron maturation
*   **E**arly stage of puberty (Tanner Stage 1)
*   **A**xis sensitization (hypothalamo-pituitary-gonadal axis)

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
