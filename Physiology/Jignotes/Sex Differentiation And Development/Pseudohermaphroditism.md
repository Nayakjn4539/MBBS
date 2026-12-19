---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 988
---

# Pseudohermaphroditism

Pseudohermaphroditism is a developmental disorder of sex differentiation in which an individual's chromosomal and [[gonadal sex]] do not match their phenotypic sex (the appearance of the [[external genitalia]]). The individual possesses the gonads (either [[ovaries]] or testes) of one sex but has the external genitalia and secondary sex characteristics that partially or completely resemble the opposite sex.

It is broadly classified into two categories based on the genetic sex of the individual: **[[Female pseudohermaphroditism]]** and **[[Male pseudohermaphroditism]]**. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathways of normal sex differentiation versus the enzymatic and receptor defects leading to male and female pseudohermaphroditism

#### 1. Female Pseudohermaphroditism
In this condition, the individual is genetically female but exhibits varying degrees of masculinization of the external genitalia.

*   **Genetic Sex (Karyotype):** 46, XX 
*   **Gonadal Sex:** Normal ovaries are present.
*   **Internal Genitalia:** Normal female internal structures ([[uterus]], [[fallopian tubes]], and upper [[vagina]]) are present because there is no Müllerian-inhibiting substance (MIS) to suppress their development.
*   **External Genitalia:** Masculinized or ambiguous (e.g., enlarged clitoris, fused labia majora resembling a scrotum).

**Major Causes:**
1.  **[[Congenital Adrenal Hyperplasia]] (CAH):** The most common cause. It results from specific [[Adrenal Glands - Adrenogenital Syndrome#Enzyme Deficiencies|enzyme deficiencies]] in the [[adrenal cortex]] that block the synthesis of [[cortisol]] and/or [[aldosterone]], shunting steroid precursors into the pathway for adrogen synthesis.
    *   **21β-hydroxylase deficiency:** Leads to decreased cortisol and aldosterone, causing increased [[adrenocorticotropic hormone]] (ACTH) secretion and massive overproduction of [[Adrenal Hormones#Adrenal Androgens|adrenal androgens]].
    *   **11β-hydroxylase deficiency:** Also results in excess [[androgens]] causing virilization in females, alongside [[Systemic hypertension|hypertension]] due to the accumulation of 11-deoxycorticosterone (a mineralocorticoid).
2.  **Maternal Androgen Excess:** Exposure of the female fetus to high levels of androgens during pregnancy.
    *   *Endogenous:* A virilizing ovarian tumor or adrenal tumor in the mother.
    *   *Iatrogenic:* Maternal administration of androgenic drugs or certain synthetic progestational drugs during pregnancy.

#### 2. Male Pseudohermaphroditism
In this condition, the individual is genetically male but exhibits feminine or incompletely masculinized external genitalia.

*   **Genetic Sex (Karyotype):** 46, XY
*   **Gonadal Sex:** Testes are present (though they are often undescended/[[cryptorchidism]]).
*   **Internal Genitalia:** Highly variable depending on the exact defect.
*   **External Genitalia:** Female or ambiguous.

**Major Causes:**
1.  **[[Androgen Insensitivity Syndrome]] (AIS) / Testicular Feminizing Syndrome:** 
    *   Caused by a mutation in the androgen receptor gene. The target tissues are completely or partially insensitive to circulating [[testosterone]] and [[dihydrotestosterone]] (DHT).
    *   *Pathophysiology:* The testes develop normally and secrete testosterone and Müllerian-inhibiting substance (MIS). MIS suppresses the Müllerian ducts, so the uterus and fallopian tubes do not develop (the vagina ends blindly). Because tissues cannot respond to androgens, the external genitalia develop as female.
    *   *Clinical Presentation:* Patient appears female externally, presents with [[primary amenorrhea]], has scanty pubic and axillary hair, and develops breasts at puberty due to the peripheral conversion of high levels of testosterone into [[estrogen]].
2.  **5α-Reductase Deficiency:**
    *   An enzyme defect where testosterone cannot be converted into the highly potent dihydrotestosterone (DHT) in target tissues.
    *   *Clinical Presentation:* DHT is required for the masculinization of the external genitalia in utero. Infants are born with female or highly ambiguous external genitalia and are usually raised as girls. At puberty, the massive surge of testosterone overcomes the enzyme deficit, causing the clitoris to enlarge into a penis and male contours to develop (sometimes referred to as **"penis-at-12 syndrome"**).
3.  **17α-Hydroxylase Deficiency:**
    *   An enzyme defect in the adrenal cortex and gonads that blocks the formation of all sex hormones (both androgens and estrogens). 
    *   *Clinical Presentation:* Without testosterone, the genetic male develops female external genitalia. The patient also presents with hypertension and [[hypokalemia]] due to the overproduction of [[mineralocorticoids]] like 11-deoxycorticosterone.
4.  **Defective Testicular Development:** Failure of the testes to properly form and secrete testosterone and MIS during embryonic life.

---

### Comparison of Pseudohermaphroditism Types

| Feature | Female Pseudohermaphroditism | Male Pseudohermaphroditism |
| :--- | :--- | :--- |
| **Karyotype** | 46, XX | 46, XY |
| **Gonads** | Ovaries | Testes (often undescended) |
| **External Genitalia** | Masculinized / Ambiguous | Feminized / Ambiguous |
| **Internal Ducts** | Female (Müllerian ducts develop) | Varies (Female ducts absent if MIS is normal) |
| **Primary Mechanism** | Excess androgen exposure in utero | Androgen resistance or impaired androgen synthesis |
| **Classic Example** | Congenital Adrenal Hyperplasia | Testicular Feminizing Syndrome (AIS) |

> **Mnemonic:** 
> Think of the term "Pseudo" as "False." 
> A **Female Pseudohermaphrodite** is a *False Male* (Genetic female, looks male). 
> A **Male Pseudohermaphrodite** is a *False Female* (Genetic male, looks female).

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
