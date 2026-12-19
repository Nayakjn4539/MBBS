---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 487
---

# Paroxysmal Nocturnal Hemoglobinuria

### Paroxysmal Nocturnal Hemoglobinuria (PNH)

**Paroxysmal nocturnal hemoglobinuria** (PNH) is a rare, acquired clonal stem cell disorder characterized by the abnormal sensitivity of red blood cells (RBCs) to the hemolytic action of the [[complement system]]. It is unique because it is the *only* hemolytic anemia caused by an acquired genetic defect in the cell membrane.

#### Etiopathogenesis and Molecular Basis
The core pathophysiology of PNH revolves around a genetic mutation in the hematopoietic stem cell that leads to a structural membrane defect:
*   **Genetic Mutation:** A somatic mutation occurs in the X-linked **PIGA gene** (phosphatidylinositol glycan class A).
*   **Structural Defect:** The PIGA gene is essential for synthesizing the **GPI anchor** (glycosylphosphatidylinositol), a specialized phospholipid that tethers various functional proteins to the cell membrane.
*   **Protein Deficiency:** Defective GPI anchors lead to a partial or absolute deficiency of all GPI-linked cell membrane proteins. The most critical missing proteins are two complement regulatory proteins:
    *   **CD55** (also known as **decay accelerating factor** or DAF): Normally inactivates C3 convertase.
    *   **CD59** (also known as **membrane inhibitor of reactive lysis** or MIRL): Normally inhibits the formation of the membrane attack complex (MAC).
*   **Hemolysis:** Normally, small amounts of complement are continuously generated via the alternative pathway. Without the protective shields of CD55 and CD59, the PNH red blood cells are abnormally susceptible to complement-mediated **[[Pre-Hepatic Jaundice|intravascular hemolysis]]**. 

> [!warning] Diagram Alert
> Pathogenesis of PNH showing PIGA gene mutation leading to absent GPI anchor, resulting in loss of CD55 and CD59, followed by MAC formation and complement-mediated RBC lysis

#### Clinical Features
The clinical presentation is highly variable but classically includes a triad of hemolysis, pancytopenia, and thrombosis:
1.  **Nocturnal Hemoglobinuria:** The classic presentation involves the passage of reddish-brown or dark urine upon waking up in the morning. *Reasoning:* Mild respiratory acidosis occurs during sleep (due to shallow breathing and retained CO2), which slightly lowers blood pH. This acidic environment optimally activates the alternative complement pathway, leading to episodic nocturnal RBC destruction and subsequent morning hemoglobinuria.
2.  **[[Thrombosis]]:** This is the **most common cause of death** in PNH patients. Thrombosis often occurs in unusual venous sites, such as the hepatic vein (causing **[[Budd-Chiari syndrome]]**), portal veins, or cerebral sinuses.
3.  **Pancytopenia:** Because the mutation occurs at the level of the multipotent stem cell, all myeloid lineages are affected. This leads to anemia, leukopenia, and thrombocytopenia.
4.  **Disease Associations:** PNH is strongly associated with and can evolve into [[aplastic anemia]], [[myelodysplastic syndrome]] (MDS), and rarely, acute leukemia.

#### Laboratory Diagnosis
A stepwise approach combining screening and definitive tests is used for the diagnosis of PNH.

| Investigation Category | Specific Test / Finding | Interpretation / Significance |
| :--- | :--- | :--- |
| **Complete Blood Count (CBC)** | Pancytopenia | Decreased RBCs, WBCs, and platelets due to underlying stem cell defect. |
| **Urine Analysis** | Hemoglobinuria & Hemosiderinuria | Grossly dark urine; positive for hemoglobin and hemosiderin (indicates chronic intravascular hemolysis). |
| **Screening Test** | Sucrose hemolysis test | Low ionic strength medium (sucrose) promotes complement binding. Hemolysis >10% suggests PNH. |
| **Confirmatory Test (Historical)** | Ham's acidified serum test | Patient's RBCs are incubated with normal serum and mild acid. Acid activates complement alternative pathway, causing marked hemolysis of PNH cells. |
| **Gold Standard Test** | **Flow cytometry** | The best and most definitive test. Demonstrates the absence or deficiency of GPI-linked proteins (**CD55** and **CD59**) on RBCs, and CD14 or CD66b on leukocytes. |
| **Advanced Marker** | FLAER test | **FLAER** (fluorescent aerolysin) binds directly to the GPI linkage. Granulocytes and monocytes lacking the GPI anchor will not bind FLAER. Highly sensitive and specific. |

#### Mnemonic for PNH
To easily remember the core concepts of Paroxysmal Nocturnal Hemoglobinuria, use the **PNH** mnemonic:
*   **P** = **PIGA mutation** / **Pancytopenia**
*   **N** = **Nocturnal hemolysis** / **Negative** for CD55 & CD59
*   **H** = **Ham's test** positive / **[[Hepatic vein thrombosis]]** (Budd-Chiari syndrome)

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
