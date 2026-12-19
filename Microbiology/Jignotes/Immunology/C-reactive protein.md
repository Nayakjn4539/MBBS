---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 328
---

# C-reactive protein

### **Overview of C-Reactive Protein (CRP)**
[[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP) is a prominent member of the [[acute phase reactant proteins]] (APRs). 

*   **Site of Synthesis**: APRs like C-reactive protein are primarily synthesized by the liver. While maintained at steady concentrations normally, their synthesis increases exponentially during acute inflammatory conditions. 
*   **Alternative Cellular Sources**: In addition to the liver, APRs can be synthesized by [[Mechanisms maintining Fluidity of Blood|endothelial cells]], [[Scleroderma|fibroblasts]], [[monocytes]], and adipocytes.

### **Clinical Significance in Infections (Based on Sources)**
C-reactive protein serves as a crucial nonspecific laboratory marker for various inflammatory and infectious conditions:
*   **[[Acute Rheumatic Fever]]**: An elevated C-reactive protein level serves as a minor manifestation (supporting laboratory evidence) in the revised Jones criteria for the diagnosis of acute rheumatic fever following a streptococcal infection.
*   **[[Pneumococcal Infections]]**: Elevated levels of C-reactive protein, along with other acute phase reactants like procalcitonin, are seen as nonspecific findings in invasive infections caused by *Streptococcus pneumoniae*.

*(Note: The following detailed biochemical, functional, and diagnostic information regarding CRP is not from the provided sources and should be independently verified.)*

### **Functions and Immunological Mechanisms**
C-reactive protein plays a major role in the innate immune system:
*   **Target Recognition**: C-reactive protein binds to phosphocholine expressed on the surface of dead/dying host cells and certain bacteria (such as *Streptococcus pneumoniae*).
*   **Complement Activation**: Once bound to a target, C-reactive protein activates the classical complement pathway by binding to the C1q complex, facilitating the clearance of the microbe.
*   **Opsonization**: It acts as an opsonin, enhancing [[Phagocytosis|phagocytosis]] by [[macrophages]] and [[Leukocyte Classification#Neutrophils|neutrophils]] which possess specific CRP receptors.

### **Diagnostic Utility** 
Because of its rapid response to [[inflammation]], testing for C-reactive protein in the serum is widely used in clinical medicine.

| Clinical Application | Diagnostic Value |
| :--- | :--- |
| **Infection vs. Non-infection** | Highly elevated C-reactive protein generally points to a bacterial infection rather than a viral infection. |
| **Monitoring Treatment** | A rapid fall in C-reactive protein levels indicates a positive response to antibiotic therapy or resolution of inflammation. |
| **Cardiovascular Risk** | High-sensitivity CRP (hs-CRP) is used to evaluate the baseline risk of [[Cardiovascular Diseases\|cardiovascular disease]] related to chronic, low-grade endothelial inflammation. |

> [!warning] Diagram Alert
> flowchart illustrating the production of c-reactive protein in the liver stimulated by interleukin six leading to complement activation and opsonization of bacterial targets

### **Mnemonic**
To remember the core immunological roles of C-reactive protein, remember **CRP**:
*   **C**omplement activation (binds the C1q complex)
*   **R**ecognizes phosphocholine on microbes and damaged cells
*   **P**hagocytosis enhancement (acts as a potent opsonin)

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
