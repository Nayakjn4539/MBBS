---
status: pending
tags: []
subject: Pharmacology
topic: Anterior Pituitary Hormones
up: 231
---

# Drugs Enhancing Prolactin Secretion

### Physiological Regulation of Prolactin

*   [[Prolactin]] is a peptide hormone secreted by the lactotrophs of the anterior pituitary gland.
*   Unlike other anterior pituitary hormones, the primary control of prolactin secretion is *inhibitory*. 
*   [[Dopamine Precursor - Levodopa|Dopamine]] is secreted by the neurons of the [[Adrenal Gland\|hypothalamus]] (specifically the [[arcuate nucleus]]) into the hypophyseal portal blood.
*   Dopamine acts on D2 receptors on lactotrophs to tonically suppress prolactin release.
*   Therefore, any drug that directly blocks D2 receptors, depletes central dopamine, or inhibits dopamine release will enhance prolactin secretion, leading to[[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]]].

> [!warning] Diagram Alert
> Flowchart illustrating the hypothalamic-pituitary axis for prolactin, highlighting the inhibitory dopamine pathway from the arcuate nucleus to the anterior pituitary D2 receptors, and indicating sites where antagonist drugs intercept this pathway to increase prolactin release

---

### Mechanisms and Classes of Drugs Enhancing Prolactin Secretion

#### 1. Dopamine Antagonists (D2 Receptor Antagonists)
These drugs block the inhibitory action of dopamine directly at the anterior pituitary gland, leading to a marked increase in prolactin levels.

| Drug Class | Examples | Mechanism & Notes |
| :--- | :--- | :--- |
| **Typical Antipsychotics** (Neuroleptics) | [[Chlorpromazine]], Haloperidol, Fluphenazine, [[Thioridazine]] | Potent blockade of D2 receptors in the tuberoinfundibular pathway. Routinely elevate prolactin. |
| **[[Atypical Antipsychotics]]** | [[Risperidone]], [[Paliperidone]] | High propensity to cause hyperprolactinemia. *(Note: [[Clozapine]], [[Olanzapine]], and [[Quetiapine]] have a lower risk as they dissociate rapidly from D2 receptors)*. |
| **Prokinetic Agents** & **Antiemetics** | [[Metoclopramide]], [[Domperidone]], [[Levosulpiride]] | Block D2 receptors in the chemoreceptor trigger zone and [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. **Domperidone** poorly crosses the [[Blood-Brain Barrier\|blood-brain barrier]] but effectively increases prolactin because the anterior pituitary gland lies outside the blood-brain barrier. |

#### 2. Dopamine Depleting Agents
These agents interfere with the synthesis or vesicular storage of [[catecholamines]], thereby reducing the amount of dopamine available to inhibit lactotrophs.
*   **Reserpine**: Irreversibly blocks the vesicular monoamine transporter 2 (VMAT2), preventing dopamine storage in vesicles.
*   **Methyldopa**: Acts as a false substrate and centrally depletes dopamine levels, diminishing the inhibitory tone.

#### 3. Mu-Opioid Receptor Agonists
*   **Examples**: [[Morphine]], [[Methadone]], [[Fentanyl]].
*   **Mechanism**: These drugs act presynaptically on dopamine-releasing nerve terminals within the arcuate nucleus of the hypothalamus. They inhibit the release of dopamine, thereby removing the inhibitory brake on the anterior pituitary gland and stimulating prolactin secretion.

#### 4. Histamine H2 Receptor Antagonists
*   **Example**: [[Cimetidine]].
*   **Mechanism**: Blocks H2 receptors and has weak antiandrogenic effects. It is a well-known cause of drug-induced galactorrhea and [[gynecomastia]] in clinical practice.

#### 5. Hormonal Agents
*   **Examples**: [[Estrogens]], [[Oral contraceptive pills]], [[Hormone replacement therapy]].
*   **Mechanism**: Estrogens directly stimulate the anterior pituitary gland, upregulating prolactin gene transcription and inducing the proliferation of lactotrophs.

---

### Clinical Consequences of Drug-Induced Hyperprolactinemia

Elevated prolactin levels inhibit the release of [[gonadotropin-releasing hormone]] (GnRH) from the hypothalamus, which subsequently decreases the secretion of [[luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) and [[follicle-stimulating hormone]] (FSH), leading to a state of hypogonadotropic hypogonadism.

*   **In Females**:
    *   **Galactorrhea** (inappropriate milk secretion)
    *   **[[Amenorrhea]]** or **[[Oligomenorrhea]]** (menstrual irregularities)
    *   **Anovulation** and **Infertility**
*   **In Males**:
    *   **Gynecomastia** (breast enlargement)
    *   **[[Erectile dysfunction]]** (Impotence)
    *   **Decreased libido** 
    *   **Infertility** (due to decreased [[spermatogenesis]])
*   **Long-Term Complications (Both Sexes)**:
    *   **[[Osteoporosis]]** and reduced bone mineral density due to prolonged suppression of gonadal steroids ([[estrogen]] and [[testosterone]]).

---

### Funny & Easy to Remember Mnemonic

To remember the major groups of drugs that increase prolactin secretion, use the mnemonic **"PROLACTIN"**:

*   **P** - **Phenothiazines** (e.g., Chlorpromazine) / **Paliperidone**
*   **R** - **Risperidone** / **Reserpine**
*   **O** - **Opioids** (e.g., Morphine) / **[[Oral contraceptives]]**
*   **L** - **Levosulpiride**
*   **A** - **Antiemetics** (e.g., Metoclopramide)
*   **C** - **Cimetidine**
*   **T** - **Antidepressant Drugs** (rarely cause mild elevation)
*   **I** - **Inhibitors of dopamine** (general class mechanism)
*   **N** - **Neuroleptics** (e.g., Haloperidol)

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
