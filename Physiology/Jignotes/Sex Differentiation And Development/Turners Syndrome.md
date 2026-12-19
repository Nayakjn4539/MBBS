---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 991
---

# Turners Syndrome

### Turner's Syndrome (Gonadal Dysgenesis / Ovarian Agenesis)

> [!warning] Diagram Alert
> Karyotype showing 45,XO alongside a diagram of a female patient exhibiting classic clinical features of Turner's syndrome such as webbed neck, short stature, and streak ovaries

#### Genetics and Pathophysiology
*   **Chromosomal Abnormality:** The karyotype is **45, XO** (Monosomy X).
*   **Mechanism of Sex Differentiation:** Due to the complete or partial absence of a second [[Abnormal sex chromosome Constitutions|X chromosome]] and the absence of a Y chromosome, no testes develop. 
*   **Hormonal Impact:** Without testes, there is an absence of [[testosterone]] and [[Mullerian inhibiting substance]]. This causes the embryo to default to the development of female external genitalia and female internal duct structures.
*   **Gonadal Impact:** The ovaries fail to develop properly and undergo accelerated atresia, leaving behind rudimentary, non-functional fibrous tissue known as streak ovaries (ovarian dysgenesis).

#### Clinical Features
Individuals with Turner's syndrome present as phenotypic females but display a constellation of classic systemic and reproductive anomalies:
*   **Growth:** Short stature (Dwarfism).
*   **Head and Neck:** Characteristic webbing of neck and a low posterior hair line.
*   **Cardiovascular:** Congenital heart defects, most notably [[coarctation of aorta]].
*   **Skeletal:** Short 4th metacarpal bone.
*   **Reproductive & Sexual Development:**
    *   Absence of functional ovarian tissue.
    *   [[Primary amenorrhea]] (menstruation never occurs).
    *   Complete lack of sexual maturation at puberty (though delayed puberty may rarely occur in mosaic forms).
    *   Infertility.

| Category | Key Findings in Turner's Syndrome |
| :--- | :--- |
| **Genetic** | 45, XO Karyotype |
| **Gonadal** | Ovarian dysgenesis, rudimentary/streak gonads |
| **Phenotypic** | Female external genitalia, short stature, webbed neck |
| **Systemic** | Coarctation of aorta, short 4th metacarpal |

#### Treatment and Management
*   **Multidisciplinary Monitoring:** Patients require careful lifetime monitoring to avert and manage the consequences of associated cardiovascular defects and renal malformations.
*   **Hormonal Intervention:** 
    *   Girls displaying evidence of gonadal failure are treated with low-dose estrogen therapy to artificially evoke the physical changes of puberty.
    *   This is followed by the gradual replacement of mature [[estrogen]] levels to permit normal feminization and to preserve bone density.

#### Mnemonic for Clinical Features
Remember the acronym **SHORT**:
*   **S** – **S**hort stature & **S**hort 4th metacarpal
*   **H** – **H**airline low (posterior) & **H**eart defects (Coarctation of aorta)
*   **O** – **O**varian dysgenesis (leading to primary amenorrhea)
*   **R** – **R**udimentary gonads (lack of sexual maturation)
*   **T** – **T**hick / Webbed neck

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
