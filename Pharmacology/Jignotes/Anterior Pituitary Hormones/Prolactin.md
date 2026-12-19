---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 229
---

# Prolactin

### Overview of Prolactin
Prolactin (also known as mammotropin or lactogenic hormone) is a peptide hormone primarily synthesized and secreted by the lactotrophs of the anterior pituitary gland. 

*   **Primary Function:** The major physiological role of prolactin is the control and initiation of milk production (lactation) in the mammary gland. 
*   **Receptor Type:** The prolactin receptor is a single transmembrane domain receptor that belongs to the kinase-linked receptor family (related to [[cytokine receptors]]). These receptors are widely distributed throughout the body, including the brain, ovary, [[heart]], [[Anantomical development of lungs|lungs]], and immune system.

> [!warning] Diagram Alert
> Flowchart illustrating the hypothalamic-pituitary-prolactin axis, showing the inhibitory pathway of dopamine from the hypothalamus to the anterior pituitary, and the stimulatory reflex arc of suckling

### Regulation of Prolactin Secretion
Unlike other anterior pituitary hormones, the control of prolactin secretion is predominantly **inhibitory**.

*   **Inhibitory Control:** [[Dopamine Precursor - Levodopa|Dopamine]] (formerly known as prolactin release-inhibiting factor) is secreted by the [[Adrenal Gland\|hypothalamus]] into the hypophyseal portal system. It binds to D2 receptors on the pituitary lactotrophs to actively suppress prolactin release.
*   **Stimulatory Control:** Prolactin-releasing factor (PRF) promotes secretion. Additionally, the physiological act of suckling triggers a neural reflex that rapidly causes a 10- to 100-fold surge in blood prolactin levels within 30 minutes to maintain [[Physiology of Lactation|lactation]].

### Pathophysiology: Hyperprolactinemia[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]] is a common endocrine disorder characterized by elevated serum prolactin levels. 

**Common Causes:**
1.  **[[Pituitary Gland#Pituitary Adenomas|Pituitary adenomas]]** (specifically prolactinomas): Benign, prolactin-secreting tumors of the anterior pituitary gland.
2.  **Pharmacological Agents:** Drugs that act as dopamine antagonists remove the inhibitory control of dopamine, leading to excess prolactin release.
3.  **Hypothalamic/Pituitary Stalk Disorders:** Conditions that disrupt the transport of dopamine from the hypothalamus to the [[pituitary gland]].

**Clinical Manifestations:**
*   *In Females:* [[Amenorrhea]], galactorrhea (inappropriate milk discharge), anovulation, and infertility.
*   *In Males:* Decreased libido, impotence, and rarely galactorrhea.

### Pharmacotherapy of Hyperprolactinemia
The primary treatment for hyperprolactinemia and prolactin-secreting tumors involves dopamine receptor agonists. These agents effectively reduce prolactin secretion, restore fertility/ovulation, and frequently decrease the size of the [[pituitary adenoma]].

#### 1. [[Bromocriptine]]
*   **Mechanism of Action:** A semisynthetic ergot alkaloid that acts as a potent D2 receptor agonist (and weak D1 receptor agonist). 
*   **Pharmacokinetics:** Administered orally; undergoes extensive first-pass metabolism in the liver (only ~7% reaches systemic circulation). It has a short half-life ($t_{1/2}$ between 2 and 8 hours) requiring divided daily doses.
*   **Administration alternative:** Can be administered vaginally (2.5 mg once daily) to significantly reduce gastrointestinal side effects.
*   **Other indications:** Also utilized in the management of [[Parkinson's disease]] and[[Acromegaly]]].

#### 2. Cabergoline
*   **Mechanism of Action:** A long-acting D2 receptor agonist.
*   **Clinical Use:** Highly efficacious; over time, it can shrink the prolactinoma to the extent that the drug can eventually be discontinued without recurrence of hyperprolactinemia. Generally preferred over bromocriptine due to its longer duration of action and better tolerability.

#### 3. Quinagolide
*   **Mechanism of Action:** A non-ergot D2 receptor agonist.
*   **Clinical Pearl:** Should **not** be used in patients where pregnancy is intended.

### Drug-Induced Prolactin Alterations

| Drug Category | Mechanism | Effect on Prolactin | Examples |
| :--- | :--- | :--- | :--- |
| **Dopamine Antagonists** | Blockade of D2 receptors on lactotrophs | **Increase** (Hyperprolactinemia) | [[Chlorpromazine]], Haloperidol, [[Metoclopramide]], [[Domperidone]] |
| **Dopamine Agonists** | Activation of D2 receptors on lactotrophs | **Decrease** | Bromocriptine, Cabergoline, Quinagolide, [[Dopamine Precursor - Levodopa\|Levodopa]] |

> **Mnemonic for drugs causing Hyperprolactinemia:**
> **"MAD Prolactin"**
> **M**etoclopramide
> **A**ntipsychotics (Typical, e.g., Haloperidol, Chlorpromazine)
> **D**omperidone
> *(These drugs make prolactin levels go "MAD" / crazy high)*

> **Mnemonic for Dopamine Agonists treating Hyperprolactinemia:**
> **"C-B-Q"** (Can Block Quantities of Prolactin)
> **C**abergoline
> **B**romocriptine
> **Q**uinagolide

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
