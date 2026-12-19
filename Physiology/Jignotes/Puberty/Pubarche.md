---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 995
---

# Pubarche

### Definition and Overview
Pubarche refers to the first appearance of pubic hair and axillary hair during the onset of puberty. It is a major physical milestone indicating the maturation of the endocrine system and the development of secondary sexual characteristics in both males and females. 

### Physiological Basis: Adrenarche
*   The primary physiological driver for pubarche is [[adrenarche]].
*   Adrenarche is the increased secretion of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]] (primarily [[dehydroepiandrosterone]] and [[androstenedione]]) from the [[zona reticularis]] of the [[adrenal cortex]].
*   This hormonal surge typically occurs before the full activation of the hypothalamo-pituitary-gonadal axis.
*   These weak [[androgens]] are converted in peripheral tissues into more potent forms (like [[testosterone]] and [[dihydrotestosterone]]), which stimulate the hair follicles in the pubic and axillary regions to grow thick, terminal hair.

### Pubarche in Females
*   **Sequence of Events:** In girls, puberty generally follows a predictable and sequential pattern. The physiological sequence is [[Thelarche]] (breast development) $\rightarrow$ **Pubarche** $\rightarrow$ [[Menarche]] (first menstrual period).
*   **Hormonal Control:** Driven mainly by adrenal androgens, with a smaller contribution from ovarian androgens.
*   **Characteristics:** Hair growth typically begins on the labia majora and spreads to the mons pubis, eventually forming a characteristic female pattern (an inverted triangle with the base pointing upwards).

> **Mnemonic for Female Puberty Sequence:**
> **T**its, **P**its, **M**its (Menses) 
> **T**helarche $\rightarrow$ **P**ubarche $\rightarrow$ **M**enarche

### Pubarche in Males
*   **Sequence of Events:** In boys, the very first sign of puberty is typically the enlargement of the testes (>2.5 cm), which is driven by [[follicle-stimulating hormone]] acting on the seminiferous tubules. This is subsequently followed by **pubarche** and penile enlargement.
*   **Hormonal Control:** Driven heavily by a significant surge in testosterone secreted by the [[Leydig cells]] (under the influence of [[luteinizing hormone]]) alongside adrenal androgens.
*   **Characteristics:** Pubic hair first appears at the base of the penis and progressively spreads upwards towards the umbilicus, forming the typical male diamond-shaped hair distribution.

> [!warning] Diagram Alert
> timeline showing the sequence of pubertal events in males and females highlighting the onset of pubarche relative to thelarche, testicular enlargement, and menarche

### Clinical Significance & Abnormalities
*   **[[Precocious Puberty]]:** The appearance of pubic hair and other secondary sexual characteristics before the age of 8 in girls and 9 in boys. It can be due to central causes (early activation of the hypothalamo-pituitary-gonadal axis) or peripheral causes (androgen-secreting tumors of the adrenal gland or gonads).
*   **[[Delayed Puberty]]:** The absence of pubarche and other pubertal signs beyond the normal age range, often indicating [[Erectile Dysfunction|hypogonadism]] or a severe delay in adrenarche.
*   **[[Androgen Insensitivity Syndrome]] (also known as [[Testicular Feminization Syndrome]]):** A genetic condition (46, XY) where tissues are completely insensitive to androgens due to a defect in the androgen receptor. Patients phenotypically appear female but lack a [[uterus]] and characteristic secondary hair, presenting with completely absent or highly scanty pubic hair and axillary hair.

### Comparison of Pubarche in Females vs. Males

| Feature | Female Pubarche | Male Pubarche |
| :--- | :--- | :--- |
| **Primary Hormonal Driver** | Adrenal androgens | Testosterone & Adrenal androgens |
| **Preceding Pubertal Event** | Thelarche | Testicular enlargement |
| **Subsequent Pubertal Event** | Menarche | Penile growth & [[Spermatogenesis]] |
| **Adult Hair Distribution** | Inverted triangle | Diamond-shaped (extends to umbilicus) |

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
