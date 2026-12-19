---
status: pending
tags: []
subject: Physiology
topic: Male Reproductive System
up: 1015
---
# Physiological Actions of Testosterone

Testosterone is the principal androgenic and anabolic hormone secreted primarily by the [[Leydig cells]] of the testis. Its physiological actions span from embryonic development to adulthood, influencing multiple organ systems and dictating male characteristics.

#### 1. Actions During Fetal Life (2nd to 4th Month)
During intrauterine life, [[human chorionic gonadotropin]] (hCG) from the placenta stimulates the fetal testes to produce moderate quantities of testosterone. 
*   **Differentiation of Internal Genitalia:** Testosterone stimulates the differentiation of the Wolffian ducts into the epididymis, vas deferens, and [[seminal vesicles]].
*   **Differentiation of External Genitalia:** Through its conversion to [[dihydrotestosterone]] (DHT), it induces the formation of the penis, scrotum, and penile urethra from the genital ridge, tubercles, and genital folds.
*   **Descent of the Testes:** Testosterone is the primary stimulus that pushes the testes from the abdominal cavity through the inguinal canal into the scrotum just before birth, preventing [[cryptorchidism]].

#### 2. Actions at Puberty (Development of Secondary Sexual Characters)
After being largely dormant during childhood, testosterone secretion surges at ages 10 to 13 years under the stimulus of anterior pituitary [[gonadotropins]]. 
*   **External Genitalia:** Promotes massive enlargement of the penis (up to 8-fold) and causes the scrotum to increase in size and become pigmented.
*   **Internal Genitalia:** Causes the seminal vesicles to enlarge and secrete fructose, and stimulates growth and secretion of the [[prostate gland]] and [[bulbourethral glands]].
*   **Body Hair Distribution:** Stimulates the growth of sexual and ambisexual hair. This includes hair over the pubis (growing upward along the linea alba with an apex-upward/base-down pattern), on the chest, face (beard and moustache), and back. It also causes the hairline on the scalp to recede, which contributes to male pattern baldness.
*   **Voice Changes:** Causes hypertrophy of the laryngeal mucosa and enlargement of the [[larynx]], accompanied by thickening of the vocal cords, producing a characteristic deep male voice.
*   **Skin Changes:** Increases the thickness of the skin and stimulates [[sebaceous glands]] to overproduce sebum, frequently resulting in acne during adolescence.

#### 3. General Metabolic and Growth-Promoting Effects
Testosterone is a potent anabolic hormone that induces significant structural changes:
*   **Muscle Development:** Significantly increases protein deposition, leading to an increase in muscle mass and broadening of the shoulder girdle. 
*   **Bone Growth and Calcium Retention:** Interacts with [[growth hormone]] (GH) to stimulate the pubertal bone growth spurt. It increases the deposition of calcium in bones and causes the early fusion of epiphyses of long bones. It also modifies the pelvis to become longer, narrower, and funnel-shaped. 
*   **Basal Metabolic Rate:** Increases the [[basal metabolic rate]] (BMR) by 10% to 15% due to its generalized anabolic effects on cellular metabolism.

#### 4. Effects on the Nervous System and Psyche
Hypothalamic exposure to [[androgens]] shapes the male psyche during development and puberty:
*   **Libido:** Increases sexual drive and regulates erectile function.
*   **Behavior:** Responsible for inducing male behavioral patterns, including increased aggressiveness and interest in the opposite sex.

#### 5. Effects on Blood and Electrolytes
*   **Hematopoiesis:** Stimulates the production of [[erythropoietin]], which in turn increases the [[Red Cell Count#Red Blood Cell Count|red blood cell count]] and packed cell volume (PCV).
*   **Electrolyte and Water Balance:** Exerts a minor mineralocorticoid-like effect, causing moderate retention of Na⁺, K+, H₂O, Ca²⁺, SO₄²⁻, and PO₄³⁻. This increases the [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] by 5% to 10%.

#### 6. Functions in Adult Life
*   **Spermatogenesis:** Exerts a vital paracrine effect on [[Sertoli cells]]. A high intratesticular concentration of testosterone (concentrated by androgen-binding protein) is absolutely required for the initiation and maintenance of [[spermatogenesis]].
*   **Feedback Regulation:** Exerts negative feedback on the Adrenal Gland to inhibit [[gonadotropin-releasing hormone]] (GnRH) and on the anterior pituitary to inhibit the secretion of [[luteinizing hormone]] (LH).

> [!warning] Diagram Alert
> Flowchart illustrating the hypothalamic-pituitary-testicular axis, showing GnRH stimulating LH and FSH, leading to testosterone production by Leydig cells, and its subsequent negative feedback loop.

---

### Mechanism of Action of Testosterone

The biological effects of testosterone are primarily executed via intracellular mechanisms that alter gene transcription:
1.  **Cellular Entry:** Being a lipophilic steroid, testosterone diffuses effortlessly across the cell membrane of target cells.
2.  **Conversion to Active Form:** In many target tissues (like the prostate gland and external genitalia), it is converted by the enzyme 5-alpha-reductase into the more potent dihydrotestosterone (DHT). 
3.  **Receptor Binding:** Both testosterone and DHT bind to a cytoplasmic nuclear receptor (the androgen receptor).
4.  **Gene Transcription:** The steroid-receptor complex migrates into the nucleus, binds to specific DNA sequences, and activates [[Inhibitors of RNA Synthesis|RNA polymerase]]. This rapidly increases mRNA transcription, leading to massive cellular protein synthesis.

### Summary Table: Testosterone vs. DHT Mediated Actions

| Action/Target Organ | Primary Mediating Hormone | Physiological Effect |
| :--- | :--- | :--- |
| **Internal Genitalia (Fetal)** | Testosterone | Differentiation of Wolffian ducts |
| **External Genitalia (Fetal & Puberty)** | Dihydrotestosterone | Development of penis, scrotum, and prostate gland |
| **Skeletal Muscle** | Testosterone | Increased muscle mass and protein synthesis |
| **Bone** | Testosterone (and its conversion to [[estrogen]]) | Pubertal growth spurt, [[epiphyseal closure]] |
| **Hair Follicles** | Dihydrotestosterone | Facial/body hair growth, scalp hair loss (baldness) |
| **Anterior Pituitary** | Testosterone | Negative feedback on luteinizing hormone secretion |

> **💡 Mnemonic for Testosterone Actions: MASCULINE**
> *   **M**uscle mass increases
> *   **A**cne and sebaceous gland activation
> *   **S**permatogenesis support
> *   **C**losure of epiphyseal plates
> *   **U**ndescended testes prevention (promotes descent)
> *   **L**ibido and Larynx enlargement (deep voice)
> *   **I**nternal genitalia development (Wolffian ducts)
> *   **N**a+ and water retention
> *   **E**rythropoiesis stimulation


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
