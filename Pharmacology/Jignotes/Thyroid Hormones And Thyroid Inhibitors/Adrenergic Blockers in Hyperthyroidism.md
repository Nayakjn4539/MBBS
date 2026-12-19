---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 246
---

# Adrenergic Blockers in Hyperthyroidism

### Rationale for Use
The clinical presentation of [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]] (or [[thyrotoxicosis]]) involves symptoms that strongly resemble increased [[Autonomic Nervous System|sympathetic nervous system]] overactivity. These include [[tachycardia]], palpitations, tremor, anxiety, nervousness, and a hyperdynamic circulation. 

* **Receptor Up-regulation:** Elevated levels of [[thyroid hormones]] ([[triiodothyronine]] or T3, and [[thyroxine]] or T4) cause an up-regulation of **β-adrenergic receptors**, particularly in the myocardium. 
* **Role in Therapy:** Because primary antithyroid treatments take time to deplete stored hormone, adrenergic receptor antagonists (specifically β-blockers) are employed as highly effective **adjuvant therapy** to provide rapid symptomatic relief.

### Mechanism of Action
The therapeutic benefits of β-blockers in hyperthyroidism are achieved via two distinct mechanisms:

1. **Adrenergic Receptor Blockade:** By competitively blocking β1-adrenergic receptors and β2-adrenergic receptors, these drugs immediately reduce heart rate, decrease cardiac work, and alleviate somatic symptoms like tremor and palpitations.
2. **Inhibition of Peripheral Conversion:** **Propranolol** possesses a unique and highly beneficial property: at high doses, it inhibits the peripheral conversion (deiodination) of the prohormone thyroxine (T4) into the much more biologically active triiodothyronine (T3). This specific action is independent of its β-receptor blocking activity.

### Clinical Indications
β-blockers do not cure the underlying thyroid disease or affect the synthesis of thyroid hormones, but they are critical in the overall management plan:

* **Symptomatic Control During Initiation of Therapy:** Definitive therapies such as [[antithyroid drugs]] (e.g., Propylthiouracil, Methimazole, Carbimazole) or [[radioactive iodine]] (131I) therapy take weeks to months to achieve a euthyroid state. β-blockers control the cardiovascular and neurological symptoms during this latency period.
* **Thyroid Storm (Thyrotoxic Crisis):** A life-threatening medical emergency characterized by extreme hypermetabolism. β-blockers are a cornerstone of emergency management to rapidly control severe tachycardia, [[atrial fibrillation]], and agitation.
* **Preoperative Preparation:** Administered to stabilize heart rate and blood pressure in patients awaiting surgical removal of the thyroid gland (thyroidectomy).

### Specific Drugs Used

| Drug Name | Pharmacological Profile | Clinical Notes |
| :--- | :--- | :--- |
| **Propranolol** | Non-selective β-blocker | The prototype and overall drug of choice due to its additional ability to inhibit peripheral T4 to T3 conversion. |
| **Metoprolol** / **Atenolol** | β1-selective blockers (Cardioselective) | Used to control cardiovascular symptoms (tachycardia) when a non-selective agent is poorly tolerated, though they do not significantly inhibit peripheral T4 to T3 conversion. |
| **Esmolol** | Ultra-short-acting β1-selective blocker | Administered via continuous intravenous infusion. Highly useful in the intensive care setting for rapid, titratable control of tachyarrhythmias during a thyroid storm. |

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
