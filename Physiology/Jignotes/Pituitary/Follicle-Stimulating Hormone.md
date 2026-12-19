---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 856
---

# Follicle-Stimulating Hormone

### **Source and Structure**
Follicle-Stimulating Hormone (FSH) is a glycoprotein hormone secreted by the [[gonadotropes]], which are basophil cells located in the anterior pituitary gland (adenohypophysis). 
* **Structural Subunits:** It consists of two polypeptide chains:
  * **Alpha subunit:** This subunit is identical and non-specific. It is shared across several glycoprotein hormones, including [[luteinizing hormone]] (LH), [[thyroid-stimulating hormone]] (TSH), and [[human chorionic gonadotropin]] (hCG). 
  * **Beta subunit:** This subunit is unique to FSH and confers its specific physiological activity and receptor binding specificity.

*Mnemonic to remember hormones sharing the identical alpha subunit:* **F**L**AT** **C**hampions (**F**SH, **L**H, **A**CTH- *wait, actually it's* **T**SH, and h**C**G. *Better mnemonic:* **F**ollicle, **L**uteinizing, **T**hyroid, **h**CG = **F**ast **L**ittle **T**wins & **h**CG).

### **Mechanism of Action**
FSH exerts its effects on target tissues by binding to specific [[G Proteins|G protein-coupled receptors]] on the cell membrane. 
* Binding activates the **adenylyl cyclase-cAMP pathway**.
* This leads to an increase in the intracellular second messenger **[[cyclic AMP]]** (cAMP), which subsequently activates protein kinases to trigger gene transcription and cellular responses.

### **Physiological Functions**
FSH plays a mandatory role in the reproductive systems of both sexes, primarily targeting the gonads.

#### **1. Functions in Females**
* **Follicular Growth:** Stimulates the development and maturation of the [[graafian follicle]] in the ovary during the proliferative phase of the [[menstrual cycle]].
* **Hormone Secretion:** Induces the [[granulosa cells]] of the ovarian follicles to secrete [[estrogen]].
* **Enzyme Activation:** Up-regulates the activity of the aromatase enzyme in the granulosa cells, which is required to convert androgens (supplied by neighboring theca cells) into estrogens.
* **Reproductive cycle:** Plays a central role in [[oogenesis]] (egg development).

#### **2. Functions in Males**
* **Sperm Production:** Acts directly on the [[Sertoli cells]] (nurse cells) within the seminiferous tubules of the testes to support and stimulate [[spermatogenesis]].
* **Protein Synthesis:** Stimulates the Sertoli cells to produce androgen-binding protein (ABP). ABP binds tightly to testosterone, maintaining a highly concentrated local environment of testosterone essential for sperm maturation.

| Feature | Follicle-Stimulating Hormone in Males | Follicle-Stimulating Hormone in Females |
| :--- | :--- | :--- |
| **Target Cells** | Sertoli cells (in testes) | Granulosa cells (in ovary) |
| **Primary Action** | Promotes spermatogenesis | Promotes graafian follicle maturation |
| **Protein/Hormone Induced**| Androgen-binding protein (ABP), [[inhibin]] | Estrogen, inhibin |

### **Regulation of Secretion**
The secretion of FSH is tightly controlled by the **Hypothalamo-Pituitary-Gonadal Axis** through both stimulatory and inhibitory feedback mechanisms.

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamo-Pituitary-Gonadal Axis highlighting the stimulatory effect of GnRH and the negative feedback loops of estrogen, testosterone, and inhibin on FSH secretion

* **Stimulation:** 
  * **[[Gonadotropin-releasing hormone]] (GnRH):** Secreted in a pulsatile manner from the Adrenal Gland, GnRH reaches the anterior pituitary via the hypophyseal portal system and stimulates the release of both FSH and LH.
  * **[[Feedback mechanism of the HPO axis#Activin|Activin]]:** A peptide hormone produced by the gonads that specifically stimulates FSH secretion.
* **Inhibition (Negative Feedback):**
  * **Inhibin:** Secreted by Sertoli cells in males and granulosa cells in females, inhibin provides direct negative feedback to the anterior pituitary to selectively suppress FSH secretion without affecting LH.
  * **Estrogen & [[Testosterone]]:** High circulating levels of these steroid hormones exert negative feedback on both the hypothalamus (decreasing GnRH pulses) and the anterior pituitary (decreasing FSH and LH sensitivity).

### **Applied Physiology / Clinical Significance**
* **[[Menopause]]:** In women between 40-50 years, the ovaries run out of functional follicles and fail to respond to gonadotropins. The subsequent drop in estrogen and inhibin removes negative feedback on the pituitary, resulting in markedly elevated blood levels of FSH and LH.
* **Hypogonadotropic Hypogonadism:** Conditions (like pituitary tumors or [[Kallmann syndrome]]) that destroy or impair the anterior pituitary or hypothalamus lead to decreased FSH secretion. This results in failure of gonadal function, presenting as infertility, [[amenorrhea]] in females, and loss of secondary sexual characteristics.
* **Oligospermia & Infertility:** Defective FSH secretion or Sertoli cell dysfunction can lead to decreased sperm counts and male infertility, typically accompanied by altered inhibin levels.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
