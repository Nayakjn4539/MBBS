---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 241
---

# Drugs Inhibiting Thyroid Hormone Synthesis ([[Antithyroid Drugs]])

### Classification
The primary class of drugs that inhibit [[Thyroid Hormones|thyroid hormone]] synthesis are the Thioamides (also known as thioureylenes). The main drugs in this category include:
*   Propylthiouracil (PTU)
*   Methimazole
*   Carbimazole (a prodrug which is converted to its active metabolite, Methimazole, in the body)

### Mechanism of Action
Thioamides exert their antithyroid effects by interfering with the synthesis of thyroid hormones ([[Thyroxine]] or T4, and [[Triiodothyronine]] or T3) within the [[thyroid follicle]].
*   **Inhibition of [[Thyroid Peroxidase]]:** They block the thyroid peroxidase enzyme, which is responsible for the oxidation of iodide to iodine.
*   **Blockade of Organification:** They prevent the incorporation of iodine into the tyrosyl residues of [[thyroglobulin]] (blocking the formation of monoiodotyrosine and diiodotyrosine).
*   **Blockade of Coupling:** They inhibit the coupling of iodotyrosyl residues (MIT and DIT) to form the active iodothyronines (T3 and T4).
*   **Peripheral Action (Propylthiouracil specific):** Propylthiouracil partially inhibits the peripheral deiodination (conversion) of T4 to the more active T3 by inhibiting the enzyme 5'-deiodinase (Type 1 deiodinase). Methimazole and Carbimazole *do not* possess this peripheral action.
*   **Delayed Clinical Response:** These drugs do not inhibit the release of already preformed and stored thyroid hormones. Therefore, the clinical reduction in [[thyrotoxicosis]] symptoms takes 2 to 4 weeks, until the pre-synthesized colloid stores of iodinated thyroglobulin are depleted.

> [!warning] Diagram Alert
> Flowchart illustrating the steps of thyroid hormone biosynthesis within the thyroid follicle and the specific sites inhibited by thioamides, including the inhibition of the peroxidase enzyme blocking oxidation, organification, and coupling.

### Pharmacokinetics and Comparison

| Feature | Propylthiouracil (PTU) | Methimazole |
| :--- | :--- | :--- |
| **Half-life** | Short (~75 minutes) | Longer (~4–6 hours) |
| **Protein Binding** | High (~75%) | Nil |
| **Volume of Distribution** | ~0.4 L/kg | ~0.7 L/kg |
| **Peripheral T4 to T3 Conversion** | Inhibited | Not inhibited |
| **Placental Transfer** | Less (due to high protein binding) | More |
| **Excretion into Breast Milk** | Less | More |
| **Dosing Frequency** | 1–4 times daily | Once or twice daily |
| **Use in Pregnancy** | Preferred in 1st trimester | Preferred in 2nd and 3rd trimesters |

### Adverse Effects
*   **Common but Mild:** Maculopapular rash, pruritus, fever, joint pain, and gastrointestinal distress.
*   **Hematological:** The most serious but rare adverse effect is [[agranulocytosis]] and [[aplastic anemia]]. Patients must be warned to immediately report any signs of infection, such as a sore throat or fever.
*   **Hepatotoxicity:** 
    *   Propylthiouracil carries a strict warning for severe [[Alcohol Toxicity|hepatotoxicity]] and fulminant hepatitis.
    *   Methimazole is more commonly associated with cholestatic jaundice.
*   **Teratogenicity:** All thioamides cross the placenta and are teratogenic.
    *   Methimazole is associated with rare fetal abnormalities such as aplasia cutis (scalp defects) and [[Nasopharyngeal disorders#Choanal Atresia|choanal atresia]].
    *   Propylthiouracil is considered the least teratogenic and is the drug of choice during the first trimester of pregnancy. 

### Therapeutic Uses
*   **[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]:** Used as definitive therapy to induce remission in [[Graves Disease|Graves' disease]] or toxic nodular goiter.
*   **Thyroid Storm (Thyrotoxic Crisis):** Propylthiouracil is the drug of choice because of its rapid onset and its unique ability to immediately block the peripheral conversion of T4 to T3.
*   **Preoperative Preparation:** Used to render a patient euthyroid prior to a thyroidectomy (often followed by Lugol's iodine to decrease gland vascularity).
*   **Adjuvant Therapy:** Used alongside [[radioactive iodine]] therapy to hasten the control of hyperthyroidism.

### Mnemonic for PTU
To remember the unique features and uses of **PTU**:
**P** - **Peripheral** conversion block (inhibits T4 to T3)
**T** - **Trimester** one of pregnancy (drug of choice) / **Thyroid storm** (drug of choice)
**U** - **Unbound** fraction is low (high protein binding prevents it from crossing the placenta as easily as Methimazole)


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
