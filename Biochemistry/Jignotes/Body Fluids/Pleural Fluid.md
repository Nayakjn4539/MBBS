---
status: pending
tags: []
subject: Biochemistry
topic: Body Fluids
up: 645
---
# Pleural Fluid

### Overview of Pleural Fluid

Pleural fluid is an ultrafiltrate of plasma normally present in minimal quantities within the pleural cavity. Its primary function is to provide lubrication between the parietal and visceral layers of the pleura. 

When pathological conditions disrupt the balance between fluid formation and absorption, the volume of pleural fluid increases significantly, resulting in a clinical condition known as [[pleural effusion]]. 

> [!warning] Diagram Alert
> Flowchart showing the algorithmic differentiation of pleural effusion into transudates and exudates based on biochemical markers

### Classification of Pleural Effusion

Based on its biochemical composition and underlying pathophysiology, pleural effusion is broadly classified into two categories: **Transudate** and **Exudate**.

#### 1. Transudate
*   **Pathophysiology:** Occurs due to systemic imbalances in pressures, specifically low [[osmotic pressure]] (e.g., [[Plasma Proteins|hypoalbuminemia]]) or increased hydrostatic pressure. It is *not* associated with [[inflammation]]. 
*   **Consistency:** Fluid-like, non-viscous, and does not clot.
*   **Common Causes:** 
    *   [[Congestive cardiac failure]] (due to increased hydrostatic pressure)
    *  [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]] (due to low osmotic pressure of plasma)
    *   Chylous effusion (due to obstruction of lymph flow)

#### 2. Exudate
*   **Pathophysiology:** Occurs due to local disease processes that increase the permeability of pleural capillaries. This increased permeability allows plasma proteins and plasma cholesterol (normally bound to [[Low Density Lipoprotein|LDL]]) to leak into the pleural cavity.
*   **Consistency:** Viscous in nature and prone to clotting.
*   **Common Causes:** 
    *   Infections like [[tuberculosis]] and [[pneumonia]]
    *   Autoimmune conditions like[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]
    *   Malignancies like lung cancer

---

### Transudate vs. Exudate: Biochemical Criteria

To differentiate between a transudate and an exudate, specific biochemical parameters of the pleural fluid are compared against serum values. 

| Biochemical Parameter | Transudate | Exudate |
| :--- | :--- | :--- |
| **Protein Content Ratio** (Pleural Fluid / Plasma) | Less than 0.5 | Greater than 0.5 |
| **Absolute Protein Level** | < 2.9 gm/dL | > 2.9 gm/dL |
| **Specific Gravity** | < 1.015 | > 1.015 |
| **Pleural Fluid Cholesterol** | < 45 mg/dL | > 45 mg/dL (1.16 mmol/L) |
| **Pleural Fluid LDH** | Low | > 2/3rd of the upper limit of normal serum LDH |
| **Clotting Ability** | Will not clot | May clot |
| **Inflammation** | Absent | Present |

*Note: The leakage of plasma cholesterol into the pleural cavity in exudates happens directly because of increased permeability of the pleural capillaries.*

---

### Diagnostic Biochemical Markers in Exudative Pleural Fluid

Biochemical analysis of an exudate provides critical clues to the specific underlying pathology:

*   **[[Pancreatic amylase|Amylase]] Activity:** Markedly elevated in [[Acute Pancreatitis\|pancreatitis]] complicated by pleural effusion.
*   **Adenosine Deaminase (ADA):** Highly elevated in tuberculous pleural effusion. It remains low/normal in malignant effusion, making it a key differentiator between tuberculosis and [[Molecualr Basis of Cancer|cancer]].
*   **Rheumatoid Factor (RF):** Elevated in pleural effusion secondary to rheumatoid arthritis.
*   **Carcinoembryonic Antigen (CEA):** Elevated in malignancy (e.g., lung cancer metastasis to the pleura).
*   **[[Triacylglycerols]] (Triglycerides):** Elevated specifically in chylothorax (lymphatic fluid accumulation).

---

### Mnemonics for Exam Readiness

**Mnemonic for Exudate Causes:** 
Think **"T-P-R-M"** (Temperature, Pulse, Respiration, Medical!)
*   **T** - Tuberculosis
*   **P** - Pneumonia
*   **R** - Rheumatoid arthritis
*   **M** - Malignancy 

**Mnemonic for Pleural Fluid Markers:**
*   **A**mylase for **P**ancreatitis (**AP**)
*   **A**DA for **T**uberculosis (**AT**)


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
