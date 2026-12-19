---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 990
---

# Complete Androgen Resistance

### Complete Androgen Resistance Syndrome

Complete Androgen Resistance Syndrome, also widely known as [[Testicular Feminization Syndrome]] or [[Androgen Insensitivity Syndrome]] (AIS), is a genetic disorder of sex differentiation. It is a classic form of [[male pseudohermaphroditism]] where a genetic male (46, XY) develops female external physical characteristics due to a complete inability of target tissues to respond to male sex hormones.

#### Genetics and Pathophysiology
*   **Karyotype:** 46, XY (Genetic male).
*   **Gene Mutation:** The condition is caused by mutations in the androgen receptor gene, which is located on the [[Abnormal sex chromosome Constitutions|X chromosome]]. 
*   **Receptor Defect:** The mutation results in a complete loss of function in the androgen receptor. Even though male sex hormones are produced, the target tissues are entirely insensitive to them. 
*   *Note on Severity:* Defects in this receptor can range from minor to severe. While mild defects may merely cause infertility with or without [[gynecomastia]], a complete loss of receptor function leads to full Complete Androgen Resistance.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of complete androgen resistance from androgen receptor gene mutation on the X chromosome to the resulting hormonal and phenotypic outcomes

#### Hormonal Profile
*   **[[Testosterone]]:** Secreted at normal or even elevated rates by the testes. 
*   **Müllerian-inhibiting substance (MIS):** Also known as anti-Müllerian hormone. It is secreted normally by the testes.

#### Genital Tract Differentiation
Because the fetus has functioning testes that secrete both testosterone and Müllerian-inhibiting substance, but the body cannot respond to the testosterone, the anatomical development presents a distinct mismatch:

*   **Gonads:** Testes are present but typically remain undescended (located in the abdomen or inguinal canal). They contain immature seminiferous tubules and no [[spermatogenesis]] occurs.
*   **Internal Genitalia:** The presence of Müllerian-inhibiting substance causes the normal regression of the Müllerian ducts. Consequently, the patient does not develop female internal genitalia (there is no [[uterus]], no [[fallopian tubes]], and no upper [[vagina]]). 
*   **External Genitalia:** Due to the complete lack of androgen action (which is required to virilize the external genitalia), the external genitalia develop entirely along the female pattern. A vagina is present but ends blindly (a blind vaginal pouch).

#### Clinical Presentation at Puberty
Individuals with this syndrome appear female externally and are consistently raised as girls. The condition often goes undiagnosed until puberty.
*   **[[Primary amenorrhea]]:** The most common presenting complaint. Menstruation cannot occur because the patient lacks a uterus and [[ovaries]].
*   **Breast Development:** Enlarged breasts develop normally at puberty. This occurs because the elevated levels of testosterone are peripherally converted (aromatized) into [[estrogens]], which act unopposed by androgens.
*   **Body Hair:** Patients typically exhibit scanty or completely absent pubic hair and axillary hair, as the growth of terminal hair in these regions is strictly androgen-dependent.

#### Summary of Sex Differentiation in Complete Androgen Resistance

| Feature | Status in Complete Androgen Resistance | Reason |
| :--- | :--- | :--- |
| **Genetic Sex** | 46, XY | Presence of Y chromosome and SRY gene. |
| **Gonadal Sex** | Testes (Undescended) | SRY gene initiates normal testicular development. |
| **Internal Ducts** | Absent | MIS causes Müllerian regression; lack of androgen response prevents Wolffian duct development. |
| **External Genitalia** | Female (with blind vagina) | Lack of androgen receptor response forces the default female external development. |
| **Secondary Sex Characteristics** | Female breasts, no pubic hair | Peripheral conversion of testosterone to estrogens; body hair requires androgen action. |

#### Mnemonic
To easily remember the key clinical and physiological features, use the acronym **CAIS** (Complete Androgen Insensitivity Syndrome):
*   **C** - **C**hromosomally XY (Genetic male)
*   **A** - **A**menorrhea (Primary) and **A**bsent uterus/axillary hair
*   **I** - **I**nsensitive androgen receptors
*   **S** - **S**ecretes normal/high Testosterone and MIS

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
