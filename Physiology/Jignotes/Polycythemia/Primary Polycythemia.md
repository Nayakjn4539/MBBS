---
status: pending
tags: []
subject: Physiology
topic: Polycythemia
up: 442
---

# Primary Polycythemia

### Definition and Overview
Primary polycythemia, commonly known as [[Polycythemia vera]] (or polycythemia rubra vera), is a clonal neoplastic disorder affecting the hematopoietic stem cells. While the term polycythemia strictly denotes an increase in all cell types of the blood, it traditionally represents a significant increase in the number of red blood cells. 

### Pathophysiology
The core functional defect in Polycythemia vera originates in the bone marrow:
*   **Stem Cell Transformation:** A single hematopoietic stem cell transforms and gains a selective growth advantage.
*   **Clonal Expansion:** This mutated cell gradually outcompetes normal cells, becoming the major source of marrow precursors.
*   **Panmyelosis:** Because the mutation occurs at the pluripotent stem cell level, the bone marrow becomes characteristically hypercellular, involving excessive production across all hematopoietic lineages. 
*   **Excess Erythroid Production:** The most prominent resulting feature is the massive, unregulated production of the erythroid lineage, leading to a drastically elevated red blood cell mass.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of polycythemia vera from a mutated hematopoietic stem cell to clonal expansion, hypercellular bone marrow, and the resulting clinical manifestations of hyperviscosity and thrombosis

### Clinical Features
The disease typically manifests in the 6th decade of life and presents with symptoms largely related to hyperviscosity, hypervolemia, and hypermetabolism. 

*   **Plethora:** A ruddy, flushed complexion due to the massive increase in red blood cells.
*   **Pruritus:** Intense itching, classically worsening after a warm bath or shower.
*   **Headache:** Caused by sludging of blood and hyperviscosity in the cerebral circulation.
*   **[[Thrombosis]]:** Abnormal clot formation due to high cellular mass and thrombocytosis, leading to cardiovascular and cerebrovascular events.
*   **GI bleeding:** Gastrointestinal hemorrhage is a common paradoxical presentation.

> **Mnemonic for Polycythemia Vera Presentation: The "4 Ps"**
> *   **P**lethora (ruddy complexion)
> *   **P**ruritus (itching)
> *   **P**ounding headaches
> *   **P**lugs (Thrombosis/clots)

### Laboratory Diagnosis
Diagnosis is confirmed through peripheral blood smears, cell counts, and bone marrow evaluation:

| Parameter | Characteristic Finding in Polycythemia Vera |
| :--- | :--- |
| **Erythrocyte count** | Usually very high. |
| **Leucocytes** | Leucocytosis is common, specifically with absolute neutrophilia. |
| **[[Platelets]]** | Thrombocytosis is a frequent finding. |
| **Bone Marrow** | Characteristically hypercellular with the involvement of all cell lineages (panmyelosis). |

### Treatment and Management
Management of Polycythemia vera focuses on reducing the red blood cell mass, preventing thrombotic complications, and suppressing abnormal marrow activity:
1.  **Phlebotomy:** The primary treatment modality involves the therapeutic removal of blood. Typically, about 500 ml of blood is removed over a 2 to 4 day period to rapidly reduce blood volume and viscosity.
2.  **Myelosuppressive drugs:** Pharmacological agents such as hydroxyurea and [[busulfan]] are prescribed to directly inhibit abnormal bone marrow activity and control the overproduction of all blood cell lines.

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
