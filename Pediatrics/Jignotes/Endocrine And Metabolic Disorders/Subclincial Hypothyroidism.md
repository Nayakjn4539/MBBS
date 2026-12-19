---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 388
---

# Subclincial Hypothyroidism

### Subclinical Hypothyroidism

#### Definition and Biochemical Profile
Subclinical hypothyroidism is a biochemical state characterized by mild elevations of [[thyroid-stimulating hormone]] (TSH) with normal levels of free thyroxine (FT4). Typically, the TSH level in these cases is mildly elevated, usually remaining below 10 mU/L. 

#### Etiology and Associated Conditions
*   **[[Obesity]]:** This biochemical pattern is frequently observed in children presenting with obesity. It is highly important to note that the mildly elevated TSH levels seen in obese children represent the effect, and not the primary cause, of the obesity. 
*   **Iodine Deficiency:** In regions with endemic iodine deficiency, children and adolescents may develop subclinical hypothyroidism alongside other manifestations such as [[goiter]] and impaired physical and mental functions.

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for elevated tsh with normal ft4 leading to a diagnosis of subclinical hypothyroidism

#### Clinical Course and Prognosis
The natural history of subclinical hypothyroidism in the pediatric population is generally benign. In the majority of cases, the mild elevation in TSH is transient, and these biochemical findings spontaneously reverse over a period of 3 to 6 months. 

#### Management and Indications for Treatment
Because the condition frequently reverses on its own, routine treatment with [[thyroxine]] is not universally indicated, especially in cases of isolated obesity where the TSH elevation is merely a secondary effect.

**Table: Clinical Approach to Subclinical Hypothyroidism**

| Management Approach | Clinical Indicators |
| :--- | :--- |
| **Observation** | Transient mild TSH elevation (<10 mU/L), normal FT4, isolated obesity, absence of anti-TPO antibodies. |
| **Initiate Treatment** | Presence of specific risk factors for progression to overt[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] (detailed below). |

Specific clinical scenarios warrant the initiation of thyroxine therapy. Treatment should be actively considered in children who present with any of the following:
1.  **Thyromegaly:** Presence of a clinical goiter.
2.  **Autoimmunity:** Positive anti-TPO antibodies (anti-thyroperoxidase antibodies), which strongly suggest an underlying [[Hashimoto Thyroiditis|autoimmune thyroiditis]].
3.  **Genetics/Family History:** A strong family history of hypothyroidism.
4.  **Persistent Abnormalities:** If the TSH level is persistently elevated upon serial monitoring over time.

**Mnemonic:** 
To easily remember when to treat a child with Subclinical Hypothyroidism, use the mnemonic **T-A-P-E**:
*   **T**hyromegaly (goiter)
*   **A**ntibodies positive (anti-TPO antibodies)
*   **P**edigree / Parents (family history of hypothyroidism)
*   **E**levated persistently (TSH consistently high on follow-up)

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
