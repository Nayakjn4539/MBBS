---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 967
---

# Hypoparathyroidism

### Pathophysiology of Hypoparathyroidism
Hypoparathyroidism occurs when the [[parathyroid glands]] fail to secrete sufficient quantities of [[parathyroid hormone]] (PTH). Without adequate PTH, the osteocytic resorption of exchangeable [[calcium]] decreases significantly, and [[osteoclasts]] become virtually inactive. As a result, the release of calcium from bones is severely depressed, leading to a steady decline in the plasma calcium level. Simultaneously, because PTH normally promotes [[Excretion of Drugs#Renal Excretion|renal excretion]] of phosphate, its deficiency causes plasma phosphate levels to rise and even double. Despite the lack of calcium release, the structural integrity of the bones usually remains strong. 

> [!warning] Diagram Alert
> flowchart showing the sequence of events from decreased PTH secretion to the development of hypocalcemia, hyperphosphatemia, and subsequent neuromuscular hyperexcitability

### Etiology
The most common physiological trigger for this condition is iatrogenic. Inadvertent parathyroidectomy or vascular damage to the glands frequently occurs during thyroid surgery (such as total or subtotal thyroidectomy), because the parathyroid glands are difficult to distinguish from standard thyroid tissue lobules.

### Clinical Manifestations 
The hallmark of hypoparathyroidism is neuromuscular hyperexcitability resulting directly from [[hypocalcemia]]. When blood calcium falls from a normal of 9.4 mg/dL to roughly 6 to 7 mg/dL (usually within 2 to 3 days post-surgery), classic signs of [[hypocalcemic tetany]] appear. 

#### Neuromuscular Signs of Tetany
*   **Chvostek's sign:** A quick, involuntary contraction of the ipsilateral facial muscles elicited by lightly tapping over the [[facial nerve]] just anterior to the ear or at the angle of the jaw.
*   **Trousseau's sign (Obstetrician's hand):** Demonstrated by inflating a blood pressure cuff over the arm to occlude circulation for a few minutes. The resulting ischemia exacerbates the hypocalcemia locally, causing a spasm of the upper extremity muscles characterized by flexion of the wrist and thumb with hyperextension of the remaining fingers. 
*   **Carpopedal spasm:** These painful muscle spasms occur at the wrist joints (carpal spasm) and ankle joints, and can manifest spontaneously as calcium levels drop.

#### Life-Threatening Complications
*   **Laryngospasm:** The laryngeal muscles are exquisitely sensitive to tetanic spasm. Spasm of these muscles completely obstructs the respiratory airway, causing severe [[hypoxia]]. Without immediate medical intervention, this airway obstruction is the most common cause of death in patients with tetany. 

#### Visceral and Ocular Manifestations
*   **Autonomic hyper-excitability:** Visceral smooth muscle spasms can lead to biliary colic, intestinal colic, and bronchospasm.
*   **Cataract formation:** Due to long-term alterations in calcium content within the lens of the eye, chronic hypocalcemia increases the risk of developing cataracts.

---
> **💡 Mnemonic: The 4 C's of Hypoparathyroidism!**
> *To remember the major clinical features of a patient dropping their calcium:*
> *   **C**hvostek's sign
> *   **C**arpopedal spasms (Trousseau's sign)
> *   **C**olic (Intestinal/Biliary)
> *   **C**hoking (Laryngospasm)
---

### Diagnostic Profile

| Laboratory Marker | Expected Finding in Hypoparathyroidism | Physiological Rationale |
| :--- | :--- | :--- |
| **Plasma Calcium** | Low (< 7 mg/dL) | Diminished osteoclastic bone resorption and decreased renal calcium reabsorption due to absent PTH. |
| **Plasma Phosphate** | High | Lack of PTH prevents the kidneys from excreting phosphate, causing retention. |
| **Parathyroid Hormone** | Low | Primary defect or removal of [[chief cells]] within the parathyroid glands. |

### Treatment and Management
Therapy focuses on aggressively correcting the biochemical abnormalities to prevent fatal laryngospasm and chronic symptoms. 
1.  **Immediate Relief:** Intravenous injections of calcium salts (e.g., calcium gluconate) are administered to rapidly elevate serum calcium levels and provide temporary relief from tetanic spasms. 
2.  **Hormonal Replacement:** Administration of PTH injections (or synthetic analogs) replaces the absent endogenous hormone, allowing the chemical abnormalities to disappear over time.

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
