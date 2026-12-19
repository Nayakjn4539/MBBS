---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 201
---

# Parvoviridae

### Classification and Morphology

Members of the family Parvoviridae are recognized for having relatively simple structures and genome organizations. The most clinically significant human pathogen in this family is [[Parvovirus infection|Parvovirus B19]].

*   **Viral Genome:** Contains a single-stranded, linear [[DNA]] (ssDNA) genome. 
*   **Structure:** They are non-enveloped (naked) viruses.
*   **Symmetry:** Features an icosahedral nucleocapsid measuring approximately 11-26 nm in diameter. 

### Pathogenesis and Replication 

*   **Transmission:** Infection is primarily transmitted person-to-person via the respiratory route (through respiratory droplets). 
*   **Cell Tropism:** The virus exhibits great tissue specificity, primarily targeting red blood cells and [[Iron|erythroid precursor cells]].
*   **Replication Cycle:**
    *   Parvovirus B19 is an autonomous virus but strictly requires a host cell that is actively progressing through the mitotic cycle (i.e., in progress of [[DNA Replication|DNA synthesis]]). Damage is thus limited primarily to these mitotically active tissues.
    *   Following attachment and penetration into the host cell, the virus enters the [[nucleus]].
    *   Because the genome is single-stranded, it must first be converted into a double-stranded DNA molecule by a cellular DNA polymerase before viral mRNA transcription or the production of additional single-stranded viral DNA genomes can begin.
    *   Alternative RNA splicing and posttranslational processing produce two or three capsid proteins and two nonstructural regulatory proteins.
*   **Disease Progression:** A high-titered viremia follows about one week after the initial infection, during which the virus is heavily shed in throat secretions. The viremia is eventually suppressed by a rapid, specific antibody response.

> [!warning] Diagram Alert
> Schematic representation of the Parvovirus B19 replication cycle inside the nucleus of a mitotically active erythroid precursor cell

### Clinical Manifestations of Parvovirus B19

The clinical presentation of Parvovirus B19 infection varies significantly depending on the age and immune/hematologic status of the host. 

**Mnemonic to remember Parvovirus B19 manifestations:** **"5 As"**
*   **A**plastic crisis (in sickle cell patients)
*   **A**rthralgia (in adults)
*   **A**plasia of RBCs (pure red cell aplasia in immunocompromised)
*   **A**ppearance of "Slapped cheek" (Erythema infectiosum/5th disease)
*   **A**bortion / Hydrops fetalis (in congenital infections)

| Patient Population | Clinical Disease | Characteristic Features |
| :--- | :--- | :--- |
| **Children** | [[Erythema infectiosum]] (also known as Fifth disease) | Generalized rash classically presenting with a "**Slapped cheek appearance**". The rash is a result of virion/antibody immune complex formation. |
| **Adults** | Arthralgia | Joint pain without the classic rash seen in children. |
| **Patients with chronic hemolytic anemias** (e.g., [[Sickle cell anemia]]) | Transient aplastic crisis | Sudden, severe drop in [[Red Cells\|erythrocytes]] due to the virus killing off erythrocyte precursors in the bone marrow. |
| **Immunocompromised patients** | [[Pure red cell aplasia]] | Chronic failure to produce red blood cells, leading to severe, persistent [[Definition and Classification of Anemia\|anemia]]. |
| **Fetuses** (Congenital infection) | Non-immune Hydrops fetalis | Severe fetal edema that can lead to fetal demise; results from transplacental transmission of the virus. |

### Laboratory Diagnosis and Treatment

*   **Serology:** Diagnosis is primarily established using an Ab ELISA to detect specific [[Antibody]] against Parvovirus B19 in the patient's serum. 
*   **Treatment:** There are no specific antiviral agents currently available for the treatment of Parvoviridae infections. Management relies on supportive care depending on the specific clinical manifestation (e.g., blood transfusions for transient aplastic crisis).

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
