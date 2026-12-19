---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1028
---

# Estrogen

### TYPES OF ESTROGEN
Estrogen is a primary female sex hormone. In the normal non-pregnant female, it is secreted in significant quantities primarily by the [[ovaries]], with minute amounts secreted by the adrenal cortices. During pregnancy, the placenta also secretes large quantities.
The three naturally occurring forms in human plasma include:
1.  **17$\beta$-estradiol**: The most abundant and biologically active form, primarily secreted by the [[Granulosa cells]] of the ovarian follicles.
2.  **Estrone**: A weaker estrogen, mostly formed in peripheral tissues (like fat, liver, and muscle) from [[androgens]] secreted by the adrenal cortices and [[theca cells]].
3.  **Estriol**: A very weak estrogen, an oxidative product derived from 17$\beta$-estradiol and estrone mainly in the liver. It becomes highly prominent during pregnancy.

### SYNTHESIS AND REGULATION
The synthesis of Estrogen is classically described by the **Two-Cell, Two-Gonadotropin Model**.

> [!warning] Diagram Alert
> Two-cell, two-gonadotropin model of estrogen synthesis showing theca and granulosa cells, with LH and FSH actions

*   **Theca Cells**: Under the control of [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH), these cells produce androgens (such as [[androstenedione]]) from [[cholesterol]].
*   **Granulosa Cells**: The androgens diffuse from the theca cells into the adjacent Granulosa cells. Here, [[Follicle-Stimulating Hormone]] (FSH) stimulates the activity of the Aromatase enzyme (CYP19), which converts the androgens into Estrogen (17$\beta$-estradiol).

**Hormonal Feedback & Control**:
*   **Negative Feedback**: For most of the [[menstrual cycle]], Estrogen provides negative feedback on the [[Adrenal Gland\|hypothalamus]] to decrease [[Gonadotropin-Releasing Hormone|GnRH]] and on the anterior pituitary to decrease Luteinizing Hormone and FSH secretion.
*   **Positive Feedback**: Prior to [[ovulation]] (around days 12-14), persistently high levels of Estrogen trigger a switch to positive feedback, causing a massive release of LH (the Luteinizing Hormone) which is required for follicular rupture and ovulation.

### TRANSPORT & METABOLISM
*   **Free Form**: Only **2%** of Estrogen circulates in the free, biologically active form.
*   **Protein Bound**: 
    *   **60%** is bound non-specifically to [[Albumin]].
    *   **38%** is tightly bound to Gonadal steroid-binding globulin (GBG or SHBG).
*   **Metabolism**: Estrogen is metabolized in the liver to glucuronide and sulfate conjugates, which are subsequently excreted in the bile and urine.

### MECHANISM OF ACTION
Because it is a steroid hormone, Estrogen is lipid-soluble and diffuses easily across the cell membrane.
1.  Binds to specific nuclear receptors in the target cell's cytoplasm or nucleus. 
    *   **Estrogen Receptor $\alpha$ (ER$\alpha$)**: Found primarily in the [[uterus]], kidneys, liver, and [[heart]].
    *   **Estrogen Receptor $\beta$ (ER$\beta$)**: Found primarily in the ovaries, prostate, [[Anantomical development of lungs|lungs]], [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and [[central nervous system]].
2.  The receptor-hormone complex forms homodimers or heterodimers and binds to specific DNA sequences (hormone response elements).
3.  Facilitates gene transcription $\rightarrow$ mRNA generation $\rightarrow$ synthesis of new proteins $\rightarrow$ physiological actions.

### PHYSIOLOGICAL ACTIONS OF ESTROGEN

| Target Organ / System | Specific Physiological Actions |
| :--- | :--- |
| **Ovary** | Stimulates the growth, proliferation, and maturation of the ovarian follicle. |
| **Uterus** | Increases size, vascularity, and blood flow of the uterus.<br>Stimulates endometrial proliferation (the [[proliferative phase]] of the menstrual cycle).<br>Increases sensitivity of the myometrium to [[Oxytocin]] (vital during [[parturition]]). |
| **[[Fallopian Tubes]]** | Causes proliferation of epithelial cells.<br>Increases the activity and beating of cilia to propel the ovum toward the uterus. |
| **Cervix** | Cervical secretions become thin, alkaline, and elastic (can be stretched into threads, a property called *Spinnbarkeit*).<br>Produces a characteristic fern pattern when dried on a slide. These changes facilitate sperm penetration and survival. |
| **[[Vagina]]** | Causes proliferation and cornification of the vaginal epithelium, increasing resistance to trauma and infection. |
| **Breasts** | Stimulates ductal growth and branching ([[mammogenesis]]).<br>Promotes enlargement of breasts through fat deposition and stromal development. |
| **Bone** | Highly anabolic: increases osteoblastic activity and induces [[apoptosis]] of [[osteoclasts]].<br>Accelerates fusion of the epiphyseal plates in long bones (halting longitudinal growth after puberty).<br>*Deficiency after [[menopause]] leads to [[osteoporosis]].* |
| **Metabolism & Fat** | Increases overall protein synthesis.<br>Drives fat deposition in female-specific patterns (subcutaneous tissue, breasts, buttocks, and thighs).<br>Causes mild retention of [[sodium]] and water. |
| **Cardiovascular & Liver** | Increases expression of LDL receptors in the liver, lowering plasma cholesterol levels.<br>Increases [[Nitric Oxide]] (NO) production, promoting vasodilation.<br>Inhibits [[Platelets\|platelet aggregation]]. *These effects are highly protective against [[atherosclerosis]].* |
| **CNS / Psyche** | Increases libido (sexual drive).<br>Exerts a neuroprotective action by inhibiting neuronal cell death. |

#### Mnemonic for Estrogen Functions: **GROWTH**
*   **G**rowth of ovarian follicle and endometrium
*   **R**eceptors for Oxytocin upregulated in uterus
*   **O**steoblast stimulation & Osteoclast inhibition (bone protection)
*   **W**ater and sodium retention
*   **T**hin, elastic cervical mucus (Spinnbarkeit)
*   **H**igh libido and Hormonal feedback (Positive & Negative)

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
