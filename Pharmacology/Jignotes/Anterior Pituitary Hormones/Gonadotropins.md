---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 233
---
# Gonadotropins

Gonadotropins are complex glycoprotein hormones synthesized and secreted by the gonadotroph cells of the Anterior Pituitary Gland. They are essential for the regulation of reproduction, gametogenesis, and gonadal steroidogenesis in both males and females. 

The two principal gonadotropins are:
1. **[[Follicle-Stimulating Hormone]] (FSH)**
2. **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH)**, also referred to as Interstitial Cell-Stimulating Hormone (ICSH) in males.

---

#### 1. Physiological Roles

The actions of gonadotropins differ significantly between sexes, acting on specific target cells within the [[ovaries]] and testes. 

| Hormone | Target in Males | Function in Males | Target in Females | Function in Females |
| :--- | :--- | :--- | :--- | :--- |
| **Follicle-Stimulating Hormone (FSH)** | [[Sertoli cells]] (Testes) | Promotes [[spermatogenesis]] and maintains integrity of seminiferous tubules; produces [[Inhibin]]. | [[Granulosa cells]] (Ovaries) | Stimulates folliculogenesis (maturation of ovarian follicles) and [[estrogen]] synthesis. |
| **Luteinizing Hormone (LH)** | [[Leydig cells]] (Testes) | Stimulates the secretion of [[androgens]], primarily [[testosterone]]. | [[Theca cells]] and [[Corpus luteum]] (Ovaries) | Triggers the [[Luteinizing Hormone\|LH surge]] inducing [[ovulation]]; maintains the corpus luteum to secrete [[progesterone]]. |

> **Mnemonic for Gonadotropin Targets in Males:**
> *   **FSH** stimulates **S**ertoli cells for **S**permatogenesis.
> *   **LH** stimulates **L**eydig cells.

---

#### 2. Regulation of Secretion 

The release of gonadotropins is stringently controlled by the **Hypothalamic-Pituitary-Gonadal axis (HPG axis)**.

*   **Stimulation:** Synthesized and released in response to pulsatile secretion of [[Gonadotropin-Releasing Hormone]] (GnRH) from the Hypothalamus. *Continuous* (non-pulsatile) administration of GnRH actually leads to receptor down-regulation and *decreases* gonadotropin release.
*   **Negative Feedback:** 
    *   **Males:** Testosterone inhibits GnRH and LH. Inhibin (from Sertoli cells) specifically inhibits FSH.
    *   **Females:** Estrogen and progesterone exert negative feedback for most of the menstrual cycle. Inhibin inhibits FSH.
*   **Positive Feedback (Females only):** Just before ovulation, sustained high levels of estrogen trigger a positive feedback loop, causing the massive LH surge required for ovulation.

> [!warning] Diagram Alert
> flowchart showing the hypothalamic-pituitary-gonadal axis including gnrh stimulation and both negative and positive feedback loops mediated by sex steroids and inhibin

---

#### 3. Pharmacological Preparations 

Exogenous gonadotropins and related agents are used clinically to mimic endogenous hormone activity. 

*   **Menotropins (Human Menopausal Gonadotropins / hMG):** Extracted from the urine of postmenopausal women. Contains varying mixtures of both FSH and LH activity.
*   **Urofollitropin:** Highly purified preparation of human FSH extracted from the urine of postmenopausal women, with almost no LH activity.
*   **Recombinant Preparations:** 
    *   *Recombinant FSH:* Follitropin alfa and Follitropin beta.
    *   *Recombinant LH:* Lutropin alfa.
*   **[[Human Chorionic Gonadotropin]] (hCG):** A placental hormone extracted from the urine of pregnant women or produced via recombinant DNA technology (Choriogonadotropin alfa). hCG shares an identical alpha subunit with LH and binds directly to LH receptors, mimicking the physiological effects of LH.

---

#### 4. Clinical Indications

1.  **Female Infertility & Ovulation Induction:** Used in combination protocols. Follitropin or Menotropins are given to stimulate follicular growth. Once follicles are mature, a single large dose of hCG is administered to mimic the LH surge and trigger ovulation.
2.  **Male Infertility:** Used to treat hypogonadotropic hypogonadism. hCG is given first to stimulate Leydig cells to produce testosterone. Following this, Follitropin or Menotropins are added to stimulate Sertoli cells and induce spermatogenesis.
3.  **[[Cryptorchidism]]:** hCG is occasionally used in prepubertal boys to induce testicular descent if there is no anatomical obstruction.

---

#### 5. Drugs Modulating Gonadotropin Secretion

Instead of giving gonadotropins directly, therapies often target the GnRH receptors in the anterior pituitary to control endogenous FSH and LH release.

**A. [[GnRH Agonists]]**
*   **Examples:** Leuprolide, Goserelin, Nafarelin, Histrelin, Triptorelin.
*   **Mechanism:** When administered continuously (e.g., depot injections), they initially cause a transient surge of gonadotropins (a "flare"), followed by severe down-regulation and desensitization of GnRH receptors. This leads to a profound drop in FSH/LH, causing a state of **medical castration**.
*   **Uses:** Prostate cancer, [[Endometriosis]], Uterine fibroids, and [[Precocious puberty]].

> **Mnemonic for GnRH Agonists:**
> **L**eaping **G**onads **N**ever **H**ave **T**rouble 
> (Leuprolide, Goserelin, Nafarelin, Histrelin, Triptorelin)

**B. [[GnRH Antagonists]]**
*   **Examples:** Ganirelix, Cetrorelix, Degarelix.
*   **Mechanism:** Competitively block GnRH receptors in the anterior pituitary. They produce an immediate drop in FSH and LH without the initial "flare" seen with agonists.
*   **Uses:** Prevention of premature LH surge during controlled ovarian hyperstimulation for in vitro fertilization (IVF), and treatment of advanced Prostate cancer (e.g., Degarelix).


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
