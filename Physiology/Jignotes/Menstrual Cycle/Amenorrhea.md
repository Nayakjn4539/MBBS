---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1046
---
# Amenorrhea

Amenorrhea is defined as the absence or cessation of the menstrual cycle and menstrual bleeding. It is broadly classified into two main categories based on the onset and history of [[menstruation]].

#### Classification of Amenorrhea

##### 1. [[Primary Amenorrhea]]
Condition where menstruation has never occurred in a female by the age of puberty (typically 11-15 years). 
*   **Physiological Causes:** 
    *   **Before Puberty:** Primordial follicles remain inactive. High levels of [[inhibin]] lead to decreased gonadotrophins ([[Follicle-Stimulating Hormone|FSH]] and [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]), resulting in no [[ovulation]] and no menstruation.
*   **Pathological Causes:**
    *   **[[Turner Syndrome]] (Gonadal Dysgenesis / 45, XO):** Chromosomal abnormality leading to ovarian dysgenesis, lack of sexual maturation, short stature, and webbed neck.
    *   **[[Testicular Feminization Syndrome]] ([[Androgen Insensitivity Syndrome]]):** Genetic disorder (46, XY) where the fetus is insensitive to [[androgens]]. Patients appear female externally but lack a developed [[uterus]] and have immature seminiferous tubules instead of [[ovaries]].

##### 2. [[Secondary Amenorrhea]]
Condition where the menstrual cycle stops in a woman who previously had normal, regular menstrual cycles.

*   **Physiological Causes:**
    *   **Pregnancy:** This is the **most common cause** of secondary amenorrhea. *Clinical maxim: Secondary amenorrhea should be considered due to pregnancy until proven otherwise.* 
        *   *Mechanism:* Elevated [[Human Chorionic Gonadotropin]] (hCG) $\rightarrow$ inhibits [[Gonadotropin-Releasing Hormone]] (GnRH) $\rightarrow$ decreases Follicle-Stimulating Hormone (FSH) and Luteinizing Hormone (LH) $\rightarrow$ arrests ovulation and menstruation.
    *   **[[Lactational Amenorrhea]]:** Occurs during breastfeeding and is an effective [[Human Immunodeficiency Virus#Contraception|contraception]] method for the first 3-5 months.
        *   *Mechanism:* Suckling stimulus $\rightarrow$ increases [[Prolactin]] $\rightarrow$ suppresses GnRH secretion $\rightarrow$ decreases FSH and LH $\rightarrow$ no ovulation.
    *   **[[Menopause]]:** Normal cessation of menstruation occurring typically between 40-50 years due to the depletion of ovarian follicles and decreased [[estrogen]] and [[progesterone]] production.

*   **Pathological Causes:**
    *   **Hypothalamic Amenorrhea:** Emotional stress, changes in environment, or severe weight loss (e.g., [[Anorexia nervosa]]).
        *   *Mechanism:* Excess opioid activity in the Adrenal Gland slows down the frequency of GnRH pulses. (Note: Administration of the opioid blocker [[naltrexone]] can increase GnRH pulse frequency).
    *   **Pituitary Disorders:** 
        *   *[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] / Prolactinoma:** A [[pituitary adenoma]] secreting excess prolactin. It suppresses gonadotrophin production, leading to a triad of amenorrhea, galactorrhea (inappropriate milk secretion), and infertility (often called Chiari-Frommel syndrome or Galactorrhea-Amenorrhea syndrome).
        *   **Sheehan's Syndrome:** Postpartum pituitary infarction caused by severe [[hypovolemic shock]] from [[postpartum hemorrhage]]. Leads to generalize[[Hypopituitarism]]]].
    *   **Primary Ovarian Disorders:** Premature ovarian failure or [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]] (Polycystic Ovarian Syndrome).
    *   **Systemic Diseases:** Severe systemic illnesses or severe [[Immunization during illness#Malnutrition|malnutrition]].

---

#### Key Hormonal Pathways in Amenorrhea

| Condition | Primary Hormonal Defect | Downstream Effect | Result |
| :--- | :--- | :--- | :--- |
| **Pregnancy** | $\uparrow$ hCG | $\downarrow$ GnRH, $\downarrow$ FSH, $\downarrow$ LH | No shedding of endometrium |
| **Lactation** | $\uparrow$ Prolactin | $\downarrow$ GnRH, $\downarrow$ FSH, $\downarrow$ LH | Lactational amenorrhea |
| **Prolactinoma** | Pathological $\uparrow$ Prolactin | $\downarrow$ GnRH pulses | Anovulation & Amenorrhea |
| **Pre-puberty** | $\uparrow$ Inhibin | $\downarrow$ Gonadotrophins | Inactive primordial follicles |

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamic-Pituitary-Ovarian axis and the specific points of inhibition by Prolactin, hCG, and Opioids leading to secondary amenorrhea

---

#### Mnemonic for Causes of Secondary Amenorrhea
Remember the word **STOP**:
*   **S**tress / Systemic disease (Hypothalamic suppression, Anorexia nervosa)
*   **T**umors (Prolactinoma, Pituitary adenomas)
*   **O**vary issues (Premature ovarian failure, PCOS)
*   **P**regnancy / Prolactin (Lactation)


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
