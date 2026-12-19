---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 247
---
# Management of Thyroid Storm

Thyroid storm (or thyrotoxic crisis) is an acute, life-threatening exacerbation of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] that requires emergent medical intervention. The pharmacological management targets multiple steps in the synthesis, release, and peripheral action of [[thyroid hormones]], as well as mitigating systemic adrenergic symptoms.

#### 1. Inhibition of Thyroid Hormone Synthesis
The first step is to block the synthesis of new thyroid hormones within the [[thyroid gland]].
*   **Propylthiouracil (PTU)**: PTU is the preferred antithyroid drug (thioamide) for the treatment of severe hyperthyroid states and thyroid storm. 
    *   *Mechanism of Action*: It inhibits the formation of thyroid hormones by interfering with the incorporation of [[iodine]] into tyrosyl residues of [[thyroglobulin]] and inhibiting the coupling of iodotyrosyl residues.
    *   *Advantage over Methimazole*: In addition to blocking hormone synthesis in the gland, PTU partially inhibits the peripheral deiodination of T4 to T3. Because T3 is the more active hormone, this rapid reduction in circulating T3 provides a strong rationale for choosing PTU over Methimazole (which lacks this peripheral effect) in crisis situations.

#### 2. Control of Adrenergic Symptoms
Increased sensitivity to catecholamines causes severe peripheral manifestations of [[thyrotoxicosis]], such as [[tachycardia]], palpitations, and tremor.
*   **Beta-blockers**: Used as adjuvant therapy to rapidly control these cardiovascular symptoms.
    *   **Propranolol**: The most commonly used agent in this setting. At high doses, propranolol provides the added benefit of inhibiting the peripheral conversion of T4 to T3.

#### 3. Corticosteroid Therapy
*   **[[Glucocorticoids]]**: Intravenous agents such as **[[Hydrocortisone]]** or [[Dexamethasone]] are a crucial component of management.
    *   *Mechanism*: They prevent or treat relative adrenal insufficiency, which can occur due to accelerated cortisol metabolism in severe hyperthyroid states. Additionally, like PTU and Propranolol, glucocorticoids block the peripheral conversion of T4 to T3.

#### 4. Inhibition of Hormone Release
*   **Iodides**: Compounds like **Potassium iodide** or **Lugol's iodine** are administered to acutely block the release of preformed thyroid hormone from the thyroid gland.
    *   *Clinical Pearl*: Iodides must be administered *after* (usually 1 hour after) the initiation of [[antithyroid drugs]] like PTU. If given before, the iodine can be used as a substrate to synthesize even more thyroid hormone, potentially worsening the crisis.

#### 5. Supportive Care
General supportive measures are essential to stabilize the patient:
*   Cooling blankets and [[Acetaminophen]] for hyperthermia (avoiding [[Aspirin#Aspirin|Aspirin]], which can displace thyroid hormone from binding proteins).
*   Intravenous fluids and electrolytes to correct dehydration.
*   Identification and treatment of the underlying precipitating factor (e.g., infection, trauma, or surgery).

#### Contraindicated Therapies
*   **[[Radioactive iodine]] (131I)**: Oral administration of radioactive iodine is strictly contraindicated in the acute management of a thyrotoxic crisis.

---

**Mnemonic for Thyroid Storm Management:**
Remember the **4 P's**:
*   **P**ropylthiouracil (PTU)
*   **P**ropranolol
*   **P**otassium iodide
*   **P**rednisolone / **P**hydrocortisone (Corticosteroids)

> [!warning] Diagram Alert
> Flowchart detailing the sequential administration of drugs in the management of thyroid storm, emphasizing the timing of iodide administration after PTU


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
