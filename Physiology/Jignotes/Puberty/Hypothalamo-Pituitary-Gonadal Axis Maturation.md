---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 998
Date: 2026-10-02
Time: 10:16
video link:
---
# Hypothalamo-Pituitary-Gonadal Axis Maturation

### Overview of the Hypothalamo-Pituitary-Gonadal Axis
The Hypothalamo-Pituitary-Gonadal axis (HPG axis) is the central neuroendocrine system responsible for the regulation of reproduction, sexual development, and puberty. It consists of three main integrating centers: the Adrenal Gland, the anterior pituitary gland (adenohypophysis), and the gonads (testes in males, [[ovaries]] in females). 

### Pre-Pubertal State and Onset of Puberty
During childhood, the HPG axis is highly sensitive to negative feedback from the very low circulating levels of gonadal steroid hormones, rendering it largely quiescent. The onset of puberty is triggered by a sequence of maturational events:

*   **[[Adrenarche]]**: Occurring around 7 to 10 years of age, there is a slow, increased secretion of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] (primarily [[dehydroepiandrosterone]] or DHEA). This rise in androgens sensitizes the HPG axis for pubertal changes and contributes to the maturation of hypothalamic neurons.
*   **Decreased Feedback Sensitivity**: The hypothalamus becomes less sensitive to the negative feedback of gonadal steroids.
*   **Pulsatile [[Gonadotropin-Releasing Hormone|GnRH]] Secretion**: The hallmark of the onset of puberty is the initiation of **pulsatile secretion** of Gonadotropin-releasing hormone (GnRH) from the hypothalamus. This often begins primarily during deep sleep (slow-wave sleep) and gradually extends throughout the day.
*   Pulsatile GnRH travels via the [[hypothalamo-hypophyseal portal system]] to the anterior pituitary, stimulating the synthesis and pulsatile release of the [[gonadotropins]]: [[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) and [[Follicle-stimulating hormone]] (FSH).

> [!warning] Diagram Alert
> Flowchart demonstrating the Hypothalamo-Pituitary-Gonadal axis with feed-forward stimulation and negative feedback loops in both sexes
```mermaid
graph TD
    %% Central Hypothalamic-Pituitary Axis
    Hypo["Hypothalamus"] -->|"Feed-Forward (+)"| GnRH["GnRH (Gonadotropin-Releasing Hormone)"]
    GnRH -->|"Feed-Forward (+)"| AP["Anterior Pituitary Gland"]

    %% Anterior Pituitary Secretions
    AP --> LH["LH (Luteinizing Hormone)"]
    AP --> FSH["FSH (Follicle-Stimulating Hormone)"]
    LH ~~~ FSH

    %% Main Branching into Male and Female Axes
    AP --> MaleAxis["Male HPG Axis (Testes)"]
    AP --> FemaleAxis["Female HPG Axis (Ovaries)"]
    MaleAxis ~~~ FemaleAxis

    %% Male Parallel Branches
    MaleAxis --> Leydig["Leydig Cells: Stimulated by LH → Testosterone Production"]
    MaleAxis --> Sertoli["Sertoli Cells: Stimulated by FSH → Spermatogenesis & Inhibin B"]
    Leydig ~~~ Sertoli

    %% Male Hormone Outputs & Feedback Loops
    Leydig --> Testo["Testosterone"]
    Sertoli --> InhibinM["Inhibin B"]

    Testo -.->|"Negative Feedback (-)"| Hypo
    Testo -.->|"Negative Feedback (-)"| AP
    InhibinM -.->|"Selective Negative Feedback (- FSH)"| AP

    %% Female Parallel Branches
    FemaleAxis --> Theca["Theca Cells: Stimulated by LH → Androgen Synthesis"]
    FemaleAxis --> Granulosa["Granulosa Cells: Stimulated by FSH → Aromatization to Estrogen & Inhibin"]
    FemaleAxis --> Luteal["Corpus Luteum: Stimulated by LH → Progesterone & Estrogen"]
    Theca ~~~ Granulosa
    Granulosa ~~~ Luteal

    %% Female Hormone Outputs & Feedback Loops
    Granulosa --> Estrogen["Estrogen (Estradiol / E2)"]
    Granulosa --> InhibinF["Inhibin A & B"]
    Luteal --> Prog["Progesterone"]

    Estrogen -.->|"Negative Feedback (-) [Early/Mid Follicular Phase]"| Hypo
    Estrogen -.->|"Negative Feedback (-) [Early/Mid Follicular Phase]"| AP
    Estrogen -->|"Positive Feedback (+) [High Sustained E2 → Preovulatory LH Surge]"| Hypo
    Estrogen -->|"Positive Feedback (+) [High Sustained E2 → Preovulatory LH Surge]"| AP
    Prog -.->|"Negative Feedback (-)"| Hypo
    Prog -.->|"Negative Feedback (-)"| AP
    InhibinF -.->|"Selective Negative Feedback (- FSH)"| AP
```
### HPG Axis Maturation in Males
In males, the activation of the HPG axis stimulates the testes to initiate [[spermatogenesis]] and secrete [[testosterone]]. 
#### 1. Role of Luteinizing Hormone (LH)
*   **Target**: LH acts on the [[Leydig cells]] (interstitial cells) located in the spaces between the seminiferous tubules.
*   **Action**: Stimulates the synthesis and secretion of testosterone via the adenylyl cyclase-cAMP pathway.
*   **Effects**: Testosterone drives the development of male secondary sexual characteristics (penile enlargement, voice deepening, muscle mass increase) and plays a vital paracrine role in facilitating spermatogenesis.
#### 2. Role of Follicle-Stimulating Hormone (FSH)
*   **Target**: FSH acts on the [[Sertoli cells]] (nurse cells) lining the seminiferous tubules.
*   **Action**: Stimulates Sertoli cells to produce androgen-binding protein (ABP), which concentrates testosterone within the tubules to support sperm maturation. It also stimulates the secretion of [[inhibin]] and activin.
*   **Effects**: Initiates and maintains spermatogenesis.
#### 3. Feedback Regulation in Males
*   **Testosterone**: Exerts classical negative feedback on the hypothalamus (decreasing GnRH release) and the anterior pituitary (decreasing LH release).
*   **Inhibin B**: Secreted by Sertoli cells, it exerts selective negative feedback on the anterior pituitary to specifically decrease FSH secretion.

> **Mnemonic for Male HPG Targets:**
> **L**H targets **L**eydig cells.
> **F**SH targets **S**ertoli cells (or "**F**oolish **S**perm **H**elpers").

### HPG Axis Maturation in Females
In females, the HPG axis activation stimulates the ovaries to drive follicular development, [[ovulation]], and the secretion of [[estrogen]] and [[progesterone]].

#### 1. Role of Luteinizing Hormone (LH)
*   **Target**: LH acts on the Theca interna cells of the ovarian follicle.
*   **Action**: Stimulates the production of [[androgens]] (like [[androstenedione]]) from [[cholesterol]].
*   **Luteinizing Hormone**: A massive mid-cycle spike in LH is the primary trigger for ovulation and the subsequent formation of the [[corpus luteum]].

#### 2. Role of Follicle-Stimulating Hormone (FSH)
*   **Target**: FSH acts on the [[Granulosa cells]] of the ovarian follicle.
*   **Action**: Stimulates the expression of the aromatase enzyme, which converts the androgens (supplied by the theca cells) into estrogen (primarily [[Cholesterol to steroid hormones|estradiol]]). It also promotes follicular growth and maturation.

#### 3. Feedback Regulation in Females
*   **Negative Feedback**: For most of the [[menstrual cycle]], estrogen and progesterone exert negative feedback on the hypothalamus and anterior pituitary, inhibiting GnRH, LH, and FSH release. Inhibin selectively suppresses FSH.
*   **Positive Feedback**: In the late follicular phase, a sustained, exceptionally high level of circulating estrogen triggers a *positive feedback* loop on the anterior pituitary, causing the LH surge necessary for ovulation.

### Clinical Milestones of Puberty

#### Female Milestones
The physiological responses to rising gonadal hormones occur in a predictable sequence:
1.  **[[Thelarche]]**: Development of breast buds (usually the first physical sign, driven by estrogen).
2.  **[[Pubarche]]**: Development of axillary and pubic hair (driven largely by adrenal androgens).
3.  **[[Menarche]]**: The first menstrual period. Initial cycles are typically anovulatory until positive feedback mechanisms fully mature.

#### Male Milestones
1.  **Testicular Enlargement**: Testes enlarge to >2.5 cm (Tanner Stage 2), primarily due to the growth of seminiferous tubules under the influence of FSH.
2.  **Pubarche**: Development of pubic hair.
3.  **Penile Growth and Somatic Changes**: Deepening of the voice, growth spurt, and increased muscle mass (driven by testosterone).

### Summary Table: Action of Gonadotropins

| Hormone                                | Male Target Cell | Male Function                                         | Female Target Cell  | Female Function                                                            |
| :------------------------------------- | :--------------- | :---------------------------------------------------- | :------------------ | :------------------------------------------------------------------------- |
| **Luteinizing hormone (LH)**           | Leydig cells     | Stimulates testosterone synthesis                     | Theca interna cells | Stimulates androgen synthesis; triggers ovulation via LH surge             |
| **Follicle-stimulating hormone (FSH)** | Sertoli cells    | Stimulates spermatogenesis & androgen-binding protein | Granulosa cells     | Stimulates aromatase to convert androgens to estrogen; follicle maturation |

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
