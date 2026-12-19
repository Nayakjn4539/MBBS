---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1029
---

# Progesterone

### Synthesis and Secretion of Progesterone
Progesterone is a C21 steroid hormone that plays a critical role in the female reproductive system, particularly in preparing the body for conception and maintaining pregnancy.

*   **Primary Sources:** 
    *   **Non-pregnant females:** Secreted mainly by the [[corpus luteum]] during the luteal phase of the [[menstrual cycle]].
    *   **Pregnant females:** Secreted by the corpus luteum in early pregnancy (stimulated by [[human chorionic gonadotropin]] or hCG), and later by the syncytiotrophoblast cells of the placenta.
    *   **Minor Sources:** Small amounts are produced by the ovarian follicles (theca and granulosa cells) and the [[adrenal cortex]].
*   **Biosynthesis:** Synthesized from circulating [[cholesterol]]. 
    *   Cholesterol â†’ Pregnenolone â†’ Progesterone.

> [!warning] Diagram Alert
> flowchart showing the steroidogenic pathway from cholesterol to progesterone and its subsequent metabolites

### Transport and Metabolism
*   **Transport in Blood:**
    *   **Free form:** 2% (Biologically active)
    *   **Bound to [[albumin]]:** 80%
    *   **Bound to corticosteroid-binding globulin (CBG):** 18%
*   **Metabolism:**
    *   Metabolized primarily in the liver.
    *   Reduced to pregnanediol.
    *   Conjugated with [[glucuronic acid]] to form water-soluble metabolites.
    *   Excreted by the kidneys into the urine. Urinary pregnanediol levels can be used as an index of progesterone secretion.

### Mechanism of Action
Like other steroid hormones, progesterone acts primarily through intracellular receptors:
1. Diffuses freely across the lipid [[cell membrane]] of target tissues.
2. Binds to specific nuclear receptors (Progesterone receptors).
3. The hormone-receptor complex acts as a transcription factor.
4. Alters DNA transcription to synthesize new [[Transcription|messenger RNA]] (mRNA).
5. New proteins are synthesized, leading to the designated physiological actions.

### Physiological Actions of Progesterone

| Target Organ/System | Physiological Effect of Progesterone |
| :--- | :--- |
| **Endometrium** | Promotes secretory changes during the second half of the menstrual cycle. Develops decidual cells to supply nutrition to the embryo. Has an antiestrogenic action, preventing excessive endometrial proliferation. |
| **Myometrium** | Decreases uterine contractility and reduces sensitivity to [[oxytocin]]. Acts to relax the uterus, preventing the expulsion of the implanted zygote. |
| **Cervix** | Produces thick, cellular, and acidic cervical mucus. Prevents sperm penetration. The characteristic estrogen-induced fern pattern disappears. |
| **[[Fallopian Tubes]]** | Induces secretory changes in the mucosal lining. Secretions provide vital nutrition and protection for the fertilized ovum as it travels to the uterus. |
| **[[Vagina]]** | Promotes proliferation of the vaginal epithelium and induces infiltration by [[Functions of Blood\|leukocytes]]. |
| **Mammary Glands** | Stimulates the proliferation and development of lobules and [[alveoli]] in the breast, preparing the tissue for [[Physiology of Lactation\|lactation]]. Causes fluid retention in subcutaneous tissue (breast swelling). |
| **Hypothalamus & Anterior Pituitary**| Exerts negative feedback inhibition on [[gonadotropin-releasing hormone]] (GnRH), [[luteinizing hormone]] (LH), and [[follicle-stimulating hormone]] (FSH) secretion. |
| **[[Examination of the Newborn#Respiratory System\|Respiratory System]]** | Stimulates the respiratory center, leading to increased [[alveolar ventilation]] and a reduction in alveolar PCO2. |
| **Temperature Regulation** | It is thermogenic. Increases [[basal body temperature]] by approximately 0.5Â°C immediately following [[ovulation]]. |

### Role of Progesterone in Pregnancy
Progesterone is the "hormone of pregnancy." Its primary functions to support a developing fetus include:
*   **Implantation Support:** Modifies the endometrium into the highly secretory decidua to nourish the early embryo.
*   **Uterine Quiescence:** Acts as a smooth muscle relaxant. By maintaining a hyperpolarized resting membrane potential in myometrial cells, it inhibits uterine contractions and prevents premature labor or abortion. 
*   **Immune Tolerance:** Thought to help prevent the maternal immune system from rejecting the genetically distinct fetus.
*   **Lactation Preparation:** Works synergistically with [[estrogen]], [[prolactin]], and human placental lactogen (hPL) to develop the secretory apparatus of the breast.

### Mnemonic to Remember Progesterone Functions

**PROGEST**
*   **P**regnancy maintenance (relaxes myometrium)
*   **R**espiratory stimulation (lowers PCO2)
*   **O**vulation indicator (increases basal body temperature)
*   **G**landular development (lobules and alveoli in breasts)
*   **E**ndometrial secretions (prepares for implantation)
*   **S**ecretions of cervix become thick (blocks sperm)
*   **T**ubal secretions increased (nourishes ovum)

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
