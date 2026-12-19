---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 720
---

# Hypoplasia of Kidneys

### Definition and General Concept
*   **Hypoplasia** is defined as the underdevelopment or incomplete development of an organ or tissue which does not reach the normal adult size. 
*   **Aplasia**, by contrast, is the complete absence or failure of development of an organ to develop or to function normally. 
*   **Renal hypoplasia** specifically refers to a kidney that does not reach its normal adult size due to incomplete embryological development, while maintaining normal structural architecture.

*Please note: While the core definitions of hypoplasia and aplasia are established in the provided text, the specific clinicopathologic details of renal hypoplasia detailed below are drawn from external medical knowledge to provide a comprehensive, exam-ready answer, which you may want to independently verify.*

### Etiopathogenesis
*   **Embryological Defect:** Occurs due to inadequate branching of the ureteric bud or a deficient interaction between the ureteric bud and the metanephric blastema during fetal development.
*   **Genetic Factors:** Often linked to mutations in developmental genes (e.g., *PAX2*, *HNF1B*, *RET*).
*   **Environmental Factors:** Maternal conditions such as [[oligohydramnios]], or in utero exposure to teratogenic drugs (like ACE inhibitors), can limit the growth potential of the fetal kidneys.

> [!warning] Diagram Alert
> embryological development of the kidney showing the interaction between the ureteric bud and metanephric blastema highlighting where the growth failure occurs in hypoplasia

### Morphological Features
**Gross Pathology:**
*   The affected kidney is significantly smaller and lighter than a normal kidney (usually weighing less than 50 grams in an adult).
*   Unlike [[renal dysplasia]], the capsular surface is smooth and lacks cysts.
*   There is a strictly reduced number of renal lobes, calyces, and renal pyramids (typically 6 or fewer, whereas a normal kidney has 8 to 14).

**Microscopic Pathology:**
*   The miniature kidney possesses histologically normal architecture.
*   The glomeruli, renal tubules, and [[blood vessels]] are structurally mature and fully functional but are simply reduced in total quantitative number.
*   *Crucial distinguishing feature:* No dysplastic elements (such as immature mesenchyme or cartilage) are present.

### Clinical Features and Consequences
*   **Unilateral Hypoplasia:**
    *   Most common presentation.
    *   Usually an asymptomatic, incidental finding on [[ultrasonography]] or computed tomography scan.
    *   The contralateral healthy kidney typically undergoes **compensatory hypertrophy** to maintain the body's normal glomerular filtration rate.
*   **Bilateral Hypoplasia:**
    *   Rare and much more clinically severe.
    *   Presents in early childhood as a cause of pediatric [[chronic renal failure]].
    *   Patients may exhibit signs of [[chronic kidney disease]] including polyuria, growth retardation, [[Systemic hypertension|hypertension]], and [[renal osteodystrophy]].

### Differential Diagnosis
| Feature | Renal Hypoplasia | Renal Dysplasia | Renal Agenesis |
| :--- | :--- | :--- | :--- |
| **Size** | Small | Variable (often enlarged/cystic) | Absent |
| **Microscopy** | Normal nephrons | Abnormal structures (e.g., cartilage) | No tissue |
| **Cysts** | Absent | Frequently present | Absent |

### Mnemonic
To easily remember the key features of Renal Hypoplasia, use the word **SMALL**:
*   **S**tructurally normal (normal nephrons, no cysts or dysplasia)
*   **M**iniature size (does not reach normal adult weight)
*   **A**bsence of adequate renal lobes (usually 6 or fewer)
*   **L**ow overall number of glomeruli
*   **L**ikely asymptomatic if unilateral (due to compensatory hypertrophy)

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
