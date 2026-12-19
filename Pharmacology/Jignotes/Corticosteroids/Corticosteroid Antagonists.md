---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 278
---

# Corticosteroid Antagonists

### Overview of Corticosteroid Antagonists

Corticosteroid antagonists are pharmacological agents that counteract the effects of endogenous corticosteroids (such as [[cortisol]] and [[aldosterone]]) either by directly blocking their specific receptors or by inhibiting the biosynthetic enzymes required for their production. These drugs are primarily utilized in the management of conditions characterized by excess steroid hormone production, such as [[Cushing Syndrome|Cushing's syndrome]], [[Primary Hyperaldosteronism\|hyperaldosteronism]], and certain hormone-dependent malignancies.

> [!warning] Diagram Alert
> Flowchart depicting the adrenal steroidogenesis pathway and the specific enzymatic steps inhibited by Metyrapone, Ketoconazole, and Etomidate.

---

### Inhibitors of Corticosteroid Biosynthesis (Steroidogenesis Inhibitors)

These agents reduce the synthesis of [[adrenal steroids]] by competitively inhibiting various enzymes in the steroidogenesis pathway.

#### 1. Metyrapone
*   **Mechanism of Action:** Metyrapone selectively inhibits the enzyme CYP11B1 (also known as 11-β-hydroxylase). This enzyme is responsible for the final step of cortisol synthesis, converting 11-deoxycortisol to cortisol.
*   **Therapeutic Uses:** It is indicated for the treatment of hypercortisolism and serves as adjunctive therapy following pituitary irradiation.
*   **Dosage:** Administered at doses up to 4 g/day to maximally decrease [[steroidogenesis]].
*   **Adverse Effects:** Chronic administration can lead to [[hirsutism]] and [[Systemic hypertension|hypertension]] due to the accumulation of precursor [[androgens]] and [[mineralocorticoids]] shunted through alternative pathways.

#### 2. Etomidate
*   **Overview:** Etomidate is primarily classified as a short-acting intravenous anesthetic.
*   **Mechanism of Action:** Similar to metyrapone, it inhibits the 11-β-hydroxylase enzyme involved in [[Cholesterol to steroid hormones#Adrenal Steroidogenesis|adrenal steroidogenesis]]. 
*   **Therapeutic Uses:** It is used off-label for the rapid control of hypercortisolism. It is particularly useful for [[sedation]] in acutely critically ill patients with cardiovascular dysfunction.
*   **Adverse Effects:** Prolonged infusion is highly dangerous as it causes extended suppression of plasma cortisol and aldosterone levels. Other side effects include injection site pain, involuntary skeletal muscle movements, nausea, and vomiting. 

#### 3. Ketoconazole
*   **Overview:** Though primarily an antifungal drug, [[ketoconazole]] potently inhibits multiple cytochrome P450 enzymes involved in steroid synthesis.
*   **Therapeutic Uses:** It is effectively used to reduce the signs and symptoms of Cushing's syndrome, particularly in patients with an underlying adrenal tumor.

#### 4. Mitotane
*   **Mechanism of Action:** Mitotane exerts a direct cytotoxic effect on the [[adrenal cortex]].
*   **Therapeutic Uses:** Used to achieve a "medical adrenalectomy" in severe or inoperable cases of adrenocortical carcinoma.

#### 5. Aminoglutethimide
*   **Mechanism of Action:** Acts broadly as a steroid hormone synthesis inhibitor. 

| Drug | Primary Enzyme/Target Inhibited | Main Clinical Indication | Notable Adverse Effects |
| :--- | :--- | :--- | :--- |
| **Metyrapone** | CYP11B1 (11-β-hydroxylase) | Hypercortisolism | Hirsutism, hypertension |
| **Etomidate** | 11-β-hydroxylase | Rapid control of hypercortisolism (off-label) | Cortisol suppression, injection pain |
| **Ketoconazole** | Multiple cytochrome P450 enzymes | Cushing's syndrome | Hepatotoxicity (class effect) |
| **Mitotane** | Adrenal cortex (cytotoxic) | Medical adrenalectomy | Cytotoxic side effects |

---

### Mineralocorticoid Receptor Antagonists (Aldosterone Antagonists)

These drugs act as competitive antagonists at the mineralocorticoid receptor (or aldosterone receptor), primarily exerting their effects as [[potassium-sparing diuretics]]. They prevent the sodium-retaining and potassium-excreting actions of aldosterone in the [[collecting duct]].

#### 1. Spironolactone
*   **Mechanism of Action:** Non-selective antagonist of the aldosterone receptor. 
*   **Therapeutic Uses:** Highly effective in the treatment of hypertension combined with [[edema]], cirrhotic edema, [[Heart failure|congestive heart failure]], and resistant hypertension. 
*   **Adverse Effects:** Because it also interacts with other steroid receptors, it commonly causes [[gynecomastia]] in males. It also carries a significant risk of causing [[hyperkalemia]] and [[metabolic acidosis]]. 

#### 2. Eplerenone
*   **Mechanism of Action:** A more highly selective blocker of the aldosterone receptor.
*   **Therapeutic Uses:** Used in the management of heart failure.
*   **Adverse Effects:** Shares the risk of hyperkalemia with spironolactone, but due to its high selectivity, it does not typically cause gynecomastia.

> **Mnemonic:** To remember Spironolactone's side effects: **"S-P-I-R-O"**
> **S**pares **P**otassium (causes hyperkalemia)
> **I**nhibits **R**eceptors of **O**ther hormones (causes gynecomastia/anti-androgen effects)

| Feature | Spironolactone | Eplerenone |
| :--- | :--- | :--- |
| **Receptor Selectivity** | Low (binds androgen receptors & progesterone receptors) | High (selective for aldosterone receptor) |
| **Primary Indication** | Cirrhotic edema, resistant hypertension, heart failure | Heart failure |
| **Risk of Gynecomastia** | High | Low |
| **Potassium Effect** | Hyperkalemia | Hyperkalemia |

---

### Glucocorticoid Receptor Antagonists

#### Mifepristone
*   **Overview:** Although primarily recognized as an antiprogestin, [[Corticosteroid Antagonists#Mifepristone|mifepristone]] also exhibits potent antagonistic activity at the glucocorticoid receptor. 
*   **Clinical Context:** It is utilized in obstetrics for the management of [[postpartum hemorrhage]] and as an abortifacient.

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
