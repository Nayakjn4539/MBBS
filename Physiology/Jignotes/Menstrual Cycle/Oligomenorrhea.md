---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1048
---

# Oligomenorrhea

### Definition and Overview
**Oligomenorrhea** is a clinical term defining an irregular and decreased frequency of the menstrual cycle. Clinically, it is characterized by a woman experiencing only **5 to 9 cycles per year**. It is a manifestation of an underlying disruption in the normal hypothalamic-pituitary-ovarian axis, often related to anovulation or delayed [[ovulation]].

> [!warning] Diagram Alert
> Flowchart demonstrating the hypothalamic-pituitary-ovarian axis and the points of disruption that lead to oligomenorrhea and anovulation

### Pathophysiology
The normal menstrual cycle relies on a highly coordinated pulsatile release of hormones. Disruptions at any level can prolong the follicular phase, delaying ovulation and thus spacing out the frequency of [[menstruation]].
*   **Hypothalamus Level:** Altered pulse frequency of [[Gonadotropin-Releasing Hormone]] (GnRH).
*   **Anterior Pituitary Level:** Inadequate or inappropriate release of [[Follicle-Stimulating Hormone]] (FSH) and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH).
*   **Ovary Level:** Failure of the [[Graafian follicle]] to mature and rupture in a timely manner.

### Etiology (Causes)
While the provided texts outline several specific reproductive disruptors, additional standard medical knowledge completes the differential diagnosis for oligomenorrhea.

*Please note: The explicit detailing of Polycystic Ovary Syndrome (PCOS), thyroid dysfunction, and excessive exercise as primary causes of oligomenorrhea is standard medical knowledge not fully detailed in the given sources. You may want to independently verify this information.*

1. *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] and Prolactinoma:** Excess [[prolactin]] secretion from pituitary adenomas suppresses [[gonadotropins]]. Elevated prolactin inhibits GnRH secretion, subsequently decreasing FSH and Luteinizing Hormone levels, leading to oligomenorrhea, [[amenorrhea]], and galactorrhea.
2. **Hypothalamic Diseases:** Conditions that alter neuronal activity and neurotransmitters in the brain can disrupt GnRH pulses.
3. **Emotional Stimuli and Stress:** Severe environmental changes or stress can alter brain neurotransmitters and inhibit the reproductive axis.
4. **[[Anorexia Nervosa]] / Extreme Weight Loss:** Significant weight loss or eating disorders disrupt the hypothalamic-pituitary axis, often stopping or spacing out menstrual cycles.
5. **Pituitary Disorders & Systemic Diseases:** Insufficiency or tumors affecting pituitary function alter the hormonal cascade required for a normal cycle.
6. **Primary Ovarian Disorders:** Premature ovarian failure or diminished ovarian reserve.
7. **[[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (PCOS) *(Outside Knowledge)*:** The most common endocrine cause of oligomenorrhea, characterized by hyperandrogenism and polycystic ovaries. 
8. **Thyroid Dysfunction *(Outside Knowledge)*:** Both[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] and[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]] severely impact menstrual regularity.

### Clinical Evaluation and Diagnostics
When investigating the cause of oligomenorrhea, the goal is to evaluate the functional status of the hypothalamic-pituitary-ovarian axis and check for anovulation.

| Diagnostic Test | Physiological Rationale |
| :--- | :--- |
| **[[Basal Body Temperature]] (BBT)** | Charting oral or rectal temperature to detect the 0.5Â°C biphasic shift caused by [[progesterone]]; its absence indicates anovulation. |
| **Serum Hormonal Assays** | Measurement of serum LH, FSH, [[estrogen]], progesterone, and prolactin to pinpoint the exact level of endocrine disruption. |
| **Ultrasound (Follicular Study)** | To visualize the ovary, measure follicle size, and confirm if ovulation is occurring. |
| **[[Endometrial Biopsy]]** | Assesses the secretory pattern of the endometrium to confirm prior ovulation or evaluate endometrial thickness. |
| **Cervical Mucus Examination** | Evaluates the loss of [[spinnbarkeit]] (elasticity) and fern pattern, which normally disappear in the postovulatory phase due to progesterone. |

### Medical Management
Treatment is heavily dictated by the underlying etiology:
*   **For Hyperprolactinemia:** Use of dopamine agonists (which inhibit prolactin release) or surgical removal of the prolactinoma.
*   **Hormonal Regulation:** Administration of [[Oral Contraceptive Pills]] (OCPs) containing synthetic estrogen and progesterone to artificially regulate the cycle, provide regular withdrawal bleeding, and protect the endometrium from hyperplasia.
*   **Lifestyle Modifications:** For stress or weight-related oligomenorrhea, counseling, psychiatric support, and nutritional rehabilitation are essential.
*   **Fertility Treatments:** If the patient desires pregnancy, ovulation induction agents (like clomiphene or exogenous gonadotropins) may be required to overcome the anovulation.

### Helpful Mnemonic
To remember the common causes of **OLIGO**menorrhea:
*   **O**varies (PCOS, premature ovarian failure)
*   **L**ow weight (Anorexia nervosa)
*   **I**ncreased prolactin (Prolactinoma)
*   **G**lands (Thyroid or Pituitary disorders)
*   **O**ver-stressed (Emotional/physical stress)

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
