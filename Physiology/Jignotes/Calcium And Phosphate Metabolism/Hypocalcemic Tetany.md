---
status: pending
tags: []
subject: Physiology
topic: Calcium And Phosphate Metabolism
up: 942
---
# Hypocalcemic Tetany

**Definition**
Hypocalcemic tetany is a life-threatening medical condition characterized by extensive, involuntary spasms of skeletal muscle caused by a significant decrease in extracellular ionized calcium levels ([[hypocalcemia]]). 

#### Pathophysiology
The primary mechanism behind the hyperexcitability seen in hypocalcemic tetany relies on the stabilizing role that calcium ions play on the [[cell membrane]]:
*   **Threshold Shift:** A low plasma calcium level causes the threshold potential of excitable cells to shift to more negative values.
*   **Increased Excitability:** This negative shift moves the threshold potential closer to the [[resting membrane potential]].
*   **Spontaneous Depolarization:** Because the gap between the resting potential and the threshold is narrowed, a much smaller stimulus is required to trigger an [[action potential]], leading to spontaneous discharge of nerve fibers and subsequent muscle contractions.

> [!warning] Diagram Alert
> Graph comparing a normal action potential with a hypocalcemic action potential, demonstrating the threshold potential shifting closer to the resting membrane potential

#### Common Causes
*   **Iatrogenic:** Inadvertent damage to or removal of the [[parathyroid glands]] (parathyroidectomy) during thyroid surgery, leading to acute [[hypoparathyroidism]].
*   **Endocrine/Metabolic:** Chronic low plasma calcium due to severe [[Osteomalacia and Rickets|vitamin D deficiency]], [[chronic kidney disease]], or [[hypomagnesemia]].

#### Clinical Features and Manifestations
Symptoms typically develop when the continuous spontaneous discharge of peripheral nerves causes widespread muscle spasms. 

*   **Carpopedal Spasm:** Spontaneous spasms of the muscles at the wrist and ankle joints. The classic presentation in the upper limbs involves flexion of the wrist and thumb with hyperextension of the remaining fingers (often referred to as an **Obstetrician's hand**).
*   **Laryngospasm:** A severe and potentially fatal complication where the muscles of the larynx contract and occlude the laryngeal passage. Patients may die due to [[hypoxia]] and [[asphyxia]] if the airway is not secured.
*   **Visceral Manifestations:** Increased excitability of autonomic ganglia can lead to smooth muscle spasms, causing biliary colic, intestinal colic, and bronchospasm.

#### Clinical Signs (Elicited Physical Exam Findings)
In patients with mild or latent tetany in whom spontaneous spasms are not yet evident, specific bedside clinical signs can be provoked:

| Clinical Sign | Method of Elicitation | Positive Finding |
| :--- | :--- | :--- |
| **Chvostek's sign** | Tapping over the [[facial nerve]] just in front of the ear or at the angle of the jaw. | Quick, involuntary contraction of the ipsilateral facial muscles. |
| **Trousseau's sign** | Occluding blood circulation to the arm by inflating a blood pressure cuff above systolic pressure for a few minutes. | Spasm of the muscles of the upper extremity, inducing a classic carpopedal spasm (flexion of wrist/thumb, extension of fingers). |

> **Mnemonic for Tetany Signs:**
> *   **C**hvostek’s sign = **C**heek tap.
> *   **T**rousseau’s sign = **T**ourniquet / **T**ie (using a BP cuff).

#### Associated Biochemical Findings
*   **Decreased Plasma Calcium:** Extremely low levels of free, ionized calcium in the blood.
*   **Increased Plasma Phosphate ([[Hyperphosphatemia]]):** Typically seen when the tetany is caused by hypoparathyroidism, as the lack of [[parathyroid hormone]] (PTH) reduces renal phosphate excretion.

#### Treatment and Management
*   **Emergency Management:** Immediate intravenous administration of calcium salts (e.g., calcium gluconate) provides rapid, temporary relief of life-threatening symptoms like laryngospasm.
*   **Long-Term Therapy:** Replacement therapy for underlying deficiencies, typically utilizing oral [[calcium supplements]] and active [[Vitamin D]] formulations (e.g., [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]) to increase gastrointestinal calcium absorption. Synthetic parathyroid hormone injections may be utilized in true hypoparathyroidism.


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
