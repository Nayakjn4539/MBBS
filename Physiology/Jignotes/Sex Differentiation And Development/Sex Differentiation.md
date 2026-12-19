---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 983
---

# Sex Differentiation

### Sex Determination and Differentiation

Sex differentiation occurs in sequential stages: Genetic sex determines [[Gonadal sex]], which in turn dictates Phenotypic sex. Initially, the human embryo possesses bipotential primordia that can develop into either male or female structures based on chromosomal and hormonal cues.

#### 1. Chromosomal Sex (Genetic Sex)

- Sex is determined genetically at the exact moment of fertilization by the `sex chromosomes.
- **Male pattern:** 46, XY (One X and one Y chromosome).
- **Female pattern:** 46, XX (Two X chromosomes).
- During [[meiosis]] and `gametogenesis, a normal `ovum contains a single X chromosome, whereas `spermatozoa can carry either an X or a Y chromosome. The sex of the resulting `zygote depends strictly on the fertilizing sperm.

#### 2. Gonadal Sex

- The `Y chromosome is necessary and sufficient for the production of `testes.
- **[[SRY gene]]**: The testis-determining gene product located near the tip of the short arm of the `Y chromosome`.
  - It codes for the **Sex-determining Region of the Y chromosome** (SRY).
  - It acts as a `transcription factor that bends DNA and initiates a cascade of genes necessary for testicular differentiation.
- In the absence of a `Y chromosome` and the `SRY gene` (i.e., in XX individuals), the bipotential gonads automatically develop into [[ovaries]].

#### 3. Phenotypic Sex (Genital Sex)

The formation of male or female internal and external `genitalia depends entirely on the presence or absence of a functional, secreting `testis. Development into a female is the "default" pathway in the absence of testicular tissue.

**Male Phenotypic Differentiation:**
Requires the secretion of two major hormones from the fetal `testes`:

1.  **Müllerian-inhibiting substance (MIS)**: Secreted by fetal [[Sertoli cells]]. This hormone actively causes the regression of the `Müllerian ducts (which would otherwise form the female internal genitalia).
2.  **[[Testosterone]]**: Secreted by fetal [[Leydig cells]].
    - Directly stimulates the `Wolffian ducts to differentiate into the male internal genitalia: the `epididymis, `vas deferens, and [[seminal vesicles]].
    - In target tissues, `testosterone` is converted to the more potent [[dihydrotestosterone]] (DHT) by the enzyme `5α-reductase. DHT stimulates the development of the male external genitalia (`penis, `scrotum) and the [[prostate gland]].

**Female Phenotypic Differentiation:**
Occurs spontaneously in the absence of `testosterone` and `müllerian-inhibiting substance`:

- **Lack of MIS:** The `Müllerian ducts` develop into the female internal genitalia: [[fallopian tubes]], [[uterus]], and upper [[vagina]].
- **Lack of Testosterone:** The `Wolffian ducts` regress.
- **Lack of DHT:** The external genitalia develop into female structures (`clitoris, `labia majora, `labia minora, and lower `vagina`).

> [!warning] Diagram Alert
> flowchart of normal sex determination differentiation and development showing bipotential primordia differentiating into male and female internal and external genitalia based on chromosomes and hormones

> **Easy to Remember Mnemonic for Embryological Ducts:**
> **W**olffian makes the **W**all of the male (`vas deferens`, `epididymis`).
> **M**üllerian makes the **M**other (`uterus`, `fallopian tubes`).

### Abnormalities of Sex Differentiation

Errors in `meiosis` (such as [[Mechanisms and structures of chromosomal anomalies#Nondisjunction|nondisjunction]]), genetic mutations, or hormonal insensitivities can lead to varying developmental anomalies.

| Disorder / Syndrome                                                            | Genetics                | Pathophysiology & Clinical Features                                                                                                                                                                                                                                                                                                                                                                 |
| :----------------------------------------------------------------------------- | :---------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Turner Syndrome]]** (`Gonadal Dysgenesis)                                  | 45, XO                  | `Nondisjunction` leading to a missing X chromosome.<br>• **Features:** Short stature, webbed neck, low hairline, [[coarctation of aorta]].<br>• **Reproductive:** Rudimentary or absent `streak gonads, female external genitalia, [[primary amenorrhea]], and lack of sexual maturation at `puberty.                                                                                               |
| **[[Klinefelter Syndrome]]** (`Seminiferous Tubule Dysgenesis)                 | 47, XXY                 | Extra X chromosome in a genetic male.<br>• **Features:** Tall stature, small testes, [[gynecomastia]] developing at puberty.<br>• **Reproductive:** Primary [[Erectile Dysfunction\|hypogonadism]], infertility (abnormal `seminiferous tubules). Can be associated with mild `mental retardation.                                                                                                  |
| **Superfemale**                                                                | 47, XXX                 | `Nondisjunction` leading to an extra X chromosome.<br>• **Features:** Usually no prominent detectable physical abnormalities; female phenotype.                                                                                                                                                                                                                                                     |
| **[[Testicular Feminization Syndrome]]** ([[Androgen Insensitivity Syndrome]]) | 46, XY                  | Genetic disorder causing non-functional `androgen receptors.<br>• Fetal `testes`are present and secrete T and MIS. MIS suppresses`Müllerian ducts`(no uterus). T cannot act on`Wolffian ducts`(they regress), and external genitalia develop as female.<br>• **Features:** Female external appearance, blind[[vaginal pouch]], absent uterus, scanty pubic/axillary hair, and `primary amenorrhea`. |
| **5α-Reductase Deficiency** (Penis-at-12 Syndrome)                         | 46, XY                  | Inability to convert `testosterone` to `dihydrotestosterone` (DHT).<br>• Internal genitalia are male (due to T), but external genitalia are ambiguous or female-type at birth.<br>• At `puberty`, high T levels overcome the defect, causing the `clitoris` to enlarge into a `penis`.                                                                                                              |
| **[[Kallmann Syndrome]]**                                                      | 46, XX or 46, XY        | `Hypogonadotropic hypogonadism due to the failure of GnRH-producing neurons to migrate from the `olfactory placode to the [[Adrenal Gland\|hypothalamus]].<br>• **Features:** [[Anosmia]] or hyposmia (loss or decreased sense of smell), delayed puberty, and `hypogonadism`.                                                                                                                  |
| **True Hermaphroditism**                                                       | Usually XX/XY mosaicism | Extremely rare condition characterized by the presence of both ovarian tissue and `testicular tissue` in the same individual.                                                                                                                                                                                                                                                                   |
| **[[Pseudohermaphroditism]]**                                                  | 46, XY or 46, XX        | Condition where the `gonadal sex` differs from the `phenotypic sex` (e.g., genetic male with female external phenotype, or vice versa).                                                                                                                                                                                                                                                             |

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
