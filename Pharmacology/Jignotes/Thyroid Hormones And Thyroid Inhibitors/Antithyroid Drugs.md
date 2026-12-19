---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 240
---

# Antithyroid Drugs

### Classification of Antithyroid Drugs

Antithyroid drugs reduce the level of circulating [[thyroid hormones]] by decreasing their synthesis, interfering with their release, or destroying thyroid tissue. They are classified into the following major categories:

1. **Thyroid hormone synthesis inhibitors (Thioamides / Thioureylenes)**: Propylthiouracil, Methimazole, and Carbimazole.
2. **Inhibitors of iodide trapping (Anion inhibitors)**: Thiocyanates and Perchlorates.
3. **Hormone release inhibitors**: [[Iodine]], organic iodides, and Iodides of sodium and potassium.
4. **Thyroid tissue destroyers**: [[Radioactive Iodine]] (131I).
5. **Adjuvant drugs**: Beta adrenergic receptor antagonists (e.g., Propranolol) and [[Calcium channel blockers]].

> [!warning] Diagram Alert
> Flowchart illustrating the steps of thyroid hormone synthesis within the thyroid follicle and the specific sites where different classes of antithyroid drugs exert their inhibitory effects

---

### 1. Thyroid Hormone Synthesis Inhibitors (Thioamides)

The thioureylenes, belonging to the thioamides family, are the primary drugs used for clinical management of hyperthyroid states. Propylthiouracil (PTU) serves as the prototype for this class.

#### Mechanism of Action
* **Central Action:** Thioamides competitively inhibit the [[thyroid peroxidase]] enzyme. This prevents the oxidation of iodide and interferes with the incorporation of iodine into the tyrosyl residues of [[thyroglobulin]]. Furthermore, they inhibit the coupling of these iodotyrosyl residues to form active iodothyronines. 
* **Peripheral Action:** Propylthiouracil partially inhibits the peripheral deiodination of [[Thyroxine]] (T4) to the more active [[Triiodothyronine]] (T3). Methimazole and Carbimazole *do not* possess this peripheral effect. Because of this dual mechanism, Propylthiouracil is the preferred agent in severe hyperthyroid states or thyroid storm.

#### Pharmacokinetics Comparison
| Pharmacokinetic Feature | Propylthiouracil | Methimazole |
| :--- | :--- | :--- |
| **Plasma protein binding** | ~75% | Nil |
| **Plasma half-life** | 75 minutes | ~4–6 hours |
| **Volume of distribution** | ~0.4 L/kg | ~0.7 L/kg |
| **Dosing frequency** | 1 to 4 times daily | Once or twice daily |
| **Concentration in thyroid** | Yes | Yes |
*Data derived from pharmacological parameters of antithyroid drugs*.

#### Adverse Effects
* **Hematological Toxicity:** Serious but rare adverse effects include [[agranulocytosis]] and [[aplastic anemia]].
* **Hepatic Toxicity:** Hepatotoxicity is uniquely associated with Propylthiouracil.
* **Pregnancy Considerations:** All three drugs are teratogenic, but Propylthiouracil is the least teratogenic among them. Therefore, it is the safest treatment of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] in pregnant women, particularly in the first trimester. 

> **💡 Mnemonic to remember PTU features:**
> **P** - **P**eripheral conversion of T4 to T3 is blocked.
> **T** - **T**eratogenicity is the lowest (safest in pregnancy).
> **U** - **U**nique risk of hepatotoxicity.

---

### 2. Inhibitors of Iodide Trapping (Anion Inhibitors)

Thiocyanates and Perchlorates function as competitive inhibitors of the Na+/I- symporter (NIS) located on the basolateral membrane of thyroid follicular cells. By blocking this symporter, they prevent the active uptake (trapping) of circulating iodide into the gland.

---

### 3. Hormone Release Inhibitors (Iodine and Iodides)

Iodine and Iodides inhibit all facets of thyroid function, with their primary action being the rapid blockade of thyroid hormone release. 
* **Preoperative Use:** They cause the [[thyroid gland]] to shrink, become firm, and become less vascular. This makes them highly useful as a preoperative preparation for patients undergoing surgery for [[Graves Disease|Graves' disease]].
* **Toxicity:** Chronic overdose of iodine results in a toxic syndrome known as Iodism.

---

### 4. Radioactive Iodine (131I)

Radioactive Iodine is administered orally as an aqueous sodium salt. 
* **Mechanism:** It accumulates selectively in the thyroid follicles and emits beta particles that penetrate only 0.5 to 2 mm into the surrounding tissue. This localized radiation causes pyknosis and necrosis of the thyroid follicular cells from within, without significantly damaging adjacent structures like the [[parathyroid glands]]. 
* **Therapeutic Uses:** It is primarily indicated for the treatment of Hyperthyroidism caused by Graves' disease and Toxic nodular goiter. The clinical response is slow, usually starting after 2 weeks and peaking around 3 months.

---

### 5. Adjuvant Therapy

Drugs that have no direct effect on thyroid hormone synthesis can still be life-saving by controlling the peripheral manifestations of [[Thyrotoxicosis]]. 
* **Beta adrenergic receptor antagonists:** Drugs like Propranolol are used to promptly control acute symptoms such as tachycardia and palpitations. 
* **Calcium channel blockers:** Used as an alternative if beta-blockers are contraindicated.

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
