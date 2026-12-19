---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 994
---

# Thelarche

**Definition and Overview**
*   Thelarche is the primary and typically the first physical manifestation of puberty in females.
*   It is clinically defined as the onset of breast development or the appearance of the breast bud.

> [!warning] Diagram Alert
> timeline illustrating the sequence of female pubertal events starting with thelarche, followed by pubarche, and ending with menarche

**Sequence of Female Pubertal Events**
Female puberty follows a well-defined chronological progression. Thelarche acts as the herald for the subsequent stages of sexual maturation.

| Stage | Medical Term | Characteristic Features |
| :--- | :--- | :--- |
| **1st Event** | Thelarche | Onset of breast development and appearance of breast buds. |
| **2nd Event** | [[Pubarche]] | Development of pubic hair and axillary hair. |
| **3rd Event** | [[Menarche]] | The first menstrual period (initial cycles are generally [[anovulatory cycles]]). |

*Mnemonic for the sequence of female puberty:* **T**he **P**uberty **M**arch
1. **T**helarche
2. **P**ubarche
3. **M**enarche

**Physiological and Structural Changes**
During thelarche, specific morphological changes occur within the rudimentary mammary glands to transition them from a prepubertal state:
*   **Breast Bud Formation:** The earliest palpable subareolar breast tissue develops.
*   **Ductal Proliferation:** Under hormonal influence, the existing tiny mammary ducts begin to sprout, elongate, and proliferate extensively into the underlying dermis and subcutaneous tissue.
*   **Fat Deposition:** There is a marked increase in adipose tissue deposition surrounding the developing ductal system, which contributes significantly to the increasing size and contour of the developing breasts.

**Hormonal Regulation of Thelarche**
The initiation of thelarche is heavily dependent on the maturation of the [[hypothalamo-pituitary-ovarian axis]] and the resulting surge in gonadal hormones:
*   **[[Estrogen]]:** This is the primary driver of thelarche. Increasing secretion of estrogen from the [[ovaries]] directly stimulates ductal proliferation and the characteristic fat deposition in the breasts.
*   **[[Progesterone]]:** While estrogen drives initial ductal growth at thelarche, progesterone (which becomes more prominent in the luteal phase after menarche) is responsible for the subsequent cyclic growth of mammary glands.
*   **[[Gonadotropins]]:** Increased release of [[luteinizing hormone]] and [[follicle-stimulating hormone]] from the anterior pituitary stimulates the ovarian follicles to produce the estrogen necessary for these structural changes to occur.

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
