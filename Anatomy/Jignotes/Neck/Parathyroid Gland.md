---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1116
---
# Parathyroid Gland

### Gross Anatomy and Location

The parathyroid glands are small, oval or lentiform endocrine glands that are vital for calcium metabolism. There are typically four parathyroid glands (two superior and two inferior) located in the neck, closely related to the posterior aspect of the [[Thyroid gland]].

*   **Size and Weight:** Each gland measures approximately 6 × 4 × 2 mm (the size of a split pea) and weighs about 50 mg.
*   **Location:** They lie within the false capsule of the thyroid gland, along its posterior border. A reliable surgical guide to locating these glands is the anastomotic arterial channel between the posterior branch of the superior thyroid artery and the ascending branch of the inferior thyroid artery.

**Positional Differences Between Superior and Inferior Glands**
1.  **Superior Parathyroid Gland:** 
    *   More constant in position.
    *   Usually lies at the middle of the posterior border of the thyroid lobe.
    *   Positioned *dorsal* to the recurrent laryngeal nerve.
2.  **Inferior Parathyroid Gland:** 
    *   Highly variable in position due to its embryological descent.
    *   Usually found near the lower pole of the thyroid gland.
    *   May occasionally lie outside the false capsule, within the thyroid substance, or descend into the superior mediastinum along with the thymus.

> [!warning] Diagram Alert
> posterior view of the thyroid gland showing the location of the four parathyroid glands and their relationship with the recurrent laryngeal nerve

---

### Development (Embryology)

The parathyroid glands are endodermal in origin, developing from the pharyngeal pouches. Their embryological origin explains their definitive anatomical positions.

| Gland | Embryological Origin | Migratory Path |
| :--- | :--- | :--- |
| **Superior Parathyroid** (Parathyroid IV) | Endoderm of the **4th Pharyngeal pouch** | Loses connection with the pharyngeal wall and attaches to the superior part of the dorsal thyroid gland. |
| **Inferior Parathyroid** (Parathyroid III) | Endoderm of the **3rd Pharyngeal pouch** | Descends caudally along with the developing thymus, eventually resting inferior to the superior glands. |

> **Mnemonic:** 
> *To remember which pouch forms which gland:* 
> **"Inferior is 3, Superior is 4"** — Parathyroid **III** falls down the "tree" (migrates lower with the thymus), while Parathyroid **IV** stays high up.

---

### Histology (Microanatomy)

The gland is covered by a thin connective tissue capsule which sends septa into the interior, dividing the gland into poorly defined lobules. The stroma consists of a network of reticular fibers and an increasing number of adipocytes (fat cells) with age. The parenchyma is richly supplied with sinusoidal capillaries and is mainly composed of two types of cells:

| Feature | [[Chief cells]] (Principal Cells) | Oxyphil Cells |
| :--- | :--- | :--- |
| **Abundance** | Most numerous | Fewer in number, appear after puberty |
| **Size & Shape** | Small, polygonal | Larger, polyhedral |
| **Nucleus** | Central, round, and pale | Darkly stained |
| **Cytoplasm** | Pale-staining, slightly acidophilic/clear | Deeply eosinophilic/acidophilic |
| **Function** | **Active:** Produce and secrete parathyroid hormone (PTH/parathormone) | **Inactive:** No secretory function (lack secretory vesicles); contain numerous mitochondria |

> [!warning] Diagram Alert
> microscopic view of parathyroid gland showing chief cells, oxyphil cells, and adipocytes with surrounding sinusoidal capillaries

---

### Blood Supply and Nerve Supply

*   **Arterial Supply:** Primarily supplied by the Inferior thyroid artery (also known as the parathyroid artery in this context). They also receive supply from the anastomosis between the superior and inferior thyroid arteries.
*   **Nerve Supply:** Vasomotor sympathetic fibers are derived from the superior and middle cervical sympathetic ganglia. 
    *   *Note on regulation:* Parathyroid secretory activity is not under primary neural or pituitary control; it is directly regulated by blood calcium levels (low levels stimulate PTH secretion, high levels inhibit it).

---

### Clinical Anatomy

**1. Hyperparathyroidism**
*   Typically caused by parathyroid tumors (adenomas).
*   Results in excessive secretion of parathormone, which mobilizes calcium from bones into the blood.
*   **Consequences:** Bones become weak, porous, and highly susceptible to fractures. The resulting hypercalcemia can lead to the formation of stones in the urinary tract.

**2. Hypoparathyroidism**
*   Caused by spontaneous disease or accidental removal/damage during a thyroidectomy.
*   Results in hypocalcemia (low blood calcium levels), leading to increased neuromuscular irritability.
*   **Consequences:** Causes muscular spasms and convulsions known as **Tetany**.
*   **Clinical Signs:** 
    *   *Chvostek’s sign:* Tapping the facial nerve produces facial muscle tetany.
    *   *Trousseau’s sign:* Occlusion of the brachial artery with a blood pressure cuff elicits carpopedal spasm.

**3. Surgical Considerations (Thyroidectomy)**
*   During a subtotal or total thyroidectomy, the posterior part of the thyroid lobes may be left intact to avoid removing the parathyroid glands.
*   The main stem of the inferior thyroid artery is purposely *not* ligated far from the gland. Instead, its terminal glandular branches are ligated directly on the thyroid capsule to ensure the blood supply to the parathyroid glands remains undisturbed.
*   If accidentally removed during surgery, parathyroid tissue is remarkably resilient and can be auto-transplanted into the sternocleidomastoid muscle or forearm to maintain its endocrine function. 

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
