---
status: pending
tags: []
subject: Physiology
topic: Pituitary
up: 849
---

# Prolactin

### Source, Structure, and Synthesis
*   **Source:** Prolactin is a peptide hormone synthesized and secreted by lactotrophs (also known as mammotrophs or carminophils) located in the anterior pituitary gland (pars distalis). These cells constitute approximately 10-30% of the total secretory cells of the anterior pituitary. 
*   **Structure:** It is a 199-amino acid single-chain protein. It shares structural homology with [[growth hormone]] (GH) and human placental lactogen (hPL).
*   **Synthesis Steps:** Synthesized on the rough endoplasmic reticulum as a larger precursor: Preprolactin $\rightarrow$ Proprolactin $\rightarrow$ Prolactin.

### Mechanism of Action
Prolactin acts via cell membrane receptors that belong to the cytokine receptor family. 
*   Binding of the hormone to the prolactin receptor leads to receptor dimerization.
*   This activates the intracellular JAK/STAT signaling pathway (Janus kinase / Signal Transducer and Activator of Transcription).
*   Phosphorylated STAT proteins migrate to the nucleus to trigger DNA transcription and subsequent protein synthesis (e.g., casein and lipid production for milk).

> [!warning] Diagram Alert
> JAK-STAT signaling pathway depicting prolactin binding to cell membrane receptors, activating JAK, phosphorylating STAT, and translocating to the nucleus for mRNA transcription of milk proteins

### Regulation of Secretion
Unlike other [[anterior pituitary hormones]], prolactin is unique because it is primarily under **tonic inhibitory control** by the Adrenal Gland. If the [[hypothalamo-hypophyseal portal system]] or pituitary stalk is severed, prolactin secretion *increases* while all other anterior pituitary hormones decrease.

| Stimulatory Factors | Inhibitory Factors |
| :--- | :--- |
| **[[Thyrotropin-releasing hormone]] (TRH)** | **[[Dopamine Precursor - Levodopa\|Dopamine]]** (Primary [[Prolactin-inhibiting hormone]] or PIH) |
| Prolactin releasing factor (PRF) | [[Somatostatin]] |
| [[Oxytocin]] | |
| Neurotensin | |
| Sensory input (Suckling reflex, cry of the baby) | |
| [[Estrogen]] and [[Progesterone]] (primer effect) | |

**Neuroendocrine Reflex (Suckling Reflex):**
1. Baby suckling stimulates mechanoreceptors in the nipple.
2. Sensory input travels to the hypothalamus.
3. Inhibition of dopamine-secreting neurons in the tuberoinfundibular system (arcuate nucleus).
4. Removal of dopamine inhibition leads to a surge in prolactin secretion from the anterior pituitary, promoting [[lactogenesis]].

> [!warning] Diagram Alert
> Neuroendocrine reflex showing afferent sensory pathways from the breast nipple to the hypothalamus, subsequent inhibition of dopamine, and efferent release of prolactin from the anterior pituitary

### Physiological Actions
**1. Actions in Females:**
*   **[[Mammogenesis]]:** Promotes the growth and development of the lobulo-alveolar system in the breast during pregnancy (along with estrogen and progesterone).
*   **Lactogenesis:** Initiates milk secretion in breasts previously primed by estrogen and progesterone. After parturition, the sudden drop in these placental hormones allows the lactogenic effect of prolactin to manifest fully.
*   **Inhibition of the Ovarian Cycle:** High levels of prolactin suppress [[gonadotropin-releasing hormone]] (GnRH) from the hypothalamus, leading to decreased [[follicle-stimulating hormone]] (FSH) and [[luteinizing hormone]] (LH). This causes [[lactational amenorrhea]] and anovulation, acting as a natural contraceptive during active breastfeeding.

**2. Actions in Males:**
*   Normally has little physiological role.
*   In large doses/pathological excess, it decreases [[spermatogenesis]], suppresses [[gonadotropins]], and causes impotency, [[Erectile Dysfunction|hypogonadism]], and [[gynecomastia]].

**3. General/Systemic Actions:**
*   Responsible for maternal behavior towards the newborn.
*   Stimulates [[erythropoiesis]].
*   Promotes differentiation of [[T lymphocytes]] (immunological function).
*   Acts synergistically with placental growth hormone to promote fetal growth.

### Applied Physiology: Hyperprolactinemia
**[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]** is the excessive secretion of prolactin. 

**Causes:**
*   Prolactinoma (prolactin-secreting [[pituitary adenoma]]).
*   Hypothalamic damage or pituitary stalk section (loss of dopamine inhibition).
*   Drug-induced: Dopamine antagonists (e.g., haloperidol, phenothiazines, antipsychotics) or GI motility drugs like [[cisapride]].

**Clinical Features:**
*   **In females:** Galactorrhea (inappropriate milk secretion), [[amenorrhea]], and infertility. The combination of pituitary tumor causing these signs is specifically termed **Chiari-Frommel syndrome** (or Galactorrhea-Amenorrhea syndrome).
*   **In males:** Gynecomastia, impotency, and infertility (due to suppression of spermatogenesis).

**Management:**
*   Administration of **dopamine agonists** (e.g., [[bromocriptine]], cabergoline) to suppress prolactin secretion.
*   Withdrawal of offending pharmacological agents.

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
