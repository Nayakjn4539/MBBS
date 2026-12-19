---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 420
---

# Abnormal Forms of Red Cells

### Variations in Red Blood Cell Size (Anisocytosis)
Anisocytosis refers to an abnormal variation in the size of circulating red blood cells. 

*   **Microcyte**: These are abnormally small red blood cells. They often contain too little [[hemoglobin]] (hypochromic) and are a hallmark of **microcytic hypochromic anemia** or **iron-deficiency anemia** that can result from inadequate iron intake or chronic blood loss.
*   **Macrocyte (or Megaloblast)**: These are abnormally large, oversized red blood cells that often present with bizarre shapes and highly fragile membranes. They are the defining feature of **[[megaloblastic anemia]]** (such as **[[pernicious anemia]]**), which is typically caused by a deficiency in **[[Vitamin B12\|vitamin B12]]** or **[[Folic Acid|folic acid]]**, leading to slow and defective proliferation of erythroblasts in the bone marrow.

### Variations in Red Blood Cell Shape (Poikilocytosis)
Poikilocytosis denotes the presence of abnormally shaped red blood cells in the blood.

*   **Spherocyte**: Spherical red blood cells that lack the normal biconcave shape and central pallor. The fundamental abnormality is a defect in the red cell membrane (often due to decreased spectrin), which decreases the surface area-to-volume ratio and makes the cell rigid and less deformable. These cells are easily trapped and destroyed in the splenic pulp, characteristic of **[[hereditary spherocytosis]]**.
*   **Drepanocyte (Sickle Cell)**: Crescent or sickle-shaped red blood cells. In **[[sickle cell disease]]**, a substitution in the amino acid chain creates abnormal **hemoglobin S**; when deoxygenated, it transforms into a stiff, gelatinous structure that distorts the cell into a sickle shape, leading to vascular obstruction and hemolysis. 
*   **Acanthocyte**: Irregularly shaped cells possessing 2 to 10 hemispherically tipped spicules of variable length and diameter. These are characteristically seen in **[[abetalipoproteinemia]]**, **[[alcoholic liver disease]]**, and severe **malabsorptive states**.
*   **Echinocyte (Burr Cell)**: Crenated red blood cells featuring multiple, evenly spaced, short projections all over the cell surface. Echinocytosis is frequently observed in patients with **[[uremia]]** and **[[Chronic Liver Disease|liver disease]]**.
*   **Target Cell**: These cells display a deeply stained, round central area surrounded by a pale ring, resembling a bullseye target. They are classically associated with **chronic liver disease**.
*   **Schistocyte**: Fragmented, irregularly shaped red blood cells typically resulting from mechanical destruction (intravascular hemolysis).
*   **Dacryocyte**: Tear-drop shaped red blood cells.
*   **Keratocyte**: Horn-shaped red blood cells.
*   **Stomatocyte**: Cells with a slit-like, mouth-shaped area of central pallor.
*   **Elliptocyte**: Oval or elliptical-shaped red blood cells.

> [!warning] Diagram Alert
> illustrations comparing normal biconcave red blood cells with various abnormal forms including microcytes macrocytes spherocytes drepanocytes acanthocytes echinocytes and target cells

### Intracellular Inclusions and Staining Abnormalities
*   **Basophilic Stippling (Punctate Basophilia)**: The presence of discrete blue particles scattered throughout the cytoplasm of red blood cells or [[reticulocytes]]. These clumps represent precipitated RNA materials. They are highly indicative of toxic conditions, most notably **[[lead poisoning]]** (heavy metal poisoning). 

### Summary of Key Red Blood Cell Abnormalities

| Abnormal Cell Type | Distinguishing Feature | Associated Clinical Condition |
| :--- | :--- | :--- |
| **Microcyte** | Abnormally small size | Iron-deficiency anemia |
| **Macrocyte** | Abnormally large size | Megaloblastic anemia, [[Vitamin B12 deficiency]] |
| **Spherocyte** | Spherical, rigid, no central pallor | Hereditary spherocytosis |
| **Drepanocyte** | Crescent/Sickle shape | [[Sickle cell anemia]] |
| **Acanthocyte** | 2-10 irregular, tipped spicules | Abetalipoproteinemia, Alcoholic liver disease |
| **Echinocyte** | Evenly spaced, short projections | Uremia, Liver disease |
| **Target Cell** | Bullseye central staining | Chronic liver disease |
| **Punctate Basophilia** | Blue precipitated RNA clumps | Lead poisoning |

> **Mnemonic for Acanthocyte vs. Echinocyte associations:**
> *   **A**canthocytes = **A**lcoholic liver disease & **A**betalipoproteinemia.
> *   **E**chinocytes = **E**xcess urea (**Uremia**).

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
