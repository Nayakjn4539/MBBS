---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 262
---

# Development of Female Gonads

### Indifferent Stage of Gonadal Development
The development of the female gonads ([[ovaries]]) initially passes through an "indifferent stage" during which male and female gonads are morphologically indistinguishable. The gonads develop from three primary sources:
1. **[[Intermediate mesoderm]]**: Forms the longitudinal elevation known as the urogenital ridge (specifically, the portion lying medial to the mesonephros).
2. **Coelomic epithelium**: The mesodermal epithelium that covers the intermediate mesoderm.
3. **Primordial germ cells**: Originate in the epiblast/ectoderm, appear in the wall of the [[yolk sac]], and migrate to the developing gonad.

**Formation of the Genital Ridge and Sex Cords**
*   The coelomic epithelium proliferates and the underlying [[mesenchyme]] condenses to form the genital ridge.
*   The epithelial cells invade the underlying condensed mesoderm to form solid cords known as primary sex cords.
*   During the 5th week, the primordial germ cells migrate from the yolk sac along the dorsal mesentery of the hindgut to reach the genital ridge and intermix with the sex cords.

> [!warning] Diagram Alert
> cross section of an embryo showing the migration pathway of primordial germ cells from the yolk sac along the dorsal mesentery into the genital ridges

### Molecular Regulation of Female Gonadal Development
The differentiation of the indifferent gonad into an [[ovary]] is directed by the XX chromosomal complement and a specific cascade of genetic expressions:
*   **WNT4 gene**: The primary ovary-determining gene. It regulates the specification and differentiation of the ovary and the formation of the paramesonephric ducts (Müllerian ducts).
*   **DAX1 gene**: Up-regulated by WNT4 gene. It acts as an "anti-testis" gene by inhibiting the function of **SOX9** (which normally drives testicular differentiation and spermatogenesis).
*   **TAF1**: A transcription factor regulated by WNT4 gene that assists in proper ovarian differentiation.

*Mnemonic for female gonadal genetics:* **W**omen **D**evelop **O**varies (**W**NT4 upregulates **D**AX1 to form **O**varies).

### Differentiation of the Ovary
Unlike the development of the [[testis]], where sex cords penetrate deep into the medulla, ovarian development is characterized by the predominance of the cortex.

*   **Regression of Medullary Cords:** The initial primary sex cords do not extend deeply into the medulla. Instead, they fragment into small cellular masses and eventually degenerate. The remnant of these medullary structures forms a rudimentary network called the rete ovarii.
*   **Formation of Cortical Cords:** A second wave of cords, known as cortical cords, arises from the proliferating coelomic epithelium (surface epithelium) and extends into the underlying mesenchyme.
*   **Formation of Primordial Follicles:** The cortical cords break up into isolated cell clusters. Each cluster surrounds a single primordial germ cell (which differentiates into an oogonium) to form a [[primordial follicle]]. The surrounding epithelial cells become the follicular cells (granulosa cells).
*   **Stromal Differentiation:** The surrounding mesenchyme differentiates into the ovarian stroma and interstitial gland cells, which eventually produce steroid hormones like [[estrogen]].
*   **Absence of Tunica Albuginea:** Unlike the testis, a thick fibrous capsule ([[tunica albuginea]]) does not completely form immediately, allowing the germinal epithelium to remain active and potentially contribute to the ovary during late fetal development.

> [!warning] Diagram Alert
> side-by-side comparison of male and female gonadal differentiation showing medullary cord prominence in males and cortical cord prominence in females

### Descent of the Ovary
The ovaries initially develop in the lumbar region of the posterior abdominal wall and must descend into the true pelvis.
*   **Role of the Gubernaculum:** A fibromuscular band of mesenchyme called the gubernaculum extends from the lower pole of the developing ovary to the labium majus. 
*   **Uterine Attachment:** As the gubernaculum courses downward, it attaches to the lateral margin of the developing [[uterus]] (near the entry of the uterine tube).
*   **Adult Derivatives:** This secondary attachment arrests the descent of the ovary in the pelvis and divides the gubernaculum into two adult structures:
    1.  **Ligament of the ovary**: The cranial segment connecting the ovary to the uterus.
    2.  **Round ligament of the uterus**: The caudal segment extending from the uterus through the [[inguinal canal]] to terminate in the labium majus.

### Congenital Anomalies of the Ovary
*   **Ovarian Agenesis**: Complete absence of the ovary on one or both sides due to developmental failure.
*   **Ovarian Duplication**: The presence of an accessory ovary.
*   **Ectopic Ovary**: The ovary may descend beyond the pelvis, herniating into the inguinal canal or even reaching the labium majus (following the full path of the gubernaculum).
*   **Ovarian Teratoma**: A tumor arising from totipotent primordial germ cells that strayed during migration. These tumors can differentiate into varied tissues such as bone, cartilage, hair, and teeth.

### Homologues of the Genital System #pgobg 

| Embryonic Structure       | Female Derivative                                | Male Derivative                     |
| :------------------------ | :----------------------------------------------- | :---------------------------------- |
| **Indifferent gonad**     | Ovary                                            | Testis                              |
| **Primordial germ cells** | Ova                                              | Spermatozoa                         |
| **Sex cords (Cortex)**    | Ovarian follicles                                | Seminiferous tubules                |
| **Sex cords (Medulla)**   | Rete ovarii                                      | Rete testis                         |
| **Gubernaculum**          | ==Ligament of ovary & Round ligament of uterus== | Gubernaculum testis                 |
| **Mesonephric tubules**   | Epoophoron & Paroophoron (Vestigial)             | Vasa efferentia (Efferent ductules) |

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
