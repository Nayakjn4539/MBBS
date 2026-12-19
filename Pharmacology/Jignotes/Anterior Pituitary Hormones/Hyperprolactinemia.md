---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 230
---

# Hyperprolactinemia

Hyperprolactinemia is a relatively common endocrine disorder characterized by abnormally elevated levels of [[prolactin]] in the blood. Prolactin (also known as mammotropin or lactogenic hormone) is a peptide hormone synthesized and secreted by the [[lactotropes]] of the anterior pituitary gland. 

> [!warning] Diagram Alert
> Flowchart showing the hypothalamic-pituitary axis regulation of prolactin, highlighting dopamine's inhibitory pathway and the site of action for dopamine agonists and antagonists

#### Physiological Regulation of Prolactin
Unlike most other anterior pituitary hormones, the control of prolactin secretion is predominantly **inhibitory**. 
*   **The primary inhibitor:** [[Dopamine Precursor - Levodopa|Dopamine]], secreted by the [[Adrenal Gland\|hypothalamus]], acts as the primary [[prolactin-inhibiting hormone]] (PIH).
*   **Mechanism:** Dopamine travels via the portal circulation and binds to D2 receptors on the pituitary lactotropes, effectively suppressing the synthesis and release of prolactin.

#### Etiology
Hyperprolactinemia generally results from either disruptions in the hypothalamic-pituitary axis or from exogenous drug administration.
1.  **Pathological Causes:**
    *   Prolactin-secreting pituitary adenomas (Prolactinomas) are the most common cause.
    *   Hypothalamic disorders or pituitary stalk lesions (disrupting the delivery of dopamine to the anterior pituitary).
2.  **Pharmacological Causes (Drug-Induced):**
    *   Drugs that act as dopamine antagonists block the inhibitory effect of dopamine on D2 receptors, thereby causing a surge in prolactin levels.

> **Mnemonic for Drug-Induced Hyperprolactinemia:**
> Think of the drugs that act as **CHaM**pions in raising prolactin levels (Dopamine Antagonists):
> *   **C** - [[Chlorpromazine]] (typical antipsychotic)
> *   **Ha** - Haloperidol (typical antipsychotic)
> *   **M** - [[Metoclopramide]] (prokinetic / antiemetic)

#### Clinical Manifestations
Elevated prolactin levels produce distinct clinical syndromes, largely by suppressing the gonadal axis.
*   **In Females:** [[Amenorrhea]], galactorrhea (inappropriate milk production), and infertility (due to the inhibitory effect of hyperprolactinemia on ovulation).
*   **In Males:** Loss of libido, impotence, and infertility. 

#### Pharmacotherapy: Dopamine Receptor Agonists
Because dopamine inhibits prolactin secretion, dopamine receptor agonists possess very high efficacy and are regarded as the **initial treatment of choice** for hyperprolactinemia and prolactinomas.

**Mechanism of Action:** 
These agents activate D2 receptors on lactotropes, mimicking endogenous dopamine. This decreases prolactin secretion and significantly reduces the size of the [[pituitary adenoma]], subsequently relieving the inhibitory effect on ovulation. 

| Drug | Key Characteristics & Pharmacokinetics | Clinical Pearls |
| :--- | :--- | :--- |
| **[[Bromocriptine]]** | - Semisynthetic ergot alkaloid. <br>- Primarily a D2 receptor agonist (also weakly activates D1 receptors). <br>- Short half-life (2–8 hours), requiring divided doses. <br>- Undergoes extensive first-pass metabolism (only 7% reaches systemic circulation). | - The standard prototype agent. <br>- Can be administered via the vaginal route (e.g., 2.5 mg once daily) to drastically reduce gastrointestinal side effects. |
| **Cabergoline** | - Longer-acting dopamine agonist. | - Highly effective. Over time, it may shrink the prolactinoma enough to allow the drug to be discontinued without recurrence of hyperprolactinemia. |
| **Quinagolide** | - Non-ergot dopamine agonist. | - Effectively reduces prolactin levels. <br>- **Contraindication:** Should *not* be used when pregnancy is intended. |

#### Alternative Management
While dopamine receptor agonists are the mainstay, alternative interventions are reserved for specific scenarios:
*   **Surgery and Irradiation:** Reserved strictly for patients who do not respond to medical therapy or are severely intolerant to the adverse effects of dopamine receptor agonists.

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
