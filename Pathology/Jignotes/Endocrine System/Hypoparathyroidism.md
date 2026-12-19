---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 879
---

# Hypoparathyroidism

**Definition:**
Hypoparathyroidism is an endocrine disorder characterized by abnormally low levels of [[parathyroid hormone]] (PTH), which subsequently leads to a state of [[hypocalcemia]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the normal regulation of serum calcium by PTH and the resulting hypocalcemia when PTH production is deficient

#### Etiology and Pathogenesis
The causes of hypoparathyroidism can be broadly classified into iatrogenic, autoimmune, and congenital categories:
*   **Surgical excision (Iatrogenic):** This is a very common cause, typically occurring due to accidental removal or structural damage to the [[parathyroid glands]] during a thyroidectomy or other extensive neck surgeries.
*   **Autoimmune damage:** Autoimmune destruction of the parathyroid glands can occur and is notably seen in childhood as a core component of polyglandular autoimmune syndrome type I (PGA type I). PGA type I is clinically characterized by the triad of [[mucocutaneous candidiasis]], hypoparathyroidism, and [[adrenal insufficiency]].
*   **[[DiGeorge syndrome]]:** A congenital disorder characterized by the defective formation of the 3rd and 4th pharyngeal pouches. This embryological defect leads to thymic hypoplasia (causing T-cell immunodeficiency) and parathyroid hypoplasia (causing severe hypocalcemia).

#### Clinical Features
The clinical manifestations of hypoparathyroidism are primarily driven by the resulting hypocalcemia, which dramatically increases neuromuscular excitability. 
*   **Sensory symptoms:** Patients frequently present with numbness and tingling, characteristically in a circumoral distribution (around the mouth).
*   **Motor symptoms:** Muscular hyper-reactivity manifests as muscle spasms and frank tetany.

> *Mnemonic for Hypocalcemia Signs:* 
> **CH**vostek = **CH**eek (facial nerve)
> **TR**ousseau = **TR**icep/Arm (blood pressure cuff)

Two classic clinical signs can be elicited on physical examination to demonstrate this neuromuscular irritability:
1.  **Chvostek sign:** Tapping directly on the [[facial nerve]] (just anterior to the earlobe) elicits twitching or involuntary spasms of the facial muscles.
2.  **Trousseau sign:** Inflation of a blood pressure cuff above systolic pressure for a few minutes elicits a classic carpopedal spasm (muscle spasms in the hand and wrist).

#### Laboratory Diagnosis
The diagnosis is established through biochemical testing of the blood, which reveals a failure of the parathyroid gland to respond to low calcium triggers. 

| Parameter | Finding in Primary Hypoparathyroidism |
| :--- | :--- |
| **Serum calcium** | Decreased |
| **Serum PTH** | Decreased |

#### Pseudohypoparathyroidism
This is a related but distinct genetic condition that perfectly mimics the clinical presentation of hypoparathyroidism but stems from a completely different mechanism.
*   **Pathophysiology:** It is caused by end-organ resistance to PTH at the cellular receptor level, rather than a primary deficiency of the hormone itself.
*   **Laboratory Findings:** Unlike true hypoparathyroidism, laboratory workups reveal hypocalcemia with *increased* (high) PTH levels, demonstrating that the parathyroid gland is functioning properly and attempting to compensate for the low calcium.
*   **Clinical Associations:** The autosomal dominant form of [[pseudohypoparathyroidism]] is phenotypically associated with somatic abnormalities, particularly [[short stature]] and characteristic short 4th and 5th digits.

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
