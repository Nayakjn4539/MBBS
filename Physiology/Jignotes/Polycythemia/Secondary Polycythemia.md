---
status: pending
tags: []
subject: Physiology
topic: Polycythemia
up: 443
---

# Secondary Polycythemia

### Secondary Polycythemia (Secondary Erythrocytosis)

**Definition and Pathophysiology**
Secondary polycythemia, also referred to as secondary erythrocytosis, is a condition characterized by an increased red cell mass that occurs secondary to another underlying condition or disease. Unlike [[primary polycythemia]] ([[polycythemia vera]]), which is a clonal stem cell disorder, the secondary forms are strictly driven by an increase in the secretion of [[erythropoietin]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiology of secondary polycythemia, branching into appropriate (hypoxia-driven) and inappropriate (tumor/endocrine-driven) erythropoietin secretion pathways

**Classification and Etiology**
The condition is broadly divided into two main categories based on whether the increase in erythropoietin is a physiological compensatory response to tissue hypoxia or an abnormal, pathological secretion.

#### 1. Appropriate Increase in Erythropoietin Secretion
This form is proportionate to the degree of tissue hypoxia. The body attempts to compensate for low oxygen levels by stimulating the production of more erythropoietin, which in turn drives [[erythropoiesis]]. 

Common triggers include:
*   **High altitude:** Lower ambient oxygen tension leads to chronic systemic hypoxia.
*   **[[Congenital heart disease]]:** Specifically structural defects causing a right-to-left shunt, which mixes deoxygenated blood with oxygenated systemic blood.
*   **Chronic pulmonary diseases:** Conditions that impair gas exchange in the lungs.
*   **Chronic smokers:** Elevated carboxyhemoglobin levels lead to a functional state of tissue hypoxia.
*   **Enzyme deficiency in [[red cells]]:** Metabolic defects that impair oxygen delivery to tissues.

#### 2. Inappropriate Increase in Erythropoietin Secretion
This occurs when erythropoietin is secreted autonomously by tumors or cysts, completely independent of the body's actual oxygen demands (i.e., no tissue hypoxia is present).

| Organ System | Specific Pathology Causing Inappropriate EPO Secretion |
| :--- | :--- |
| **[[Kidney]]** | Renal tumors, renal cyst, hydronephrosis |
| **Liver** | Liver tumors (mainly hepatocarcinoma) |
| **Brain** | Brain tumors (specifically cerebellar hemangioma) |
| **Endocrine System** | Endocrine disorders [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]], virilizing ovarian tumors, Bartter syndrome) |

*Mnemonic to remember organs associated with inappropriate EPO secretion:*
**"Real Livers Bleed Erythropoietin"**
*   **R**enal (Renal tumors, [[renal cysts]])
*   **L**iver (Hepatocarcinoma)
*   **B**rain (Cerebellar hemangioma)
*   **E**ndocrine (Pheochromocytoma, virilizing ovarian tumors)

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
