---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 232
---

# Prolactin Inhibitors

#### Overview of [[Prolactin]]
*   Prolactin is a peptide hormone secreted by the anterior pituitary gland (specifically by [[lactotropes]]).
*   It is also known as mammotropin or lactogenic hormone.
*   Unlike other anterior pituitary hormones, the control of prolactin secretion is mainly inhibitory.
*   [[Dopamine Precursor - Levodopa|Dopamine]], secreted by the [[Adrenal Gland\|hypothalamus]], acts as the primary physiological inhibitor of prolactin secretion.
*   Drugs that act as dopamine antagonists (e.g., [[chlorpromazine]], haloperidol, [[metoclopramide]]) block this inhibitory control and cause an increase in prolactin levels.

> [!warning] Diagram Alert
> flow chart showing the hypothalamic-pituitary axis with dopamine exerting inhibitory control over prolactin secretion from lactotropes, and the site of action of dopamine agonists

#### Mechanism of Action
*   Prolactin inhibitors are primarily dopamine receptor agonists.
*   They interact with and activate D2 receptors on the lactotropes of the anterior pituitary, mimicking the action of endogenous dopamine to suppress prolactin production and release.
*   By reducing prolactin levels, these drugs relieve the inhibitory effect of hyperprolactinaemia on [[ovulation]] and can decrease the size of prolactin-secreting pituitary adenomas (prolactinomas).

#### Major Prolactin Inhibitory Drugs
##### 1. [[Bromocriptine]]
*   **Chemistry**: A semisynthetic ergot alkaloid derivative.
*   **Receptor Action**: Interacts primarily with D2 receptors to inhibit prolactin release. To a lesser extent, it also activates D1 dopamine receptors. It possesses weak antidopaminergic, partial agonistic, and antagonistic actions on alpha adrenergic receptors and serotonergic receptors.
*   **Pharmacokinetics**:
    *   Well absorbed orally, but only 7% of the dose reaches the systemic circulation due to extensive first-pass metabolism in the liver.
    *   Has a short elimination half-life of 2 to 8 hours, requiring administration in divided doses.
    *   Can be administered vaginally (e.g., 2.5 mg once daily) to significantly reduce gastrointestinal side effects.
*   **Adverse Effects**: Include gastrointestinal upset, vomiting (via the chemoreceptor trigger zone), and potential worsening of vasospasm in patients with peripheral vascular disease due to its vasoconstrictor activity.

##### 2. Cabergoline
*   **Pharmacology**: A potent dopamine receptor agonist that is often preferred over bromocriptine due to very high efficacy.
*   **Clinical Effect**: Exceptionally effective at reducing prolactin levels and decreasing the size of the adenoma. Over time, the tumor may shrink enough that the drug can be discontinued without the recurrence of hyperprolactinaemia. 

##### 3. Quinagolide
*   **Pharmacology**: A non-ergot dopamine receptor agonist used to effectively reduce prolactin levels.
*   **Precaution**: It is strictly advised that quinagolide should not be used when pregnancy is intended.

#### Therapeutic Indications
*   **Hyperprolactinaemia**: The initial treatment of choice for prolactin-secreting pituitary adenomas (prolactinomas). Surgery and radiation are reserved for patients who do not respond or are intolerant to dopamine receptor agonists.
*   **Amenorrhea-Galactorrhea Syndrome**: Normalizes menstrual cycles and stops inappropriate milk production.
*   **Infertility**: Relieves the inhibitory effect of high prolactin on ovulation, permitting patients to conceive.
*   **[[Acromegaly]]**: Used as an adjunctive treatment.
*   **Parkinsonism**: Acts in the striatum as an antiparkinsonian agent.

#### Contraindications and Precautions
*   **Peripheral Vascular Disease**: Ergot derivatives like bromocriptine can lead to worsening of vasospasm due to their strong vasoconstrictor activity and should be avoided in these patients.
*   **Pregnancy**: While bromocriptine permits conception in anovulatory females and is often safely managed, quinagolide must not be used when attempting to conceive.

#### Summary Table: Prolactin Inhibitors
| Drug | Drug Class / Origin | Route of Administration | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **Bromocriptine** | Semisynthetic ergot alkaloid | Oral, Vaginal | Extensive first-pass metabolism; short half-life (2-8 hrs); vaginal route reduces GI side effects. |
| **Cabergoline** | Dopamine receptor agonist | Oral | High efficacy; can significantly shrink prolactinomas allowing eventual discontinuation. |
| **Quinagolide** | Dopamine receptor agonist | Oral | Effectively reduces prolactin; specifically contraindicated if pregnancy is intended. |

> **Mnemonic to remember Prolactin Inhibitors:**
> **"B-C-Q stops the Milk Queue"**
> **B** = **Bromocriptine**
> **C** = **Cabergoline**
> **Q** = **Quinagolide**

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
