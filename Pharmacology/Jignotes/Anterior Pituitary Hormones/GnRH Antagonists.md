---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 235
---

# GnRH Antagonists

### Gonadotropin-Releasing Hormone Antagonists (GnRH Antagonists)

> [!warning] Diagram Alert
> mechanism of action of gnrh antagonists versus agonists on the anterior pituitary gland and corresponding sex hormone levels

#### Overview and Mechanism of Action
* **Target Site:** GnRH antagonists bind competitively to the GnRH receptors located on the gonadotroph cells of the anterior pituitary gland. 
* **Physiological Effect:** By blocking these receptors, they induce an immediate, dose-dependent inhibition of the secretion of [[luteinizing hormone]] (LH) and [[follicle-stimulating hormone]] (FSH).
* **Absence of Flare Phenomenon:** Unlike continuous administration of [[GnRH agonists]] (which initially cause a transient surge or "flare" in [[gonadotropins]] and sex steroids before inducing receptor down-regulation), GnRH antagonists immediately suppress the hypothalamic-pituitary-gonadal axis without any initial stimulatory phase. 

#### Key Drugs in the Class
The drugs in this class share the common suffix **"-relix"**.
* **Degarelix**: Administered via subcutaneous injection, primarily utilized in oncology.
* **Ganirelix**: Administered via subcutaneous injection, primarily utilized in reproductive medicine.
* **Cetrorelix**: Administered via subcutaneous injection, primarily utilized in reproductive medicine.

*Mnemonic for GnRH Antagonists:*
**"Antagonists RELaX the pituitary"** -> All end in **-relix** (Ganirelix, Cetrorelix, Degarelix).

#### Clinical Indications
**1. Advanced Prostate Cancer**
* **Drug used:** Degarelix
* **Rationale:** The growth of prostate cancer is highly dependent on [[androgens]] like [[testosterone]]. Degarelix induces rapid and profound androgen deprivation therapy (ADT).
* **Advantage over agonists:** Because there is no initial testosterone flare, it prevents the transient worsening of clinical symptoms (e.g., bone pain, spinal cord compression, or obstructive bladder symptoms) that commonly occurs when initiating GnRH agonists like leuprolide or goserelin. It also bypasses the need for concurrent androgen receptor antagonist therapy during the first few weeks of treatment.

**2. Controlled Ovarian Hyperstimulation in In Vitro Fertilization (IVF)**
* **Drugs used:** Ganirelix, Cetrorelix
* **Rationale:** Used during [[assisted reproductive technology]] cycles to suppress endogenous pituitary function. They specifically prevent a premature [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]], thereby avoiding premature [[ovulation]] before the mature oocytes can be retrieved for fertilization.

**3. Hormone-Dependent Cancers and Conditions**
* Can also be utilized in the management of severe [[endometriosis]] or uterine fibroids, delaying or preventing recurrence by keeping [[estrogen]] levels suppressed.

#### Adverse Effects
The adverse effects of GnRH antagonists largely stem from the profound and rapid suppression of sex hormones (medical [[Erectile Dysfunction|hypogonadism]]).

* **In Men (due to androgen deprivation):**
  * Vasomotor instability (e.g., hot flashes)
  * Decreased libido and impotence / erectile dysfunction
  * [[Gynecomastia]]
  * [[Osteoporosis]] and increased risk of skeletal fractures
  * Weight gain, decreased muscle mass, and decreased insulin sensitivity
  * Small but significant increased risk of coronary heart disease and [[diabetes mellitus]]

* **In Women (due to hypoestrogenism):**
  * Menopausal symptoms (e.g., hot flashes, vaginal dryness)
  * Headache and nausea

* **General Effects:**
  * Injection site reactions (erythema, swelling, and pain) are relatively common for all agents in this class.

#### Comparison: GnRH Agonists vs. GnRH Antagonists

| Feature | GnRH Agonists | GnRH Antagonists |
| :--- | :--- | :--- |
| **Examples** | Leuprolide, Goserelin, Triptorelin | Degarelix, Cetrorelix, Ganirelix |
| **Initial Mechanism** | Stimulates GnRH receptors | Blocks GnRH receptors |
| **Initial Effect (Days 1-14)** | Causes "flare" (surge in [[Luteinizing Hormone\|LH]], [[Follicle-Stimulating Hormone\|FSH]], testosterone, estrogen) | Immediate suppression of LH, FSH, and sex hormones |
| **Long-term Effect** | Receptor down-regulation and desensitization | Competitive receptor blockade |
| **Need for Antiandrogen** | Required initially to block flare symptoms in prostate cancer | Not required |
| **Onset of Suppression** | Delayed (takes 3-4 weeks) | Immediate (within hours to days) |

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
