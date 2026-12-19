---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 952
---

# Osteomalacia

Osteomalacia (often referred to as Adult [[Rickets]]) is a metabolic bone disorder characterized by a situation where the mineral accretion in bone per unit of bone matrix is deficient. It results in the poor mineralization of newly formed [[osteoid]] within mature bones. 

### Etiology
*   **[[Vitamin D#Vitamin D Deficiency|Vitamin D deficiency]]:** The most common cause, leading to an inadequate gastrointestinal absorption of [[calcium]] and [[phosphate]].
*   **Dietary Deficiencies:** Inadequate intake of dietary calcium and [[Vitamin D]].
*   **[[Hypophosphatemia]]:** Can occur secondary to overproduction of FGF23 (e.g., from occult mesenchymal tumors), which inhibits phosphate reabsorption in the kidneys.

### Pathophysiology
> [!warning] Diagram Alert
> Flowchart showing the pathophysiology of osteomalacia, starting from Vitamin D deficiency and leading to impaired bone mineralization and soft bones

1. **Primary Deficit:** A deficiency in Vitamin D produces a hypocalcemic challenge by markedly decreasing the gastrointestinal absorption of calcium (Ca++) and phosphate (Pi).
2. **Compensatory Mechanism:** The resulting drop in serum calcium triggers an increase in the expression and secretion of [[parathyroid hormone]] (PTH), causing secondary [[hyperparathyroidism]].
3. **Bone and Renal Response:** 
   * Elevated PTH attempts to normalize serum calcium levels by mobilizing it from the bones. 
   * Simultaneously, PTH promotes the renal excretion of phosphate, which exacerbates hypophosphatemia.
4. **Impaired Mineralization:** The critically low Ca++ × Pi product in the serum means there are insufficient minerals available for the bones. Consequently, the newly formed osteoid cannot be properly mineralized, resulting in soft and mechanically weak bones.

### Clinical Features
Patients with osteomalacia often present with generalized symptoms that progressively worsen over time:
*   Bone pain.
*   Significant bone tenderness.
*   Proximal myopathy leading to muscle weakness.
*   Increased susceptibility to [[pathological fractures]].

> **Mnemonic for Osteomalacia Symptoms:**
> Think of **"SOFT"** bones:
> **S**evere bone pain
> **O**steoid under-mineralization
> **F**ractures and Pseudofractures
> **T**enderness & Tone loss (proximal myopathy)

### Radiographic & Laboratory Findings

#### Radiographic Findings
*   **Pseudofractures:** Also known as Looser zones, these are classical radiographic hallmarks indicating areas of poorly mineralized osteoid.

#### Laboratory Findings
| Parameter | Typical Finding in Osteomalacia |
| :--- | :--- |
| **Serum Calcium** | Low ([[hypocalcemia]]) |
| **Serum Phosphate** | Low (hypophosphatemia) |
| **[[Alkaline Phosphatase]]** | Raised |
| **Parathyroid Hormone (PTH)** | Elevated (secondary hyperparathyroidism) |

### Treatment and Management
*   **Dietary Modification:** Supplementing the diet with adequate amounts of calcium and phosphate.
*   **Vitamin Supplementation:** Administration of therapeutic doses of Vitamin D to restore normal serum levels and facilitate proper mineral accretion.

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
