---
status: pending
tags: []
subject: Gynaecology
topic: Ovulatioon And Menstruation Physiology
up: 22
Date: 2026-10-02
Time: 10:14
video link:
---
# Hypothalamo-pituitary-ovarian axis

### Hypothalamo-Pituitary-Ovarian (HPO) Axis
The female reproductive system is regulated by a complex, neuroendocrine interaction between the Adrenal Gland, the anterior [[pituitary gland]], and the [[ovaries]]. This axis orchestrates the menstrual cycle, ovulation, and preparation of the endometrium for implantation.
### 1. The Hypothalamus
The hypothalamus is the primary control center located at the base of the brain. It acts as a transducer, converting neural signals into hormonal output.
*   **Anatomy:** It is situated above the optic chiasm and below the third ventricle. The [[arcuate nucleus]] is the primary site of hormone production.
*   **Hormone:** It secretes [[Gonadotropin-releasing hormone]] (GnRH), a decapeptide.
*   **Secretion Pattern (Pulsatile Nature):**
    *   GnRH is secreted in a **pulsatile manner**. This is critical for function.
    *   **Continuous release** of GnRH leads to **down-regulation** (desensitization) of pituitary receptors, shutting down the axis.
    *   **Pulsatile release** leads to **up-regulation** (priming) of receptors.
    *   **Pulse Frequency:**
        *   **Fast pulses:** Favor [[Luteinizing hormone]] (LH) secretion.
        *   **Slow pulses:** Favor [[Follicle-stimulating hormone]] (FSH) secretion.
*   **Transport:** GnRH reaches the anterior pituitary via the **hypophyseal portal vessels** (it does not enter systemic circulation in significant amounts).

