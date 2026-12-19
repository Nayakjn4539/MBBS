---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 403
---

# Differences in sec development

### Physiology of Normal Sexual Development

Sexual development in utero is a complex and orderly process that proceeds sequentially from **genetic differentiation** to **gonadal differentiation**, and finally to **genital (phenotypic) differentiation**.

#### 1. Genetic Sex Determination

Sexual differentiation is primarily determined by the fetal `karyotype. The presence or absence of the `Y chromosome dictates the primary developmental pathway. The `Y chromosome` contains the critical [[SRY gene]] (sex-determining region of the Y chromosome), which encodes a specific transcription factor essential for the development of the `testes.

#### 2. Gonadal Differentiation

The early embryonic gonad is a bipotential `undifferentiated gonad capable of becoming either a testis or an ovary.

- **Migration**: Germ cells arise from the celomic epithelium of the hindgut and migrate to the `gonadal ridge at 4–6 weeks of gestation. They combine with somatic cells to form the bipotential gonads.
- **Common Genes**: Genes such as the Wilms tumor gene 1 (WT1) and `steroidogenic factor 1 (SF1 or NR5A1) are required for gonadal differentiation in both males and females.
- **Male Pathway (Testes)**: In the presence of the `Y chromosome` and the `SRY gene`, `testes` development is induced. This process acts in conjunction with SOX9 (a transcription factor) and the `DAX1 gene (dosage-sensitive sex reversal).
- **Female Pathway (Ovary)**: In the absence of the `SRY gene`, the bipotential gonad defaults to developing into an `ovary.
- **Timeline**: Gonadal differentiation is complete by 7–8 weeks of gestation.

> [!warning] Diagram Alert
> Flowchart illustrating the genetic cascades and hormonal pathways leading from a bipotential gonad to mature male and female reproductive systems

#### 3. Genital Differentiation (Internal and External)

Once the gonads have differentiated, they secrete specific hormones that drive the development of the internal duct systems and the external genitalia.

**A. Male Genital Differentiation**
The fetal `testes` secrete two primary hormones that drive male phenotypic differentiation:

1.  **Anti-Müllerian hormone (AMH)**: Produced by the [[Sertoli cells]], AMH causes the active regression of the `Müllerian ducts.
2.  **[[Testosterone]]**: Produced by the [[Leydig cells]], it drives the differentiation of the `Wolffian ducts into the `epididymis, `vas deferens, and [[seminal vesicles]].
3.  **[[Dihydrotestosterone]] (DHT)**: The enzyme 5a-reductase converts testosterone into the highly potent DHT. DHT is responsible for the masculinization of the external genitalia, causing testicular descent, scrotal fusion, and `penile enlargement.

**B. Female Genital Differentiation**
In the absence of `testes`, neither AMH nor testosterone is produced.

1.  **Internal Genitalia**: Without AMH, the `Müllerian ducts` survive and differentiate into the [[fallopian tubes]], [[uterus]], and the upper two-thirds of the [[vagina]]. Without testosterone, the `Wolffian ducts` spontaneously regress.
2.  **External Genitalia**: Without DHT/testosterone, the external genitalia remain unmasculinized:
    - Labioscrotal swellings fail to fuse and become the `labia majora.
    - Urethral folds become the `labia minora.
    - The `genital tubercle forms the `clitoris.
    - Canalization of the `vaginal plate forms the lower vagina.

> **Mnemonic for Embryonic Ducts:**
>
> - **M**üllerian ducts make the **M**other (Female structures: fallopian tubes, uterus, vagina).
> - **W**olffian ducts make the **W**olf (Male structures: epididymis, vas deferens, seminal vesicles).

---

### Differences in Sex Development (DSD)

Differences in sex development (DSD), formerly known as intersex disorders, are defined as congenital conditions in which the development of chromosomal, gonadal, or anatomical (phenotypic) sex is atypical or mismatched.

#### Classification of DSD (Based on Karyotype)

| Classification          | Pathophysiology & Key Examples                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| :---------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Sex Chromosomal DSD** | Caused by numerical or structural abnormalities in sex chromosomes.<br>• [[Turner syndrome]] and variants (45,X)<br>• [[Klinefelter syndrome]] and variants (47,XXY)<br>• Mixed gonadal dysgenesis (mosaic 45,X/46,XY karyotype)<br>• Ovotesticular DSD (46,XX/46,XY chimerism)                                                                                                                                                                                                                                                                                                                                                                                                                        |
| **46,XY DSD**           | Undervirilized genetic males due to defects in testes formation or androgen pathways.<br>• **Abnormal gonadal development**: Complete or partial `gonadal dysgenesis (e.g., WT1, SOX9 mutations), vanishing testes syndrome.<br>• **Disorders of androgen synthesis**: e.g., 3b-hydroxysteroid dehydrogenase deficiency, 17-hydroxylase deficiency, StAR deficiency.<br>• **Disorders of androgen action**: [[Androgen insensitivity syndrome]] (complete or partial) due to androgen receptor defects, 5a-reductase deficiency.                                                                                                                                                               |
| **46,XX DSD**           | Virilized genetic females due to excess androgen exposure or aberrant gonadal development.<br>• **Androgen excess**: Most commonly [[Congenital adrenal hyperplasia]] (CAH) due to [[Congenital Adrenal Hyperplasia#21-Hydroxylase Deficiency\|21-hydroxylase deficiency]] or 11b-hydroxylase deficiency. Delay in CAH diagnosis can lead to a fatal salt-wasting crisis.<br>• **Maternal androgen exposure**: Placental aromatase deficiency, maternal virilizing tumors, or maternal ingestion of androgenic drugs.<br>• **Abnormal gonadal development**: `Ovotesticular DSD` (presence of both ovarian and testicular tissue), 46,XX testicular DSD (often due to aberrant SRY translocation). |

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
