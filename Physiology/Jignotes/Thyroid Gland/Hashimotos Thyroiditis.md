---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 888
---

# Hashimotos Thyroiditis

### Pathophysiology & Etiology

[[Hashimoto Thyroiditis|Hashimoto's thyroiditis]] is a chronic form of autoimmune thyroiditis that ultimately results in primary[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]]. 
*   **Autoantibody Production:** The disease is characterized by the immune system inappropriately forming autoantibodies directed against key thyroid components, specifically [[thyroglobulin]] and [[thyroid peroxidase]].
*   **Cellular Damage:** This autoimmune attack leads to the progressive damage, destruction, and [[Tissue Necrosis|necrosis]] of thyroid cells, which progressively diminishes the gland's ability to synthesize and secrete [[thyroid hormones]].

> [!warning] Diagram Alert
> flowchart showing progression from early hyperthyroidism to late hypothyroidism in hashimotos thyroiditis

### Clinical Progression

The clinical manifestation of Hashimoto's thyroiditis biphasic, though the initial phase is often missed:
1.  **Early Stage (Transient Hyperthyroidism):** In the early stages of the disease, the rapid destruction of thyroid follicles leads to the spilling of preformed thyroid hormones into the bloodstream, causing a transient phase of[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]]. 
2.  **Late Stage (Established Hypothyroidism):** Ultimately, the thyroid gland is destroyed, resulting in permanent hypothyroidism. Many patients never recall the transient hyperthyroid phase and only present to the clinician once hypothyroid symptoms develop.

### Clinical Features (Hypothyroid Phase)

Because Hashimoto's thyroiditis is the most common cause of primary hypothyroidism, patients present with classic hypometabolic features:
*   **Neck/Throat:** [[Goiter|Goitre]] (enlarged thyroid gland) and a thick, husky voice due to myxomatous tissue infiltrating the vocal cords.
*   **Metabolic:** Cold intolerance (due to a low [[basal metabolic rate]]), weight gain, and obesity despite a poor appetite.
*   **Dermatologic:** Dry, yellow skin (caused by [[Vitamin A#Carotenemia|carotenemia]]) and a puffy face with non-pitting edema (due to mucopolysaccharide accumulation absorbing water). Loss of hair is also common.
*   **Neurologic/Psychiatric:** Poor memory, inability to concentrate, extreme weakness, easy tiredness, and occasionally psychosis (myxedema madness).
*   **Gastrointestinal:** [[Constipation]] due to decreased gastrointestinal motility.
*   **Reproductive:** Menorrhagia, loss of libido, and infertility.
*   **Cardiovascular:** Hypotension or [[Systemic hypertension|hypertension]] due to atherosclerotic changes.

> **Mnemonic for Hypothyroidism Symptoms:**
> **MOM'S SO TIRED**
> **M**emory loss
> **O**besity
> **M**enorrhagia
> **S**lowness
> **S**kin and hair dryness
> **O**nset is gradual
> **T**iredness
> **I**ntolerance to cold
> **R**educed heart rate
> **E**nergy falls
> **D**epressed basal metabolic rate

### Diagnosis & Investigations

#### 1. Thyroid Function Tests (TFTs)
The diagnosis of established Hashimoto's thyroiditis reveals a classic primary hypothyroid panel. 

| Parameter | Level in Established Hashimoto's |
| :--- | :--- |
| **Plasma Total T3 & T4** | Low |
| **Plasma Free T3 & T4** | Low |
| **Plasma [[Thyroid-Stimulating Hormone\|TSH]]** | High |
| **Concentration of Binding Proteins** | Normal |

#### 2. Autoantibody Screening
Detection of specific thyroid antibodies confirms the autoimmune etiology. Blood tests will typically be positive for:
*   **Anti-thyroglobulin antibodies**
*   **Anti-thyroid peroxidase antibodies**

#### 3. Cytology
Fine needle aspiration cytology (FNAC) is a highly sensitive diagnostic tool used to rule out malignancies and confirm thyroiditis.
*   **Classic Histologic Finding:** The biopsy will demonstrate a sheet of HÃ¼rthle cells accompanied by a dense lymphoid infiltrate.

> [!warning] Diagram Alert
> histological slide of hashimotos thyroiditis showing hurthle cells and lymphoid infiltrate

### Treatment

*   **Hormone Replacement:** The mainstay of treatment is lifelong thyroid hormone replacement therapy.
*   **Drug of Choice:** Synthetic [[thyroxine]] (T4) is instituted at a dose (usually 10 to 15 Âµg/kg/day) appropriate to maintain normal plasma levels of the hormone and to normalize the basal metabolic rate.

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
