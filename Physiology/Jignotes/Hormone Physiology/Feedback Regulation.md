---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 814
---

# Feedback Regulation

### Feedback Regulation in Hormone Physiology

Feedback regulation is the fundamental principle governing the endocrine system to maintain internal constancy or Functional Organization Of The Human Body And Control Of Internal Environment. It relies on the ability of the body to sense a change in a physiological parameter or hormone level and subsequently adjust the secretion of the corresponding Functional Organization Of The Human Body And Control Of Internal Environment to bring the system back to its set point. 

The control mechanisms that regulate [[hormone secretion]] operate almost exclusively on the feedback principle, which is divided into two broad categories: negative feedback and positive feedback.

> [!warning] Diagram Alert
> flowchart illustrating the basic concept of a feedback loop showing the stimulus sensor control center and effector response

---

### Negative Feedback Mechanism

Negative feedback is the most common regulatory mechanism in the human body. In this system, an increase in the concentration of a hormone or its biological effect intrinsically inhibits further production and secretion of that same hormone. 

#### 1. Simple Feedback Control
In a simple feedback control system, the endocrine cells that secrete the hormone also act as the sensor for the biological activity or the circulating metabolite regulated by the hormone.
*   **Mechanism:** When the biological effects of a hormone increase, the hormone secretion decreases appropriately. Conversely, when the target metabolite falls, hormone secretion increases.
*   **Example:** [[Insulin]] and [[Blood glucose homeostasis|blood glucose concentration]]. 
    *   The [[beta cells]] of the [[pancreas]] secrete insulin.
    *   Insulin acts on the liver and skeletal muscles to lower plasma glucose.
    *   The beta cells directly sense this decrease in plasma glucose and reduce their insulin secretion to maintain the glucose concentration within the normal physiological range.

#### 2. Hierarchical Feedback Control (Endocrine Axes)
More complex regulation is driven by an endocrine axis, which involves a three-tiered configuration linking the [[central nervous system]] to peripheral organs. 
*   **Tier 1 (Highest Level):** Hypothalamic neuroendocrine neurons secrete releasing hormones (or inhibiting hormones).
*   **Tier 2 (Intermediate Level):** Releasing hormones stimulate the anterior pituitary gland to secrete tropic hormones.
*   **Tier 3 (Peripheral Level):** Tropic hormones stimulate a peripheral endocrine gland (e.g., [[thyroid gland]], [[adrenal cortex]], or gonads) to secrete peripheral hormones (e.g., [[Thyroid Hormones|thyroid hormone]], [[cortisol]], or sex steroids).

**Mechanism of Hierarchical Negative Feedback:**
The peripherally produced hormones have pleiotropic actions on multiple cell types but also feed back to the higher centers. The primary feedback loop involves **feedback inhibition** of the pituitary tropic hormones and hypothalamic releasing hormones by the elevated peripheral hormone. 
*   **Long-loop negative feedback:** The peripheral hormone (e.g., cortisol) directly inhibits the Adrenal Gland and the anterior pituitary.
*   **Short-loop negative feedback:** The pituitary tropic hormone (e.g., [[Adrenocorticotropic Hormone|ACTH]]) inhibits the hypothalamus.

> [!warning] Diagram Alert
> diagram showing the 3 tier hypothalamo pituitary target gland axis and its negative feedback inhibition loops

---

### Positive Feedback Mechanism

Positive feedback is relatively rare in biological systems. In this mechanism, the biological action of a hormone stimulates additional secretion of that same hormone, creating a self-amplifying cascade. The cascade continues until an explosive physiological endpoint breaks the cycle.

#### Key Examples of Positive Feedback:
1.  **[[Ovulation]]:** 
    *   During the late follicular phase of the [[menstrual cycle]], a critical high level of [[estrogen]] from the dominant follicle stimulates a massive release of [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]).
    *   This creates the Luteinizing Hormone, which is an absolute requirement for follicular rupture and ovulation.
2.  **Parturition Reflex (Childbirth):** 
    *   Stretching of the uterine cervix by the fetal head stimulates the release of [[oxytocin]] from the posterior pituitary.
    *   Oxytocin causes vigorous contraction of the myometrium (uterine smooth muscle), which pushes the fetus further down, causing more cervical stretch, and thus more oxytocin secretion. The loop is broken upon the delivery of the fetus.
3.  **[[Milk Ejection Reflex]] (Lactation):**
    *   Suckling by the infant stimulates sensory receptors in the nipple, causing the release of oxytocin, which contracts myoepithelial cells and ejects milk, leading to continued suckling and continued oxytocin release.

> **Mnemonic for Positive Feedback:**
> **"LOP"** keeps the hormone levels going **UP**!
> **L** = LH surge
> **O** = Oxytocin in childbirth
> **P** = [[Prolactin]] & Oxytocin in lactation/suckling

---

### Up-Regulation and Down-Regulation of Receptors

Feedback mechanisms do not only alter hormone secretion; they also dynamically alter the target cell's responsiveness by modifying the number or affinity of hormone receptors.

*   **Down-regulation:** Prolonged exposure to a high concentration of a hormone decreases the number of active receptors on target cells (e.g., internalization or desensitization). This prevents cellular overstimulation.
*   **Up-regulation:** Low levels of a hormone, or the presence of a priming hormone, can increase the number of specific receptors, making the tissue more sensitive to the hormone when it is released.

---

### Comparison of Feedback Mechanisms

| Feature | Negative Feedback | Positive Feedback |
| :--- | :--- | :--- |
| **Primary Goal** | Maintain homeostasis (keep parameters within a narrow range) | Produce a rapid, explosive physiological event |
| **Response to Stimulus** | Reverses or turns off the original stimulus | Amplifies or enhances the original stimulus |
| **Prevalence in Body** | Most common (>99% of endocrine regulation) | Very rare |
| **Stability** | Highly stable | Unstable (requires an external event to break the loop) |
| **Classic Examples** | Insulin regulation of blood glucose; Thyroid hormone inhibiting [[Thyroid-Stimulating Hormone\|TSH]] | LH surge during ovulation; Oxytocin during [[parturition]] |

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
