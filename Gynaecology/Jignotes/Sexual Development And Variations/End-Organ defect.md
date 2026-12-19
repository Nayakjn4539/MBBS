---
status: pending
tags: []
subject: Gynaecology
topic: Sexual Development And Variations
up: 61
---
# End-Organ defect

### End-Organ Defect: Androgen Insensitivity Syndrome (AIS)

In the context of disorders of sexual development (DSD), an **end-organ defect** primarily refers to the inability of target tissues to respond to androgens despite adequate hormonal production. The classic presentation is **[[Androgen Insensitivity Syndrome]] (AIS)**, formerly known as Testicular Feminization Syndrome.

#### Pathophysiology and Genetics
The fundamental defect lies in the **Androgen Receptor (AR)** gene located on the X chromosome.
*   **Karyotype:** 46,XY (Male genotype).
*   **Inheritance:** X-linked recessive.
*   **Gonads:** Bilateral testes are present (intra-abdominal or inguinal).
*   **Hormonal Status:**
    *   **Testosterone:** Normal male levels or elevated.
    *   **LH:** Elevated (due to lack of negative feedback on the pituitary).
    *   **Estrogen:** Elevated (due to peripheral aromatization of excess testosterone).
    *   **Anti-Mullerian Hormone (AMH):** Present and functional.

**Mechanism of Defect:**
1.  **Testes formation:** The Y chromosome (SRY gene) causes gonads to differentiate into testes.
2.  **Mullerian Regression:** Sertoli cells secrete Anti-Mullerian Hormone (AMH), causing regression of Mullerian ducts (absence of uterus, fallopian tubes, and upper vagina).
3.  **Wolffian Failure:** Leydig cells secrete [[Testosterone]], but due to the receptor defect, the Wolffian ducts fail to differentiate into male internal genitalia (epididymis, vas deferens, seminal vesicles).
4.  **External Genitalia:** The external tissues cannot respond to Dihydrotestosterone (DHT); thus, they differentiate along female lines (female external genitalia).

#### Classification
1.  **Complete Androgen Insensitivity Syndrome (CAIS):** Total lack of receptor function. Phenotypically female.
2.  **Partial Androgen Insensitivity Syndrome (PAIS):** Some receptor responsiveness. Phenotype ranges from ambiguous genitalia to predominantly male with severe hypospadias.

#### Clinical Features (Complete AIS)
These patients are phenotypically female and typically present with [[Primary Amenorrhea]].

*   **External Genitalia:** Normal female appearance.
*   **Secondary Sexual Characteristics:**
    *   **Breasts:** Well-developed. This occurs because the high levels of testosterone are converted to estrogen by aromatase, and the breast tissue is sensitive to estrogen.
    *   **Sexual Hair:** Axillary and pubic hair are **absent or scanty** (sparse) because the hair follicles require androgens to develop (specifically Dihydrotestosterone/Androgen receptor interaction).
*   **Vagina:** Blind-ending, short vagina (lower 1/3 develops from urogenital sinus, upper 2/3 absent due to Mullerian regression).
*   **Uterus/Cervix:** Absent.
*   **Inguinal Masses:** Patients may present with bilateral inguinal hernias in childhood, which contain the undescended testes.

> [!warning] Diagram Alert
> Illustration showing the hormonal pathway in AIS: Testes secreting T and AMH. AMH blocks uterus formation. T cannot act on receptors, leading to no male internal organs and female external genitalia

#### Diagnosis
*   **History:** Primary amenorrhea in an adolescent with normal breast development but absent pubic hair. Family history of infertile "aunts" or sisters.
*   **Physical Exam:** Blind vaginal pouch, absence of uterus on bimanual exam, possible inguinal masses.
*   **Karyotype:** Definitive diagnosis showing **46,XY**.
*   **Hormonal Profile:** Male range testosterone, high LH.
*   **Imaging:** Ultrasound or MRI revealing absent uterus and intra-abdominal/inguinal testes.

#### Differential Diagnosis
It is crucial to distinguish AIS from **Mullerian Agenesis (Mayer-Rokitansky-Kuster-Hauser Syndrome)** and **Swyer Syndrome** (Pure Gonadal Dysgenesis).

| Feature | Complete AIS | Mullerian Agenesis (MRKH) | Swyer Syndrome (Gonadal Dysgenesis) |
| :--- | :--- | :--- | :--- |
| **Karyotype** | 46,XY | 46,XX | 46,XY |
| **Gonads** | Testes | Ovaries | Streak Gonads |
| **Uterus** | Absent | Absent (or rudimentary) | Present (Hypoplastic) |
| **Secondary Sexual Hair** | **Absent/Scanty** | **Normal** | **Normal** (Adrenal androgens work) |
| **Breast Development** | Present (Aromatization) | Present (Normal ovaries) | **Absent** (No estrogen) |
| **Testosterone Level** | Male levels (High) | Normal Female | Low/Female levels |

#### Management

**1. Gonadectomy (Removal of Testes):**
*   **Risk:** Undescended testes have a risk of malignancy, specifically **[[Gonadoblastoma]]** or **[[Dysgerminoma]]**.
*   **Timing for CAIS:** Surgery is usually **deferred until after puberty** (age 16–18). This allows endogenous testosterone to aromatize to estrogen, ensuring smooth spontaneous puberty and breast development.
*   **Timing for PAIS:** If there is virilization or ambiguity, early gonadectomy may be considered to prevent further virilization and preserve the female phenotype.

**2. Hormone Replacement Therapy (HRT):**
*   After gonadectomy, the patient becomes menopausal (no source of sex steroids).
*   **Estrogen therapy** is required to maintain bone density (prevent [[Osteoporosis]]) and cardiovascular health.

**3. Vaginal Creation:**
*   **Dilation:** Progressive vaginal dilation (Frank's method) is the first-line treatment to create a functional vagina.
*   **Surgery:** Vaginoplasty (e.g., McIndoe technique) if dilation fails.

**4. Counseling:**
*   Psychological support regarding gender identity (usually female) and infertility (patients are sterile due to absent uterus and eggs).
*   Genetic counseling for the family (X-linked transmission).

---
### Mnemonics for AIS vs. MRKH

**"MRKH has HAI R"**
*   **M**ullerian agenesis (MRKH) has **H**air (Pubic/Axillary) and **O**varies (XX).

**"AIS has NO HAIR"**
*   **A**ndrogen **I**nsensitivity has **S**canty hair and **T**estes (XY).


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
