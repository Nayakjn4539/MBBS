---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 297
---

### Natural Estrogens

Natural [[estrogens]] are endogenous female sex hormones primarily responsible for the development and maintenance of female secondary sexual characteristics, regulation of the menstrual cycle, and pregnancy.

#### Classification and Types

There are three main types of active natural estrogens that circulate in the human blood, along with one significant animal-derived estrogen:

| Type of Natural Estrogen | Potency                        | Primary Source                                                 | Clinical Note                                                                      |
| :----------------------- | :----------------------------- | :------------------------------------------------------------- | :--------------------------------------------------------------------------------- |
| **Estradiol (E2)**   | Highest (Most Potent)          | Ovary (Graafian follicle, Corpus luteum), [[Placenta Functions\|Placenta]]     | The major estrogen secreted by the ovary during the reproductive years.        |
| **Estrone (E1)**     | Moderate                       | Liver (via oxidation of estradiol), peripheral tissues | Has a much lower affinity for the estrogen receptor compared to estradiol. |
| **Estriol (E3)**     | Lowest (Least Potent)          | Liver (via hydroxylation of estrone), Placenta     | Predominantly produced during pregnancy.                                           |
| **Equilin**          | 1/5th potency of estradiol | Pregnant mare (horse) urine                                    | Used in formulating conjugated estrogens for hormone replacement therapy.      |

_Mnemonic to remember the natural estrogens based on their predominant life stages:_

> **The 3 E's of Estrogen:**
>
> - **E1** = Estr**ONE** is for Menopause (Only **one** is left).
> - **E2** = Estra**DI**ol is for the reproductive years (**Di** = two ovaries working).
> - **E3** = Es**TRI**ol is for Pregnancy (**Tri** = three: Mother, Father, and Baby).

#### Biosynthesis and Production

- **Females:** Synthesized primarily from [[cholesterol]] in the [[graafian follicle]], [[corpus luteum]], and the placenta.
- **Males:** Small quantities (2-20 Âµg/day) of estradiol are produced in human males. This occurs via the aromatization of [[testosterone]] in the testes and other extraglandular tissues.
- **Metabolic Pathway:** Estradiol is rapidly oxidized in the liver to form estrone, which is then further hydroxylated to form estriol.

> [!warning] Diagram Alert
> flowchart showing the biosynthesis of natural estrogens starting from cholesterol, leading to testosterone, and its aromatization into estradiol, followed by hepatic conversion to estrone and estriol

#### Pharmacokinetics

- **Oral Bioavailability:** Natural estrogens are largely _inactive_ when administered orally.
- **Metabolism:** They undergo rapid first-pass metabolism in the liver.
- **Duration of Action:** Due to this rapid hepatic degradation, they have a very short duration of action.
- _Clinical Implication:_ Because natural estrogens lack oral efficacy, steroidal and nonsteroidal synthetic compounds (e.g., ethinyl estradiol, diethylstilbestrol) are utilized to achieve adequate systemic levels for contraception and hormone therapy.

#### Mechanism of Action

Natural estrogens exert their effects by binding to specific intracellular nuclear receptors known as estrogen receptors (ER). Upon ligand binding, the receptor undergoes a conformational change, migrates to the nucleus, and regulates the transcription of estrogen-responsive target genes.

There are two major subtypes of the estrogen receptor:

| Receptor Subtype       | Primary Anatomical Distribution                                                     |
| :--------------------- | :---------------------------------------------------------------------------------- |
| **ER alpha (ERÎ±)** | Female reproductive tract, breast, [[blood vessels]], and [[Adrenal Gland\|hypothalamus]]. |
| **ER beta (ERÎ²)**  | [[Ovaries]] and prostate.                                                       |

---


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
