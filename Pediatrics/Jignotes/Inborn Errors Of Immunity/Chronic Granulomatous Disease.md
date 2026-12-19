---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 480
---
# Chronic Granulomatous Disease (CGD)

**Pathogenesis and Genetics**
Chronic granulomatous disease (CGD) is an inborn error of immunity classified under congenital defects of phagocytes.
*   **Enzyme Defect**: The core pathology is a reduced activity or complete defect in the nicotinamide adenine dinucleotide phosphate oxidase (NADPH oxidase) enzyme complex.
*   **Functional Consequence**: This defect leads to an impaired respiratory burst, preventing the generation of superoxide radicals and other reactive oxygen species inside the phagolysosomes. Consequently, while neutrophils can phagocytose (ingest) pathogens normally, they are unable to execute intracellular bacterial killing.
*   **Inheritance Patterns**:
    *   **X-linked recessive**: The most common form, caused by mutations in the gene encoding the gp91-phox subunit.
    *   **[[Autosomal recessive]]**: Caused by mutations in the genes encoding the p47-phox, p67-phox, p22-phox, or p40-phox subunits.

**Clinical Features**
Children with CGD typically present in early infancy or early childhood with recurrent, life-threatening infections. They are highly susceptible to catalase-positive bacteria and specific fungi. 
*   **Common Pathogens**: [[Staphylococcus aureus]], Serratia spp., coliforms, and fungi such as Aspergillus spp..
*   **Organ System Involvement**:
    *   **Respiratory**: Persistent, smoldering [[pneumonia]] (especially fungal Aspergillus pneumonia).
    *   **Reticuloendothelial**: Prominent [[lymphadenitis]], [[Chronic Liver Disease|hepatosplenomegaly]], and the formation of granulomas in various organs.
    *   **Hepatic**: Multiple liver abscesses.
    *   **Musculoskeletal**: Infections Of Bone, frequently affecting the small bones of the hands and feet.
    *   **Skin**: Recurrent, deep staphylococcal skin infections and abscesses.

*Mnemonic to remember common CGD pathogens:*
**S. S. A.** – **S**taphylococcus, **S**erratia, **A**spergillus. (These catalase-positive bugs thrive because CGD neutrophils can't produce their own hydrogen peroxide to destroy them). 

**Diagnosis**
*   **Nitroblue tetrazolium dye reduction test (NBT)**: Used as an initial screening test. In normal neutrophils, the colorless dye is phagocytosed and reduced to a purple compound via the respiratory burst. In a patient with CGD, the neutrophils phagocytose the dye, but there is no color change because the respiratory burst is absent.
*   **Dihydrorhodamine assay (DHR)**: The confirmatory diagnostic test, which evaluates neutrophil oxidative burst function utilizing flow cytometry.
*   **Molecular testing/Genetic sequencing**: Used to identify the exact gene mutation (e.g., gp91-phox, p47-phox) and confirm the mode of inheritance.

> [!warning] Diagram Alert
> NADPH oxidase enzyme complex and the respiratory burst mechanism inside a phagocyte

**Management and Treatment**
*   **Antimicrobial Prophylaxis**: Continuous, long-term administration of prophylactic antibiotics (e.g., [[cotrimoxazole]]) and antifungal prophylaxis (e.g., [[itraconazole]]) is the cornerstone of preventing infections. 
*   **Immunomodulation**: Interferon-gamma therapy is highly useful in the treatment and management of life-threatening infections in these patients.
*   **Curative Therapies**:
    *   **[[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT)**: This is considered the definitive, curative treatment of choice for significant phagocytic defects like CGD.
    *   **[[Gene therapy and application of genetics in medicine|Gene therapy]]**: Has been used successfully in patients with the X-linked form of CGD.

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
