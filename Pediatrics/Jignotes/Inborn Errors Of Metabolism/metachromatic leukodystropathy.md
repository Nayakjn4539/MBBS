---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 467
---

# metachromatic leukodystropathy

### Metachromatic Leukodystrophy (MLD)

**Overview**
[[Metachromatic leukodystrophy]] (MLD) is an autosomal recessive disorder and a type of lysosomal storage disease belonging to the group of lipidoses (disorders of [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]]). It is classified as a white matter disease or leukodystrophy that is characterized by the widespread demyelination of the [[central nervous system]] and [[peripheral nervous system]].

---

### Etiology and Pathogenesis

*   **Enzyme Deficiency:** MLD is caused by the deficiency of the lysosomal enzyme arylsulfatase A.
*   **Substrate Accumulation:** The enzymatic defect leads to the toxic accumulation of cerebroside sulfate (also known as sulfated glycosphingolipids or [[sulfatides]]).
*   **Sites of Accumulation:** These sphingolipids accumulate predominantly in the white matter of the brain, peripheral nerves, [[dentate nucleus]], [[basal ganglia]], and other visceral organs such as the kidneys.
*   **Pathological Consequence:** The accumulation results in widespread demyelination with concurrent neuronal loss and axonal loss.
*   **Histopathology:** The accumulated sulfatides stain metachromatically with basic polychrome dyesâ€”appearing purple against a brown backgroundâ€”giving the disease its name.

> [!warning] Diagram Alert
> Flowchart demonstrating the sphingolipid degradation pathway, specifically showing the blockage at the conversion of sulfatides to galactocerebroside due to missing arylsulfatase A enzyme.

---

### Clinical Classification and Manifestations

The clinical presentation is categorized primarily by the age of onset. The disease is characterized by a progressive psychomotor regression. 

**1. Late Infantile Form**
*   This is the most common clinical type. 
*   **Onset:** Typically presents in the second year of life (1-2 years of age).
*   **Early Manifestations:** 
    *   Disturbances of gait and incoordination (ataxia).
    *   Progressive mental deterioration and loss of cognitive abilities.
    *   Motor difficulties and tone abnormalities.

**2. Juvenile and Adult Forms**
*   Onset occurs later in childhood or adulthood.
*   May present initially with decline in school performance, behavioral changes, or psychiatric symptoms before motor deficits become apparent.

**Neurological Signs (Across Forms):**
*   **Reflexes:** A mix of upper and lower motor neuron signs. The knee jerk is typically brisk (due to long tract involvement), but the ankle reflex and plantar response may be absent because of the concurrent [[Inherited Peripheral Neuropathy|peripheral neuropathy]].
*   **Other features:** Spasticity, [[optic atrophy]], and [[seizures]] (though seizures are generally less common or occur later compared to gray matter diseases).

| **Feature** | **Characteristics in MLD (White Matter Disease)** |
| :--- | :--- |
| **Age of Onset** | Usually late infantile (1-2 years) to childhood |
| **Cognitive Decline** | May decline later in the course compared to gray matter diseases |
| **Reflexes** | Brisk (long tract signs) or Absent (due to neuropathy) |
| **Ocular signs** | Optic atrophy is possible; absent retinal degeneration or cherry-red spot |
| **Nerve Conduction** | Slowed nerve conduction velocity (early demyelination) |

---

### Diagnosis

The diagnosis is highly suspected in a child presenting with isolated psychomotor regression, gait disturbances, and mixed upper/lower motor neuron signs. 

*   **Enzyme Assay:** The gold standard for confirmation is the demonstration of deficient arylsulfatase A enzyme activity in [[Functions of Blood\|white blood cells]] ([[Functions of Blood|leukocytes]]) or cultured skin fibroblasts.
*   **Neuroimaging:** MRI brain reveals characteristic white matter changes (demyelination/dysmyelination).
*   **Electrophysiology:** Electromyography (EMG) and nerve conduction studies show slowed nerve conduction velocity reflective of peripheral neuropathy.

---

### Treatment and Management

Currently, there is no universally effective or standard curative treatment, but rapid advancements are ongoing.

*   **Supportive Care:** Multidisciplinary management focusing on symptom control, physiotherapy for spasticity, and nutritional support.
*   **Transplantation:** Unrelated donor umbilical cord blood transplantation has been attempted in some pediatric patients to delay disease progression.
*   **Enzyme Replacement Therapy (ERT):** Clinical trials utilizing recombinant arylsulfatase A enzyme are ongoing.
*   **Gene Therapy:** Recent reports show promising results using autologous stem cell [[Recombinant DNA technology#Gene Therapy|gene therapy]] (e.g., Libmeldy / atidarsagene autotemcel), which aims to correct the genetic defect in the patient's own hematopoietic stem cells.

---
### Mnemonic
**MLD**
*   **M**otor and **M**ental regression
*   **L**ate infantile onset is most common
*   **D**eficiency of Arylsulfatase A / **D**emyelination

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
