---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 234
---

# GnRH Agonists

### **Gonadotropin-Releasing Hormone (GnRH) Agonists**

Gonadotropin-releasing hormone (GnRH) agonists are synthetic analogs of the endogenous hypothalamic hormone [[Gonadotropin-Releasing Hormone|GnRH]]. While their name implies stimulation, their primary clinical utility lies in their ability to suppress the anterior pituitary secretion of [[gonadotropins]] when given continuously, thereby reducing the production of gonadal sex steroids ([[testosterone]] and [[estrogen]]).

#### **Mechanism of Action**
The action of GnRH agonists is highly dependent on the pattern of administration:
*   **Initial Phase (The "Flare" Effect):** Upon initial administration, these drugs act exactly like endogenous GnRH. They stimulate the GnRH receptors on the anterior pituitary gland, causing a transient, rapid release of [[luteinizing hormone]] (LH) and [[follicle-stimulating hormone]] (FSH). This leads to an initial surge in gonadal steroid production (increased testosterone and estrogen) lasting for about 1 to 2 weeks.
*   **Delayed Phase (Receptor Downregulation):** Unlike physiological GnRH, which is secreted in a pulsatile manner, therapeutic GnRH agonists are administered continuously (often via depot formulations). Continuous exposure leads to **desensitization and downregulation** of the GnRH receptors on the anterior pituitary.
*   **Ultimate Result:** By 3 to 4 weeks of continuous therapy, the secretion of [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] and FSH is almost completely blocked. This leads to a profound drop in sex hormone levels, creating a reversible state of [[Erectile Dysfunction\|hypogonadism]] (often referred to as "medical castration").

> [!warning] Diagram Alert
> Flowchart illustrating the biphasic mechanism of GnRH agonists: Initial receptor stimulation causing LH/FSH surge -> Continuous exposure -> Receptor downregulation -> Suppression of LH/FSH and sex steroids

#### **Examples of GnRH Agonists**
These drugs can usually be identified by the suffix **"-relin"** or **"-lide"**:
*   Leuprolide
*   Goserelin
*   Triptorelin
*   Nafarelin
*   Histrelin
*   Buserelin
*   Deslorelin

#### **Therapeutic Uses (Indications)**
GnRH agonists are used in conditions where suppression of sex hormones is therapeutically beneficial. 

**Mnemonic to remember uses: "PEP BF"**
*   **P** - Prostate Cancer (Advanced/Metastatic)
*   **E** - [[Endometriosis]]
*   **P** - [[Precocious Puberty]]
*   **B** - [[Breast Cancer]]
*   **F** - Fibroids (Uterine)

*   **Advanced Prostate Carcinoma:** Used for androgen deprivation therapy. Because tumor cells are often androgen-dependent, lowering testosterone levels halts tumor progression.
*   **Precocious Puberty:** Used in children to suppress early sexual maturation and premature closure of the epiphyseal plates.
*   **Endometriosis and Uterine Fibroids:** Induces a temporary menopausal state, depriving these estrogen-dependent lesions of hormonal stimulation, leading to shrinkage and symptom relief.
*   **Breast Cancer:** Used in selected cases of hormone-responsive [[breast carcinoma]] in premenopausal women.
*   **Infertility Treatment (Assisted Reproductive Technology):** Used in controlled ovarian hyperstimulation protocols to suppress the endogenous Luteinizing Hormone before exogenous gonadotropins are administered.

#### **Adverse Effects**
The adverse effects are largely predictable and relate to the initial hormone surge followed by profound hormone deficiency.

*   **Tumor Flare Reaction:** During the initial 1-2 weeks of therapy, the surge in testosterone or estrogen can exacerbate disease symptoms. In metastatic prostate cancer, this can manifest as increased bone pain or worsened urinary obstruction. 
    *   *Clinical Pearl:* To prevent this flare, an antiandrogen (e.g., flutamide or bicalutamide) is often co-administered for the first few weeks of therapy.
*   **Symptoms of Hypogonadism:**
    *   **In Females:** Symptoms mimicking [[menopause]], including hot flushes, vaginal dryness, [[Sweating Mechanism|sweating]], and decreased libido. Prolonged use (usually >6 months) carries a significant risk of [[osteoporosis]] and bone mineral density loss.
    *   **In Males:** [[Erectile dysfunction]], decreased libido, loss of muscle mass, [[gynecomastia]], and fatigue.
*   **Other common effects:** Headaches, mood changes, and depression.

#### **Dosage Forms and Routes of Administration**
To achieve the continuous exposure required for receptor downregulation, these drugs are formulated for sustained delivery:
| Drug | Common Dosage Forms/Routes |
| :--- | :--- |
| **Goserelin**, **Histrelin** | Subcutaneous implant |
| **Triptorelin**, **Deslorelin** | Intramuscular depot injection |
| **Nafarelin**, **Buserelin** | Intranasal spray |
| **Leuprolide** | Intravenous injection, Subcutaneous injection, Depot formulations |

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
