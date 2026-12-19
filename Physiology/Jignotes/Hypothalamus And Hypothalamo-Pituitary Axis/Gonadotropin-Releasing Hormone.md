---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 836
---

# Gonadotropin-Releasing Hormone

### Synthesis and Source
* **Origin**: Gonadotropin-releasing hormone ([[Gonadotropin-Releasing Hormone|GnRH]]) is a peptide hormone synthesized by parvicellular neurosecretory neurons. 
* **Location**: The cell bodies of these neurons are primarily located in the **medial preoptic area** of the **Adrenal Gland**.
* **Embryological Development**: GnRH neurons originate in the nose (olfactory placode) during fetal development and migrate upward along the olfactory nerves, through the brain, and into the hypothalamus.
* **Alternative Name**: Also known as **Luteinizing hormone-releasing hormone (LHRH)**.
* **Genetic Regulation**: The expression and function of GnRH neurons are heavily regulated by the transcription factor **steroidogenic factor-1 (SF-1)**.

### Transport
* After synthesis, GnRH is transported down the axons and stored in nerve endings located in the **median eminence** of the hypothalamus.
* Upon stimulation, it is released into the primary capillary plexus and travels directly to the **anterior pituitary gland** (adenohypophysis) via the **hypothalamo-hypophyseal portal vessels**. 

### Functions and Mechanism of Action
* **Target Cells**: GnRH binds to specific GnRH receptors on **[[gonadotropes]]** in the anterior pituitary.
* **Second Messenger**: According to physiological models, GnRH receptor activation leads to an increase in intracellular **[[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System|cAMP]])** formation, which drives its downstream effects. 
* **Primary Action**: It stimulates the synthesis and secretion of the two major **[[gonadotropins]]**:
  1. **[[Follicle-stimulating hormone]] (FSH)**
  2. **[[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]])**

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamo-pituitary-gonadal axis, showing GnRH release from the hypothalamus, its transport via portal vessels, stimulation of anterior pituitary gonadotropes, release of FSH and LH, and the subsequent negative feedback from gonadal steroids.

### Pattern of Secretion (Pulsatility)
The timing and rhythm of GnRH release are critical for its physiological function:
* **Episodic Bursts**: GnRH is normally secreted in highly regulated episodic bursts (pulses). These bursts correspond directly with the circhoral peaks of LH secretion.
* **Physiological Requirement**: Pulsatile secretion (e.g., one pulse per hour) is strictly essential for maintaining the normal secretion of gonadotropins. 
* **Continuous Infusion Effect**: If GnRH is present continuously rather than in pulses, the receptors on the anterior pituitary undergo profound **down-regulation**. This causes the secretion of both LH and FSH to decline to zero, effectively shutting down the gonadal axis.

### Regulation
GnRH is the central driver of the **hypothalamo-pituitary-gonadal axis**, which relies on feedback loops to maintain homeostasis:
* **In Males**: **[[Testosterone]]** (produced by **[[Leydig cells]]** of the testes) exerts a **[[Feedback Regulation#Negative Feedback Mechanism|negative feedback mechanism]]** on the hypothalamus, directly inhibiting the release of GnRH.
* **In Females**: Ovarian steroids (**[[estrogen]]** and **[[progesterone]]**) modulate GnRH release. They exert negative feedback during most of the menstrual cycle, but estrogen creates a critical positive feedback loop that triggers the massive LH surge required for ovulation.

### Applied Physiology and Clinical Significance
* **[[Kallmann Syndrome]]**: A congenital condition characterized by **hypogonadotropic hypogonadism** (failure of gonadal maturation due to low gonadotropins) combined with a loss of the sense of smell (**[[anosmia]]** or **hyposmia**). 
  * *Pathophysiology*: Caused by a genetic mutation (often the KALIG1 gene on the X chromosome) that prevents the normal embryological migration of GnRH neurons from the olfactory placode to the hypothalamus.
* **[[Precocious Puberty]]**: Certain hypothalamic tumors can cause premature and excessive secretion of GnRH, leading to abnormally early sexual maturation in children.
* **Clinical Use of GnRH Analogs**: Long-acting synthetic GnRH analogs are utilized therapeutically to provide continuous (non-pulsatile) stimulation to the pituitary. This purposefully induces receptor down-regulation, shutting off gonadotropin release. This "medical castration" is highly effective in treating hormone-dependent conditions such as prostate cancer, endometriosis, and precocious puberty.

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
