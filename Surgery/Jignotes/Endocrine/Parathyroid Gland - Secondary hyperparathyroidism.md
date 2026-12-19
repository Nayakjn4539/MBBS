---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 136
---

# Parathyroid Gland - Secondary hyperparathyroidism


### Definition and Overview
[[Secondary hyperparathyroidism]] is a condition characterized by the overproduction of [[parathyroid hormone]] (PTH) as a compensatory response to a chronic hypocalcemic state. Unlike primary hyperparathyroidism, where the defect lies within the gland itself (adenoma), the parathyroid glands in secondary hyperparathyroidism are initially normal but become hyperplastic due to external stimulation.

### Aetiology
The condition is driven by chronic hypocalcemia or hyperphosphatemia. Common causes include:
*   **[[Chronic Kidney Disease]] (CKD):** This is the most common cause.
*   **[[Vitamins (Fat Soluble - A, D, E, K)|Vitamin D Deficiency]]:** Conditions like [[Rickets\|rickets]] or [[osteomalacia]].
*   **Malabsorption Syndromes:** Defective intestinal absorption of calcium.
*   **Drug Induced:** Chronic [[lithium]] intake.
*   **Pseudohypoparathyroidism** (Resistance to PTH).

### Pathophysiology
The mechanism involves a feedback loop attempting to restore calcium homeostasis:
1.  **Trigger:** Factors such as renal failure lead to phosphate retention and failure of Vitamin D hydroxylation (decreased production of 1,25-dihydroxyvitamin D).
2.  **Hypocalcemia:** The above factors result in low serum calcium.
3.  **Stimulation:** Low calcium stimulates the parathyroid glands to secrete excessive PTH.
4.  **Hyperplasia:** Chronic stimulation leads to diffuse hyperplasia of all four parathyroid glands.
5.  **Bone Resorption:** High PTH mobilizes calcium from the bone to correct the serum levels, leading to renal osteodystrophy.

> [!warning] Diagram Alert
> Flowchart showing the pathophysiology of secondary hyperparathyroidism in chronic renal failure: Renal Failure -> Phosphate Retention + Low Vit D -> Hypocalcemia -> Parathyroid Stimulation -> Hyperplasia -> High PTH -> Bone Resorption

### Clinical Features
Symptoms are often masked by the underlying condition (e.g., uremia in kidney failure), but specific features include:
*   **Bone Disease:** Bone pain, arthralgia, and muscle weakness due to high bone turnover (severe osteitis fibrosa cystica).
*   **Calcification:** Metastatic calcification in soft tissues and vessels.
*   **[[Calciphylaxis]] (Calcific Uremic Arteriolopathy):**
    *   A rare but serious syndrome of disseminated calcification causing vascular occlusion.
    *   Presents with painful, purpuric skin lesions that progress to ischemic necrosis and gangrene (often on extremities or abdomen).
    *   Carries a very high mortality rate due to sepsis.
*   **Renal Osteodystrophy:** Skeletal changes associated with CKD.

### Investigations

**Biochemical Profile**
The diagnosis is primarily biochemical.

| Parameter | Finding in Secondary HPT |
| :--- | :--- |
| **Serum Calcium** | **Low** or **Normal**,, |
| **Serum Phosphate** | **High** (Hyperphosphatemia), |
| **Parathyroid Hormone (PTH)** | **Elevated** (often markedly), |
| **[[Vitamin D]]** | **Low** (1,25-dihydroxyvitamin D) |
| **Alkaline Phosphatase** | **Elevated** (indicates bone turnover) |
| **Urinary Calcium** | Low (due to renal conservation or failure) |

**Imaging**
*   **Skeletal X-rays:**
    *   **Rugger Jersey Spine:** Alternating sclerotic and osteopenic bands in the vertebral bodies.
    *   Subperiosteal bone resorption.
    *   Ectopic soft tissue calcification.
*   **Parathyroid Localization:** Localization studies (like Sestamibi scans) are **not required** routinely because the disease typically involves hyperplasia of all four glands.

### Management

#### 1. Medical Management
This is the first line of treatment, focusing on the underlying cause.
*   **Treat Underlying Cause:** Management of [[Acute renal failure|renal failure]] (including dialysis or renal transplantation).
*   **Dietary Modification:** Low phosphate diet.
*   **Phosphate Binders:** Non-absorbable antacids (calcium-based or non-calcium based like sevelamer) to reduce phosphate absorption.
*   **Vitamin D Supplementation:** Administration of calcitriol.
*   **Calcimimetics ([[Cinacalcet]]):** These drugs increase the sensitivity of the calcium-sensing receptor to calcium, thereby inhibiting PTH secretion without increasing serum calcium.

#### 2. Surgical Management (Parathyroidectomy)
Surgery is indicated when medical management fails.

**Indications for Surgery:**
*   **Refractory Hyperparathyroidism:** Persistently high PTH (>500-800 pg/mL) despite medical therapy.
*   **Hypercalcemia/Hyperphosphatemia:** Refractory to treatment (Calcium x Phosphate product > 70).
*   **Severe Symptoms:** Intractable bone pain, pruritus, or severe osteitis fibrosa.
*   **Calciphylaxis:** Urgent parathyroidectomy may be lifesaving.

**Surgical Procedures:**
Since all glands are hyperplastic, simple adenomectomy is insufficient.
1.  **Subtotal Parathyroidectomy:**
    *   Removal of 3½ glands (three glands and half of the fourth gland).
    *   A small remnant (approx. 50-60 mg) of well-vascularized tissue is left in situ.
    *   The remnant is marked with a non-absorbable suture for future identification.
2.  **Total Parathyroidectomy with Autotransplantation:**
    *   Removal of all four glands.
    *   A portion of the gland is sliced and implanted into the **brachioradialis** or **sternocleidomastoid** muscle.
    *   If recurrence occurs, the accessible muscle graft can be excised under local anesthesia.
3.  **Total Parathyroidectomy (without autograft):** Not generally recommended due to difficult-to-manage permanent hypocalcemia, unless in specific severe cases.

### Comparison: Primary vs. Secondary vs. Tertiary HPT

| Feature | Primary HPT | Secondary HPT | Tertiary Hyperparathyroidism |
| :--- | :--- | :--- | :--- |
| **Cause** | Adenoma (mostly) | Chronic Kidney Disease / Low Vit D | Autonomous activity following long-standing secondary HPT |
| **Calcium** | **High** | **Low / Normal** | **High** |
| **PTH** | **High** | **High** | **Very High** |
| **Glands** | Single gland (usually) | All 4 glands (Hyperplasia) | All 4 glands (Hyperplasia/Nodular) |
| **Treatment**| Excision of Adenoma | Medical / Subtotal Parathyroidectomy | Subtotal / Total Parathyroidectomy |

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