> [!warning] Diagram Alert
> Diagram showing the hypophyseal portal system connecting the hypothalamus to the anterior pituitary
![Hypophyseal portal system](https://teachmeanatomy.info/wp-content/uploads/The-Hypothalamo-hypophysial-Portal-System.jpg)

**Regulation of GnRH:**
*   **Stimulatory:** Norepinephrine.
*   **Inhibitory:** [[Dopamine Precursor - Levodopa|Dopamine]], Endorphins/Opioids.
### 2. The Anterior Pituitary (Adenohypophysis
The anterior pituitary responds to GnRH by synthesizing and secreting gonadotropins.
*   **Cells:** Gonadotrophs (basophilic cells) secrete the hormones.
*   **Hormones:**
    1.  **Follicle-stimulating hormone (FSH)**
    2.  **Luteinizing hormone (LH)**
*   **Structure:** Both are glycoproteins consisting of two subunits:
    *   **Alpha ($\alpha$) subunit:** Identical in FSH, LH, [[Thyroid-stimulating hormone]] (TSH), and [[Human chorionic gonadotropin]] (hCG).
    *   **Beta ($\beta$) subunit:** Unique to each hormone; provides biological specificity.

**Functions of Gonadotropins:**

| Hormone | Target Cells in Ovary | Primary Action |
| :--- | :--- | :--- |
| **FSH** | [[Granulosa cells]] | Stimulates follicular growth, induces aromatase enzyme activity (estrogen production), and induces LH receptors. |
| **LH** | [[Theca cells]] & Granulosa cells | Stimulates androgen production in theca cells; triggers ovulation (LH surge); maintains the [[corpus luteum]]. |

---

### 3. The Ovary (The Target Organ
The ovaries have a dual function: gametogenesis (production of ova) and steroidogenesis (production of hormones).

#### A. Two-Cell, Two-Gonadotropin Theory
Steroid hormone production requires the cooperation of two cell types controlled by the two gonadotropins.
1.  **Theca Cells (LH driven):**
    *   LH stimulates theca cells to take up cholesterol and convert it into **Androgens** (Androstenedione and Testosterone).
    *   Theca cells lack the aromatase enzyme, so they cannot produce estrogen directly.
2.  **Granulosa Cells (FSH driven):**
    *   Androgens diffuse from theca cells into granulosa cells.
    *   FSH stimulates the **aromatase** enzyme in granulosa cells.
    *   Aromatase converts androgens into **[[Estrogens]]** (Estradiol).

> [!warning] Diagram Alert
> Flowchart of the Two-Cell Two-Gonadotropin theory showing LH acting on Theca cells to make androgens, which move to Granulosa cells where FSH converts them to Estrogen
```mermaid
graph TD
    %% 1. Establish the clean downward lines from the parent node
    AP["Anterior Pituitary Gland"] --> LH_Branch["LH Action on Theca Cells"]
    AP --> FSH_Branch["FSH Action on Granulosa Cells"]

    %% 2. Force strict vertical stacking using invisible links
    LH_Branch ~~~ FSH_Branch

    %% LH Pathway in Theca Cells
    LH_Branch --> Theca_Rec["LH Binds to LH Receptors on Theca Cells"]
    Theca_Rec --> Cholesterol_Conv["Cholesterol is Converted to Androgens"]
    Cholesterol_Conv --> Androgens["Androgens Produced (Androstenedione & Testosterone)"]

    %% Transfer of Androgens between Cells
    Androgens -->|"Diffusion across Basement Membrane"| Granulosa_Entry["Androgens Enter Granulosa Cells"]

    %% FSH Pathway in Granulosa Cells
    FSH_Branch --> FSH_Rec["FSH Binds to FSH Receptors on Granulosa Cells"]
    FSH_Rec --> Aromatase_Ind["FSH Stimulates Aromatase Enzyme (CYP19)"]

    %% Conversion to Estrogen
    Granulosa_Entry --> Conversion["Aromatase Converts Androgens to Estrogen"]
    Aromatase_Ind --> Conversion
    Conversion --> Estrogen["Estrogen Produced (17β-Estradiol)"]
```
#### B. Ovarian Peptides
*   **[[Inhibin]]:**
    *   Secreted by granulosa cells.
    *   **Inhibin B:** Secreted by the dominant follicle in the follicular phase.
    *   **Inhibin A:** Secreted by the corpus luteum in the luteal phase.
    *   **Function:** Selectively inhibits FSH secretion (negative feedback).
*   **[[Feedback mechanism of the HPO axis#Activin|Activin]]:** Stimulates FSH secretion.

---

### 4. Feedback Mechanisms
The axis is regulated by feedback loops involving ovarian steroids (Estrogen and Progesterone) and peptides.
**Types of Feedback:**
1.  **Long Loop:** Ovarian hormones acting on the Hypothalamus or Pituitary.
2.  **Short Loop:** Pituitary hormones (LH/FSH) acting on the Hypothalamus.
3.  **Ultra-Short Loop:** Autocrine/paracrine regulation within the same gland (e.g., GnRH on GnRH neurons).

**Key Regulatory Phases:**
*   **Negative Feedback (Most of the Cycle):**
    *   Low levels of **Estradiol** and **Inhibin** suppress FSH secretion.
    *   This prevents the recruitment of too many follicles (selection of the dominant follicle).
*   **Positive Feedback (Mid-Cycle/Ovulation):**
    *   When the dominant follicle matures, it secretes high levels of Estradiol.
    *   **Critical Titer and Time:** When Estradiol levels exceed **200 pg/mL** for approximately **48 hours**.
    *   This switch causes the pituitary to release a massive burst of LH (and a smaller FSH surge).
    *   **[[LH Surge]]:** Triggers ovulation.
### 5. HPO Axis Changes During the Menstrual Cycle

**1. Follicular Phase:**
*   **Hypothalamus/Pituitary:** Pulsatile GnRH $\rightarrow$ FSH release.
*   **Ovary:** FSH stimulates a cohort of follicles. The dominant follicle emerges and produces rising Estrogen.
*   **Feedback:** Rising Estrogen + Inhibin B $\rightarrow$ Negative feedback on FSH (FSH levels fall, starving less mature follicles so they undergo atresia).

**2. Ovulation:**
*   **Trigger:** High Estrogen from the mature follicle triggers **Positive Feedback**.
*   **Result:** **LH Surge** (occurs 32–36 hours before ovulation).
*   **Event:** Rupture of the [[Graafian follicle]] and release of the oocyte.

**3. Luteal Phase:**
*   **Ovary:** The remaining follicle becomes the **Corpus Luteum**.
*   **Hormones:** Secretes high levels of **[[Progesterone]]**, Estrogen, and Inhibin A.
*   **Feedback:** High Progesterone/Estrogen exerts strong **Negative Feedback** on GnRH/LH/FSH to prevent new follicular growth.
*   **Outcome:**
    *   *If pregnant:* hCG from the trophoblast maintains the Corpus Luteum.
    *   *If not pregnant:* Corpus luteum degenerates (luteolysis) $\rightarrow$ Steroid levels drop $\rightarrow$ FSH rises (loss of negative feedback) $\rightarrow$ Next cycle begins.

---

### **Mnemonic**

**"Flat PEG"** (Acronym for Anterior Pituitary Hormones involved in the axis and general endocrine):
*   **F**SH
*   **L**H
*   **A**CTH
*   **T**SH
*   **P**rolactin
*   **E**ndorphins
*   **G**H

**Two-Cell Theory:**
**"Theca takes L (LH) to make A (Androgen), Granulosa takes F (FSH) to make E (Estrogen)."**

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
