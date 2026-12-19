---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 329
---

# Anorexia Nervosa

### Pathophysiology of Self-Induced [[Starvation]]
*(Note: The systemic pathological effects of severe caloric restriction in Anorexia Nervosa mirror those described for general starvation and [[marasmus]] in the sources.)*

*   **Energy Mobilization:** A severe lack of dietary calories forces the body to catabolize the somatic protein compartment (skeletal muscle) and mobilize subcutaneous fat as fuel sources.
*   **Hormonal Alterations:**
    *   Decreased adipose tissue mass leads to exceptionally low [[leptin]] production.
    *   This reduction in leptin stimulates the hypothalamic-pituitary-adrenal axis, resulting in high circulating levels of [[cortisol]], which further drives peripheral [[lipolysis]].
*   **Visceral Sparing:** The visceral protein compartment (which is more critical for immediate survival) is relatively preserved; thus, [[Albumin|serum albumin]] levels frequently remain normal or are only slightly reduced.
*   **Immunosuppression:** The disease state causes a marked depression of immune function, particularly affecting T-cell–mediated immunity, which renders the patient highly susceptible to concurrent infections.

### Pathognomonic Features in the Bone Marrow
The most defining and testable pathological hallmark of Anorexia Nervosa lies within the bone marrow compartment. 

*   **Gelatinous Transformation:** Also known as serous atrophy, this is a unique and pathognomonic finding in patients suffering from this severe nutritional disorder.
*   **Morphology:** Histological examination of the bone marrow reveals increased fat spaces accompanied by the extracellular deposition of a pale, mucinous matrix material.
*   **Prognosis and Recovery:** Although it is an uncommon etiology for bone marrow failure, this transformation is completely reversible once adequate nutritional status is restored.

> [!warning] Diagram Alert
> Microscopic appearance of gelatinous transformation of bone marrow showing pale mucinous matrix material deposition and increased fat spaces replacing normal hematopoietic cells

### Mnemonic
To remember the key pathological features of Anorexia Nervosa, remember **GAMER**:
*   **G**elatinous transformation of the bone marrow
*   **A**lbumin remains relatively normal (visceral protein spared)
*   **M**ucinous matrix deposition
*   **E**levated cortisol / Energy from somatic breakdown
*   **R**eversible with proper nutrition

### Summary Table: Key Metabolic and Pathological Findings

| Feature | Characteristic Findings |
| :--- | :--- |
| **Somatic protein** | Markedly depleted (severe muscle wasting) |
| **Visceral protein** | Spared (serum albumin typically normal) |
| **Hormonal Profile** | Low leptin, High cortisol |
| **Immune System** | Decreased T-cell–mediated immunity |
| **Bone Marrow** | Gelatinous transformation with mucinous matrix material (pathognomonic) |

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
