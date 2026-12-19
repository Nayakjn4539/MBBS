---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 307
---

# Progestins

### Classification of Progestins
Progestins are classified into natural and synthetic preparations:
*   **Natural Progestin**: [[Progesterone]]
*   **Synthetic Progestins**: Norethindrone, Ethynodiol, Norgestrel, Levonorgestrel, and Medroxyprogesterone acetate (MPA).

### Mechanism of Action
Progestins exert their effects by interacting with intracellular receptors:
*   The highly lipid-soluble hormone penetrates the [[cell membrane]] and binds to a specific **cytoplasmic receptor**.
*   This binding exposes the receptor's DNA binding domain.
*   The receptor-hormone complex then translocates to the [[nucleus]], where it binds to specific [[Gene|genes]].
*   This interaction initiates DNA-mediated **mRNA synthesis**, which directs the synthesis of specific functional [[Protein|proteins]] that alter cellular function.

> [!warning] Diagram Alert
> Flowchart of the mechanism of action of progestins from entering the cell membrane to the synthesis of functional proteins

### Therapeutic Uses
Progestins have a wide range of clinical applications in reproductive endocrinology:
*   **[[Human Immunodeficiency Virus#Contraception|Contraception]]**: Used either alone (e.g., [[progestin-only pills]], implants like Norplant containing levonorgestrel, or depot injections) or in combination with [[estrogens]] as combined oral contraceptive pills. They primarily act by causing the **inhibition of ovulation** and by making the endometrium unsuitable for implantation.
*   **Dysfunctional uterine bleeding**: Used to regulate and stabilize the shedding of the endometrium.
*   **[[Dysmenorrhea]]**: Prescribed to relieve painful menstrual cramps.
*   **[[Endometriosis]]**: Suppresses the growth of ectopic endometrial tissue.

### Progesterone Antagonists and Modulators
Drugs that antagonize or modulate the progesterone receptor are clinically significant:
*   **[[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (RU 486)**: A potent competitive antagonist of progesterone and [[glucocorticoids]].
    *   **Uses**: Widely utilized as an abortifacient for the termination of pregnancy in the first trimester (often administered in combination with the prostaglandin analog [[misoprostol]]). It is also used for post-coital contraception and the management of [[Cushing Syndrome|Cushing's syndrome]].
    *   *Note*: It is not used for [[postpartum hemorrhage]].
*   **Ulipristal acetate**: Functions as a **selective progesterone receptor modulator** (SPRM).

### Physiological and Pharmacokinetic Considerations
*   During pregnancy, elevated circulating progesterone levels lead to a reduction in gut motility and a prolonged gastric emptying time, which can consequently delay the absorption of other orally administered drugs.
*   Progesterone also induces enzymes in the liver, which can accelerate the hepatic metabolism of various drugs during pregnancy.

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
