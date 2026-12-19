---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 132
---
# Parathyroid Gland: Surgical Anatomy and Physiology

### Embryology
The development of the [[parathyroid glands]] explains their variable anatomical positions, particularly regarding the inferior glands.

*   **Origin:** The glands develop from the endoderm of the pharyngeal pouches.
*   **Superior Parathyroid Glands:**
    *   Arise from the **Fourth Pharyngeal Pouch**.
    *   They migrate caudally with the [[thyroid gland]].
    *   Because they travel a shorter distance, their position is relatively **constant**.
*   **Inferior Parathyroid Glands:**
    *   Arise from the **Third Pharyngeal Pouch**.
    *   They migrate caudally with the [[thymus]].
    *   Because the thymus travels a long distance to the mediastinum, the inferior glands have a highly **variable** position. They may be found anywhere along this line of descent (from the angle of the jaw to the mediastinum).

**Mnemonic for Embryology:**
*   **P**haryngeal Pouch **T**hird = **P**arathyroid **T**hird (Inferior) + **T**hymus.
*   **P**haryngeal Pouch **F**ourth = **P**arathyroid **F**ourth (Superior).

---

### Gross Anatomy
*   **Number:** Usually **four** glands (two superior and two inferior). However, supernumerary glands (5 or more) or fewer glands (3) can occur.
*   **Location:** Embedded in the posterior surface of the thyroid lobes within the pretracheal fascia.
*   **Appearance:**
    *   **Color:** Yellowish-brown, "khaki," or orange-brown color. This distinguishes them from the bright yellow of adjacent fat lobules.
    *   **Consistency:** Firm.
    *   **Identification Test:** When placed in saline/fluid, parathyroid tissue **sinks**, whereas fat **floats**.
*   **Size and Weight:**
    *   Dimensions: Approximately $6 \times 4 \times 2$ mm.
    *   Weight: 40–50 mg each.
*   **Sentinel Fat Pad:** The gland is often surrounded by a small pad of fat known as the sentinel pad of fat, which appears golden yellow.

> [!warning] Diagram Alert
> Posterior view of the thyroid gland showing the position of the superior and inferior parathyroid glands in relation to the recurrent laryngeal nerve and inferior thyroid artery

---

### Vascular Supply
The blood supply is critical during thyroidectomy to prevent postoperative [[hypoparathyroidism]].

*   **Arterial Supply:**
    *   Both superior and inferior glands are predominantly supplied by the **inferior thyroid artery**.
    *   There is often an anastomotic branch connecting the superior and inferior glands.
    *   Occasionally, the superior gland may receive supply from the superior thyroid artery or the thyroid ima artery.
*   **Venous Drainage:** Drains into the thyroid veins (superior, middle, and inferior) and subsequently into the internal jugular vein and brachiocephalic vein.

---

### Surgical Relations
The relationship between the parathyroid glands, the inferior thyroid artery, and the recurrent laryngeal nerve (RLN) is the most vital anatomical landmark for the surgeon.

| Feature | Superior Parathyroid Gland | Inferior Parathyroid Gland |
| :--- | :--- | :--- |
| **Position relative to RLN** | **Behind** (Posterior) to the RLN | **In front** (Anterior) to the RLN |
| **Position relative to Inf. Thyroid Artery** | **Above** the artery | **Below** the artery |
| **Constancy of location** | Constant (99%) | Variable (migrates with thymus) |
| **Common Ectopic Sites** | Retro-esophageal, Para-pharyngeal | Thymus, Anterior mediastinum, Carotid sheath |

**Important Surgical Landmark:**
The **Riddle's triangle** is an area defined by the inferior thyroid artery above, the common carotid artery laterally, and the [[trachea]] medially. The RLN and parathyroids are often identified here.

---

### Physiology
The primary function of the parathyroid gland is the regulation of [[calcium homeostasis]] through the secretion of [[Parathyroid Hormone]] (PTH).

#### 1. Parathyroid Hormone (PTH)
*   **Structure:** A polypeptide chain containing 84 amino acids.
*   **Source:** Secreted by the **Chief Cells** of the parathyroid gland.
*   **Stimulus:** Secretion is inversely related to serum [[calcium]] levels (low calcium triggers secretion).
*   **Half-life:** Very short (3–5 minutes), which allows for intra-operative PTH monitoring to confirm the successful removal of an adenoma.

#### 2. Mechanism of Action
PTH acts on three main target organs to **increase serum calcium** and **decrease serum phosphate**:

*   **Bone:**
    *   Stimulates [[osteoclasts]].
    *   Increases bone resorption, releasing calcium and phosphate into the circulation.
*   **Kidney:**
    *   Increases tubular reabsorption of calcium.
    *   Increases urinary excretion of [[phosphate]] (phosphaturic effect).
    *   Stimulates the enzyme **1-alpha-hydroxylase**, which converts 25-hydroxy vitamin D into its active form, **1,25-dihydroxy vitamin D** (Calcitriol).
*   **Gastrointestinal Tract (GIT):**
    *   Increases absorption of calcium and phosphate indirectly via the increased production of active [[Vitamin D]].

#### 3. Calcium Homeostasis Regulation
| Hormone | Source | Effect on Serum Ca²⁺ | Mechanism |
| :--- | :--- | :--- | :--- |
| **Parathyroid Hormone** | Parathyroid Chief Cells | **Increases** | Bone resorption, renal reabsorption, Vit D activation |
| **[[Calcitonin]]** | Thyroid Parafollicular (C) Cells | **Decreases** | Inhibits bone turnover (Physiological antagonist to PTH) |
| **Vitamin D** | Diet/Skin (activated in Kidney) | **Increases** | Increases intestinal absorption of Ca²⁺ |

**Note on pH:** Ionized calcium is inversely related to blood pH. An increase in pH (alkalosis) by 1.0 reduces ionized calcium by 0.36 mmol/L, potentially precipitating tetany.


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
