---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 865
---

# Granulomatous Thyroiditis

### Synonyms
*   de Quervain's thyroiditis
*   Giant cell thyroiditis
*   Subacute granulomatous thyroiditis
*   Viral thyroiditis

### Etiology and Pathogenesis
Granulomatous thyroiditis is an inflammatory condition of the [[thyroid gland]] that classically follows a viral infection. The pathogenesis follows a distinct immune-mediated sequence:
1.  **Viral Trigger:** A preceding viral infection initiates the process.
2.  **Genetic Susceptibility:** The disease has a well-documented association with the HLA-B35 antigen.
3.  **Immune Activation:** Viral antigens are presented to the immune system in association with HLA-B35.
4.  **Cellular Damage:** This presentation triggers the formation of cytotoxic T cells.
5.  **Follicular Destruction:** The cytotoxic T cells directly attack and damage the thyroid follicular cells. 
6.  **Hormone Release:** Damage leads to the rupture of thyroid follicles and a massive release of preformed [[thyroid hormones]] into the systemic circulation.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of de quervain thyroiditis from viral infection to recovery

### Pathophysiology and Clinical Course
The disease is uniquely characterized by a **triphasic, self-limited course** that resolves completely:
1.  **Initial Phase (Transient Hyperthyroidism):** The sudden rupture of follicles causes a massive leak of thyroid hormones, leading to temporary [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]].
2.  **Second Phase (Transient Hypothyroidism):** As the stored hormones are depleted and the thyroid substance is temporarily lost due to cellular damage, the patient enters a phase of [[Pathology/Jignotes/Endocrine System/Hypothyroidism]].
3.  **Resolution (Recovery):** The condition is self-limited; the thyroid gland heals, and the patient fully recovers. It *does not* progress to permanent hypothyroidism.

### Clinical Features
*   **Painful Neck Mass:** Patients classically present with a distinctly **tender thyroid** gland and neck pain.
*   **Fever:** Can present as pyrexia of unknown origin.
*   **Thyrotoxic Symptoms:** Clinical signs of hyperthyroidism (e.g., palpitations, tremors, heat intolerance) are present during the initial active phase of follicular destruction.

### Morphology
*   The condition is defined by the presence of **granulomatous inflammation** within the thyroid gland.
*   Histologically, it is characterized by the presence of prominent multinucleated giant cells (which gives it the alternative name, giant cell thyroiditis).

### Summary Table: de Quervain's Thyroiditis

| Feature | Characteristic Description |
| :--- | :--- |
| **Alternative Names** | de Quervain's thyroiditis, giant cell thyroiditis, viral thyroiditis |
| **Etiology** | Post-viral infection |
| **Genetic Link** | HLA-B35 |
| **Classic Presentation** | Exquisitely **tender thyroid** with neck pain |
| **Clinical Course** | Transient hyperthyroidism $\rightarrow$ Transient hypothyroidism $\rightarrow$ Full recovery |
| **Long-term Sequelae** | Does *not* progress to permanent hypothyroidism |

> **Mnemonic to remember de Quervain's Thyroiditis:**
> **"de Quervain is a PAIN"**
> **P**ainful/tender thyroid
> **A**ntigen association with HLA-B35
> **I**nfection (viral) triggers it
> **N**o permanent hypothyroidism (self-limited)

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
