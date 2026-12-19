---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 861
---

# Cretinism

### Cretinism ([[Congenital Hypothyroidism]])

**Definition**
Cretinism refers to a condition characterized by severely stunted physical growth and mental retardation due to untreated congenital hypothyroidism. Fundamentally,[[Pathology/Jignotes/Endocrine System/Hypothyroidism]]] is a structural or functional derangement that interferes with the production of adequate levels of [[thyroid hormones]]. *Please note: To provide a complete and exam-ready overview, specific clinical manifestations of cretinism detailed below are drawn from external medical knowledge and warrant independent verification, as the provided texts primarily outline general thyroid disorder etiologies.*

**Etiopathogenesis**
The development of cretinism is rooted in factors that cause primary congenital hypothyroidism. The causes of insufficient thyroid parenchyma or disrupted hormone synthesis in infants include:
*   **Developmental anomalies:** Such as thyroid dysgenesis (which includes agenesis, hypoplasia, or an ectopic [[thyroid gland]]).
*   **Genetic defects:** Heritable biosynthetic defects in thyroid hormone synthesis (dyshormonogenesis).
*   **Nutritional factors:** Severe maternal iodine deficiency during pregnancy.
*   **Iatrogenic causes:** Maternal exposure to radiation injury or maternal use of anti-thyroid drugs.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of cretinism starting from iodine deficiency or thyroid dysgenesis leading to decreased thyroid hormones and resulting in impaired physical and mental development

**Classification of Cretinism**
Based on the underlying etiology, cretinism is broadly divided into two clinical types:

| Feature | **Endemic Cretinism** | **Sporadic Cretinism** |
| :--- | :--- | :--- |
| **Cause** | Severe dietary iodine deficiency in a specific geographic region. | Genetic or developmental anomalies like thyroid dysgenesis or biosynthetic defects. |
| **Prevalence** | Areas with iodine-depleted soil (e.g., inland mountainous regions). | Occurs randomly; not restricted to specific geographical areas. |
| **Prevention** | Maternal iodine supplementation during early pregnancy. | Early detection via neonatal screening. |

**Clinical Features**
Thyroid hormones are critical for normal brain maturation and skeletal growth during fetal life and early childhood. A deficiency during this critical window leads to:
*   *Nervous System:* Severe mental retardation, delayed motor milestones, spasticity, and deaf-mutism.
*   *Skeletal System:* Stunted growth (dwarfism), short limbs, delayed bone maturation, and delayed fontanelle closure.
*   *Facial Features:* Coarse facies, wide-set eyes, depressed nasal bridge, and a characteristic protruding tongue ([[macroglossia]]).
*   *Gastrointestinal:* Severe constipation, poor feeding, and a prominent umbilical hernia.
*   *Skin:* Dry, thickened, and cool skin.

> **Mnemonic for Clinical Features of Cretinism:**
> **C R E T I N**
> **C**oarse facial features
> **R**etardation (mental and physical)
> **E**nlarged tongue (macroglossia)
> **T**hick, dry skin
> **I**nfantile proportions (short stature)
> **N**avel hernia (umbilical hernia)

**Laboratory Diagnosis**
Early diagnosis is vital to prevent irreversible brain damage, as early treatment can reverse many of the systemic effects. 
*   **Thyroid Profile:** The diagnosis of primary hypothyroidism is indicated by an increased [[thyroid-stimulating hormone]] (TSH) level accompanied by low free T4 and T3 levels.
*   **Neonatal screening:** Routine screening of heel-prick blood for TSH levels shortly after birth is the gold standard for early detection of this condition.
*   **Radiology:** Skeletal X-rays reveal delayed ossification centers and epiphyseal dysgenesis.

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
