---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 981
---

# Chromosomal Sex

**Chromosomal sex** (or genetic sex) is determined at the exact moment of fertilization and is based on the specific combination of sex chromosomes inherited from the parents. In most mammals, including humans, the differences between males and females depend primarily on a single chromosome (the Y chromosome) and its associated gene products. 

#### Normal Human Chromosomes
Human cells contain a total of 46 chromosomes (diploid number).
*   **Autosomes**: 22 pairs (44 chromosomes) are somatic chromosomes responsible for general body traits.
*   **Sex chromosomes**: 1 pair (2 chromosomes) directly dictates the genetic sex of the individual.
    *   **Genetic Male Pattern**: 46, XY (44 autosomes + X + Y)
    *   **Genetic Female Pattern**: 46, XX (44 autosomes + X + X)

#### Mechanism of Sex Determination
During the process of gametogenesis, diploid germ cells undergo a two-stage meiotic division to form haploid gametes (each containing 23 chromosomes).
1.  **[[Oogenesis]]**: Produces mature ova. Each normal ovum contains 22 autosomes and a single [[Abnormal sex chromosome Constitutions|X chromosome]].
2.  **[[Spermatogenesis]]**: Produces mature spermatozoa. Due to meiotic division, 50% of the sperms carry an X chromosome and 50% carry a Y chromosome.

The genetic sex of the zygote is exclusively determined by the fertilizing sperm:
*   Fertilization by an X-bearing sperm → **XX pattern** → Genetic female.
*   Fertilization by a Y-bearing sperm → **XY pattern** → Genetic male.

> [!warning] Diagram Alert
> Flowchart of Genetic Sex Determination showing the meiotic division of ova and sperms and the resulting XX or XY zygote upon fertilization

#### The SRY Gene and Testicular Differentiation
The Y chromosome is entirely necessary and sufficient to drive the development of male gonads (testes).
*   **[[SRY gene]]**: The SRY gene is located specifically on the short arm (p) of the Y chromosome, precisely at the band Yp11 (specifically Yp11.2). #pgobg
*   **Mechanism of Action**: The SRY gene codes for the **SRY protein**, which functions as a DNA-binding regulatory protein and transcription factor. 
*   **Cascade of Activation**: SRY bends the DNA and initiates the transcription of a cascade of genes required for testicular differentiation. This includes the activation of genes that produce testis-determining factor (TDF), müllerian-inhibiting substance (MIS), and H-Y antigen. 
*   **Default Female Pathway**: In the absence of the Y chromosome (and therefore no SRY gene), TDF and H-Y antigen do not develop. The undifferentiated bipotential primordia automatically develop into [[ovaries]], establishing the female phenotype as the default pathway of human development.

#### Demonstration of Sex Chromatin (Nuclear Sexing)
*   **[[Chromosomal Sex|Barr body]] (Sex Chromatin)**: In females (46, XX), only one X chromosome remains functionally active. The other, nonfunctional X chromosome condenses into a distinct, densely staining mass attached to the nuclear membrane known as a Barr body.
*   **Detection**: It can be easily demonstrated in mucosal cells of the oral cavity via scraping (buccal smear) or visualized as a "drumstick" appendage in the nucleus of polymorphonuclear leukocytes (neutrophils) in a peripheral blood smear. 
*   **Clinical Significance**: Finding a Barr body indicates the presence of more than one X chromosome (typically female), distinguishing the genetic sex without full karyotyping.

#### Abnormalities of Sex Differentiation
Errors during meiosis (most commonly [[Mechanisms and structures of chromosomal anomalies#Nondisjunction|nondisjunction]] during the first meiotic division) result in abnormal distributions of sex chromosomes. 

| Chromosomal Disorder | Karyotype | Pathophysiology & Clinical Features |
| :--- | :--- | :--- |
| **[[Turner Syndrome]]** (Gonadal Dysgenesis) | 45, XO (Monosomy X) | Missing one X chromosome. **Features**: Short stature, female external genitalia, webbed neck, coarctation of the aorta, rudimentary or streak ovaries, primary [[amenorrhea]], lack of sexual maturation at puberty. |
| **[[Klinefelter Syndrome]]** (Seminiferous Tubule Dysgenesis) | 47, XXY | Extra X chromosome in a male. **Features**: Tall stature, small testes due to inadequate seminiferous tubule development, primary [[Erectile Dysfunction\|hypogonadism]], infertility, [[gynecomastia]] (female-like breast development) at puberty, often associated with mental retardation. |
| **Superfemale** | 47, XXX | Extra X chromosome in a female. **Features**: Usually no detectable phenotypic or reproductive abnormalities. Normal female development. |
| **[[Testicular Feminization Syndrome]]** (Androgen Insensitivity) | 46, XY | Genetically male with testes that secrete [[testosterone]], but tissues have an androgen receptor mutation making them unresponsive to [[androgens]]. **Features**: Female external phenotype, blind-ending vagina, absent uterus (due to normal MIS action), scanty axillary/pubic hair, primary amenorrhea. |
| **True Hermaphroditism** | Mosaicism (e.g., 46, XX / 46, XY) | Arises from fusion of zygotes or early mitotic errors. **Features**: Both ovaries and testes are present in the same individual. Ambiguous genitalia. |

> **Mnemonic for Sex Chromosome Aneuploidies:**
> *   **T**urner = **T**iny female (short stature, 45 XO). 
> *   **K**linefelter = **K**inda feminine male (Gynecomastia, 47 XXY). 
> *   **S**uperfemale = **S**eems normal (47 XXX, no major defects).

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
