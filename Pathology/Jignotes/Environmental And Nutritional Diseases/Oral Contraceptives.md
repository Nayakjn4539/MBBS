---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 321
---

# Oral Contraceptives

**Overview and Mechanism of Action**
Millions of women worldwide use hormonal contraception. 
*   **Composition**: Oral contraceptives (OCs) almost always contain a synthetic [[Cholesterol to steroid hormones|estradiol]] combined with a variable amount of a progestin. Some preparations contain only [[progestins]].
*   **Mechanism**: They exert their contraceptive effect primarily by inhibiting [[ovulation]] or preventing [[implantation]] of the fertilized ovum.
*   **Formulations**: Currently prescribed OCs contain much smaller amounts of [[estrogens]] (as little as 20 µg of ethinyl estradiol) compared to earlier formulations, which significantly reduces the incidence of side effects. Besides oral pills, transdermal and implantable formulations are also available.

**Pathological Associations and Adverse Effects**
Epidemiological studies have highlighted several associations between the use of oral contraceptives and various disease states, and results should be interpreted in the context of the dosage and the delivery system.

#### 1. Hepatic Effects
The liver is one of the primary organs affected by the metabolism of oral contraceptives.
*   **Hepatic adenoma**: There is a well-defined and strongly established association between the use of oral contraceptives and the development of benign hepatic adenoma.
*   **[[Focal nodular hyperplasia]]**: The etiology of this benign, tumour-like hepatic lesion is not entirely known, but focal nodular hyperplasia is observed more commonly in women taking oral contraceptives.
*   **Cholestasis**: Estrogens and oral contraceptive agents can induce intrahepatic cholestasis.

#### 2. Cardiovascular and Haemodynamic Effects
*   **[[Thrombosis]] and [[Hypercoagulability]]**: Oral contraceptive use creates a secondary (acquired) hypercoagulable state. The hyperestrogenic state induced by these agents increases the risk of developing deep vein thrombosis and thromboembolism.

#### 3. Metabolic Effects
*   **[[Porphyria]]**: In individuals with underlying genetic defects of haem synthesis, oral contraceptives can act as a precipitating factor. They are known to trigger acute symptoms and attacks in conditions like [[acute intermittent porphyria]].

**Mnemonic for Adverse Effects of Oral Contraceptives:**
Remember the acronym **HATCH**:
*   **H**epatic adenoma / Hypercoagulability
*   **A**cute intermittent porphyria trigger
*   **T**hrombosis
*   **C**holestasis
*   **H**yperplasia (Focal nodular hyperplasia)

**Summary Table of Oral Contraceptive Adverse Effects**

| Organ System / Category | Associated Lesion / Effect |
| :--- | :--- |
| **Hepatic** | Hepatic adenoma, Focal nodular hyperplasia, Cholestasis |
| **Cardiovascular** | Acquired Hypercoagulability, Thrombosis |
| **Metabolic** | Trigger for acute attacks in Porphyria |

> [!warning] Diagram Alert
> flowchart showing the systemic effects and complications of oral contraceptive use, branching into hepatic, cardiovascular, and metabolic categories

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
