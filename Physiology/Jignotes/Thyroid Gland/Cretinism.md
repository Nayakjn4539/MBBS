---
status: pending
tags: []
subject: Physiology
topic: Thyroid Gland
up: 887
---

# Cretinism

**Cretinism** is a condition of severe[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]] that occurs during fetal life, infancy, or early childhood. Because [[thyroid hormones]] are highly essential for normal growth, physical development, and brain development in the first year of life, their deficiency during this critical period leads to devastating and largely irreversible physiological and neurological deficits.

#### Etiology and Causes
The absence or severe hypofunction of the thyroid gland during fetal and neonatal life can be attributed to several factors:
*   **Congenital Defects:** Agenesis or dysgenesis of the thyroid gland.
*   **Endemic Iodine Deficiency:** Lack of adequate dietary [[iodine]] in the mother during pregnancy and in the infant (often associated with [[Goiter|endemic goiter]]).
*   **Genetic Defects:** Inherited deficiencies in thyroid hormone synthesis, such as the failure of thyrocytes to transport iodide.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of cretinism from iodine deficiency or genetic defects to impaired brain and skeletal development

#### Clinical Features
The clinical presentation of cretinism spans multiple organ systems, with the most profound impacts on the [[central nervous system]] and skeletal growth.

*   **Neurological Manifestations:**
    *   **Mental retardation:** Severe and irreversible if not treated immediately after birth.
    *   **Motor rigidity:** Abnormal muscle tone and stiffness.
    *   **[[Cretinism|Deaf-mutism]]:** Deafness and inability to speak, partially due to defective thyroid hormone synthesis pathways that may also affect the [[cochlea]].
*   **Physical and Growth Manifestations:**
    *   **Dwarfism (Thyroid Dwarf):** Severe stunting of physical growth and delayed bone maturation.
    *   **Facial and Abdominal Features:** A characteristic potbelly and protrusion of tongue (macroglossia).
    *   **Metabolic:** Extreme decrease in overall body metabolism, poor resistance to cold.

> [!warning] Diagram Alert
> physical appearance of a child with cretinism showing potbelly and protruded tongue

#### Differential Diagnosis: Thyroid Dwarf vs. Pituitary Dwarf
It is crucial to distinguish the dwarfism caused by cretinism (a thyroid dwarf) from that caused by [[growth hormone deficiency]] (a pituitary dwarf).

| Feature | Thyroid Dwarf (Cretinism) | [[Pituitary Dwarfism]] |
| :--- | :--- | :--- |
| **Mental Development** | Severe mental retardation | Relatively normal mental power |
| **Physical Proportions** | Disproportionate (e.g., potbelly, protrusion of tongue) | Well-proportioned, but overall small body mass |
| **Hormonal Deficit** | Lack of [[thyroxine]] (T4) and [[triiodothyronine]] (T3) | Lack of [[growth hormone]] ([[Growth Hormone\|GH]]) |
| **Developmental Delay** | Delayed bone and sexual maturation | Delayed bone and sexual maturation |

#### Diagnosis and Management
*   **Neonatal Screening:** Thyroxine deficiency must be detected immediately after birth because the first few months are critical for brain development.
*   **Replacement Therapy:** The mainstay of treatment is the prompt administration of thyroxine (T4) to maintain normal plasma levels.
*   **Prognosis:** If thyroid hormone replacement is instituted immediately after birth, physical growth and mental development can proceed relatively normally. If delayed, the mental retardation becomes permanent. 

#### Mnemonic for Cretinism Features
**C.R.E.T.I.N.**
*   **C**ongenital 
*   **R**etardation (Mental) / **R**igidity (Motor)
*   **E**ndemic (often due to iodine deficiency)
*   **T**ongue protruded / **T**hyroxine needed
*   **I**nfancy onset
*   **N**eurological deficits (deaf-mutism)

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
