---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 993
---

# Onset of Puberty

Puberty is the physiologic period during which the endocrine and gametogenic functions of the gonads first develop to the point where reproduction becomes possible. It marks the transition from childhood to adulthood, characterized by the maturation of the hypothalamo-pituitary-gonadal axis and the development of secondary sexual characteristics.

#### Mechanism of Onset
The exact neural mechanism triggering puberty involves the "unmasking" or maturation of the GnRH generator in the [[Adrenal Gland\|hypothalamus]]. During childhood, the gonads are quiescent because the hypothalamus does not secrete sufficient [[Gonadotropin-releasing hormone]] (GnRH).

1. **Pulsatile GnRH Secretion**: The definitive sign of pubertal onset is the initiation of pulsatile secretion of GnRH from the hypothalamus. 
2. **Pituitary Activation**: Pulsatile GnRH stimulates the anterior pituitary to secrete the [[gonadotropins]], namely [[Follicle-stimulating hormone]] (FSH) and [[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]).
3. **Role of Adrenarche**: Between ages 7 and 10, there is an increased secretion of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]], primarily [[dehydroepiandrosterone]] (DHEA), from the [[adrenal cortex]]. This process, known as [[adrenarche]], sensitizes the hypothalamo-pituitary-gonadal axis and assists in the maturation of hypothalamic neurons.
4. **Role of Leptin**: [[Leptin]], a hormone secreted by adipocytes (fat cells), provides a signal that the body has adequate energy stores for reproduction. Adequate leptin levels are required to initiate GnRH pulsatility. 

> [!warning] Diagram Alert
> flowchart showing the maturation of the hypothalamo-pituitary-gonadal axis, highlighting the roles of DHEA, Leptin, and pulsatile GnRH triggering FSH and LH release

---

### Onset of Puberty in Females

In females, the onset of puberty is driven primarily by the secretion of [[estrogen]] from the [[ovaries]] under the influence of FSH and LH. 

#### Sequential Physical Changes
The physical manifestations of puberty in girls generally occur in a highly predictable sequence:

*   **[[Thelarche]]**: The development of breast buds. This is typically the first recognizable physical sign of puberty in females, occurring under the influence of estrogen and [[progesterone]].
*   **[[Pubarche]]**: The development of axillary and pubic hair. This is mediated primarily by adrenal androgens.
*   **Growth Spurt**: A rapid increase in linear growth occurs earlier in females than in males. 
*   **[[Menarche]]**: The onset of the first menstrual period. 
    *   *Note*: Initial menstrual cycles following menarche are generally anovulatory (without [[ovulation]]). Regular ovulation typically appears about a year later.

> **Mnemonic for Female Puberty Sequence:**
> **T**he **P**hysical **M**ilestones:
> **T**helarche $\rightarrow$ **P**ubarche $\rightarrow$ **M**enarche

---

### Onset of Puberty in Males

In males, the pubertal transition is driven primarily by the secretion of [[testosterone]] from the [[Leydig cells]] of the testes under the influence of LH, and the stimulation of [[Sertoli cells]] by FSH.

#### Sequential Physical Changes (Tanner Stages)
The pubertal development in males occurs over 2 to 4 years and follows distinct stages:

1. **Pre-adolescent Stage**: No enlargement of [[external genitalia]] or pubic hair. High levels of adrenal androgens (adrenarche) begin.
2. **Testicular Enlargement**: The first physical sign of puberty in boys is the enlargement of the testes (greater than 2.5 cm). This occurs due to the growth of seminiferous tubules stimulated by FSH.
3. **Penile Growth & Pubarche**: The penis lengthens, and sparse pubic hair appears at the base of the penis.
4. **Secondary Sexual Characteristics**: 
    *   Increase in muscle mass and broadening of shoulders.
    *   Growth of facial, chest, and axillary hair (ambisexual and sexual hairs).
    *   Enlargement of the [[larynx]] and thickening of the vocal cords, causing the voice to deepen.
5. **Adult Maturation**: The genitalia reach adult size, and the pubic hair assumes a male pattern (triangle with the apex pointing upward). [[Spermatogenesis]] is fully established.

---

### Comparison of Pubertal Onset

| Feature | Females | Males |
| :--- | :--- | :--- |
| **Primary Trigger** | Pulsatile GnRH $\rightarrow$ Estrogen | Pulsatile GnRH $\rightarrow$ Testosterone |
| **First Physical Sign** | Thelarche (Breast budding) | Testicular enlargement (due to seminiferous tubules growth) |
| **Growth Spurt** | Occurs early in puberty | Occurs later in puberty |
| **Culminating Event** | Menarche (first [[menstrual cycle]]) | Full spermatogenesis and adult genitalia size |
| **Role of Adrenal Androgens** | Drives pubarche (pubic/axillary hair) | Drives initial pubarche, superseded by testosterone |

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
