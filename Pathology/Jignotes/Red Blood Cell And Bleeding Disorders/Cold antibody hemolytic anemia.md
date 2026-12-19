---
status: pending
tags: []
subject: Pathology
topic: Red Blood Cell And Bleeding Disorders
up: 490
---

# Cold Antibody Hemolytic Anemia

## Overview and Classification
Cold antibody hemolytic anemia is a specific subtype of autoimmune hemolytic anemia (AIHA) characterized by the immunological destruction of red blood cells mediated by antibodies that act optimally at cooler temperatures. 

It can be broadly classified into the following entities:
* Cold hemagglutinin disease.
* Paroxysmal cold hemoglobinuria.
* Secondary forms, such as those associated with mycoplasma infection.

## Pathogenesis
The mechanism of hemolysis in this disorder primarily involves IgM antibodies and the activation of the [[complement system]].
1. **Antibody Binding:** IgM antibodies bind to red blood cells in the cooler, peripheral areas of the body where temperatures drop below 30°C.
2. **Complement Fixation:** Following binding, these antibodies recruit and fix complement components, specifically C3b, to the red cell membrane.
3. **Antibody Dissociation:** As the blood circulates back to the warmer, central areas of the body, the weakly bound IgM antibodies dissociate and are released from the red blood cells.
4. **Opsonization and Destruction:** Although the [[Immunoglobulins|immunoglobulin]] detaches, the C3b remains coated on the red blood cell surface. Since C3b serves as a potent opsonin, the coated red blood cells are readily recognized and phagocytosed by the mononuclear phagocytic system.
5. **Type of Hemolysis:** Because the destruction primarily occurs within macrophages, the mechanism is predominantly [[Fate of Destroyed Red Cells#Extravascular Hemolysis|extravascular hemolysis]].

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of cold antibody AIHA: from IgM binding in cold extremities, complement C3b fixation, detachment of IgM in warmer central circulation, to final phagocytosis by macrophages in the reticuloendothelial system

## Clinical and Laboratory Findings
The diagnosis is established through specific morphological, automated, and serological findings:

* **Peripheral Blood Smear:** The hallmark morphological finding is autoagglutination, which is the clumping of red blood cells into large, irregular groups. These red cell clumps may even be grossly visible to the naked eye. 
* **Evidence of Hemolysis:** A typical blood picture will show [[Definition and Classification of Anemia|anemia]] accompanied by reticulocytosis as the bone marrow compensates for the prematurely destroyed cells.
* **Direct Antiglobulin Test (DAT):** Also known as the Coombs test, it is characteristically positive in these patients, primarily identifying the bound complement.

### Summary of Diagnostic Laboratory Tests

| Laboratory Parameter | Typical Finding in Cold Antibody AIHA |
| :--- | :--- |
| **Peripheral Blood Smear** | Autoagglutination (large, irregular red cell clumps) |
| **Automated Cell Counter** | Factitious (false) macrocytosis due to the presence of cold agglutinins |
| **Reticulocyte Count** | Increased (reticulocytosis) |
| **Direct Antiglobulin Test** | Positive |
| **Specialized Testing** | Donath-Landsteiner test is positive specifically in paroxysmal cold hemoglobinuria |

### Mnemonic to Remember Pathogenesis
**MICE in the COLD**
* **M** - **M**acrocytosis (factitious finding on automated counters).
* **I** - **I**gM antibodies mediate the disease.
* **C** - **C**3b remains coated on the cell, acting as an opsonin.
* **E** - **E**xtravascular hemolysis via the mononuclear phagocytic system.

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
