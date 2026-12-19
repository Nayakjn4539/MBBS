---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 59
---

# Complement System - Alternative

### **Overview of the Complement System**
The [[complement system]] is a crucial component of innate immunity, consisting of a group of [[plasma proteins]] synthesized primarily in the liver and numbered C1 to C9 ``. These proteins normally circulate in the blood in an inactive precursor state and must be enzymatically activated to acquire their functional properties ``. 

The most critical and decisive step in the activation of the complement cascade is the proteolysis (cleavage) of the third component, C3 ``. This cleavage can be triggered by three distinct pathways ``:
1. **Classical pathway** 
2. **Alternative pathway** 
3. **Lectin pathway**

> [!warning] Diagram Alert
> Flowchart illustrating the three pathways of the Complement System converging on C3 cleavage, leading to inflammation, opsonization, and MAC formation

---

### **The Alternative Pathway**
Unlike the classical pathway, which is activated by antigen-antibody complexes, the alternative pathway provides a rapid, innate defense mechanism. It is triggered directly by microbial components (e.g., bacterial cell wall products) and other substances like products released from necrotic or damaged cells ``. 

Once triggered, the alternative pathway causes the cleavage of C3, initiating a downstream cascade of enzymatic reactions that ultimately assist the inflammatory response and destroy the offending pathogen ``.

---

### **Effector Functions of the Complement System**
Once the complement cascade is activated via the alternative pathway (or any other pathway), the generated active protein fragments mediate several critical inflammatory and defensive responses ``:

*   **Vascular Responses via Anaphylatoxins**: Fragments C3a, C4a, and C5a act as anaphylatoxins. They stimulate the release of [[histamine]] from mast cells, causing marked vasodilation and increased vascular permeability resulting in [[edema]] ``.
*   **Leukocyte Activation and Chemotaxis**: C5a is a highly potent chemotactic agent that recruits [[Leukocyte Classification#Neutrophils|neutrophils]] and [[monocytes]] to the site of injury or infection ``.
*   **Opsonization and [[Phagocytosis]]**: C3b acts as an opsonin by coating the surface of microbes. This coating makes the microbes highly recognizable to phagocytes, drastically enhancing phagocytosis ``.
*   **Cell Lysis**: The terminal components of the cascade (C5b-9) assemble to form the Membrane Attack Complex (MAC). The MAC inserts into the cell membrane of the microbe, creating pores that lead to cell lysis and death ``.

| **Complement Component** | **Primary Effector Function in Inflammation** |
| :--- | :--- |
| **C3a, C4a, C5a** | Anaphylatoxins (stimulate histamine release, mediate vasodilation) `` |
| **C5a** | Chemotaxis (recruits leukocytes) `` |
| **C3b** | Opsonization (coats microbes for phagocytosis) `` |
| **C5b-9** | Membrane Attack Complex (creates pores causing cell lysis) `` |

> **Mnemonic to Remember Complement Fragment Functions:**
> *   **"A"** stands for **A**naphylatoxin and **A**ttraction (Chemotaxis via C5**a**).
> *   **"B"** stands for **B**inding (Opsonization via C3**b**) and **B**uilding the MAC (C5**b**-9).

---

### **Regulation of the Complement System**
To prevent severe damage to the host's own cells (innocent bystander injury), the complement system is tightly regulated by circulating and cell membrane-bound inhibitors ``. 
*   Host cells express specific GPI-anchored proteins, such as CD55 (Decay Accelerating Factor or DAF) and CD59 (Membrane Inhibitor of Reactive Lysis or MIRL), which inhibit complement activation and MAC formation on healthy tissues ``.

#### **Pathology Correlation: [[Paroxysmal Nocturnal Hemoglobinuria]] (PNH)**
*   An acquired somatic mutation in the PIGA gene leads to the deficient synthesis of these protective GPI-linked complement regulatory proteins (CD55 and CD59) on hematopoietic stem cells ``.
*   The absence of these regulators renders red blood cells highly susceptible to complement-mediated cell lysis, resulting in the life-threatening clinical disorder known as Paroxysmal Nocturnal Hemoglobinuria (PNH) ``.

---

### **Diseases Associated with the Alternative Pathway**
Aberrant activation or dysregulation specifically involving the alternative pathway is strongly associated with certain inflammatory and autoimmune conditions:

*   **[[Dense Deposit Disease]] (Type II [[Membranoproliferative Glomerulonephritis]])**:
    *   This is a prototypical "alternate pathway disease" accounting for about 30% of Membranoproliferative Glomerulonephritis cases ``.
    *   **Pathogenesis**: Patients develop an IgG autoantibody termed C3 nephritic factor. This antibody continuously activates the alternative complement pathway ``.
    *   **Morphology**: Characterized by the prominent deposition of electron-dense material directly into the lamina densa of the glomerular basement membrane ``.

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
