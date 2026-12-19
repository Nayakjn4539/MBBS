---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 575
---

# Sickle Cell Anemia

### Genetics and Molecular Basis

`Sickle cell anemia is a genetic hemoglobinopathy resulting from a structural abnormality in the `beta-globin chain of the hemoglobin molecule.

| Feature                     | Description                                                                         |
| :-------------------------- | :---------------------------------------------------------------------------------- |
| **Inheritance Pattern**     | Autosomal recessive                                                                 |
| **Type of Mutation**        | Point mutation (specifically a `transversion mutation and a `missense mutation) |
| **Genetic Alteration**      | Adenine is replaced by Thymine in DNA (GAG → GTG)                                   |
| **Amino Acid Substitution** | [[Glutamic acid]] is replaced by [[Valine]] at the 6th position                     |
| **Affected Chain**          | `Beta-globin chain`                                                                 |

### Pathophysiology of Sickling

The substitution of a polar `glutamic acid` residue with a nonpolar `valine` residue creates a hydrophobic "sticky patch" on the outer surface of the mutated `hemoglobin S (`HbS).

1. **Exposure of Receptors:** While the "sticky patch" is present on both oxygenated and deoxygenated `HbS`, a complementary receptor site for this patch is only exposed when the hemoglobin is in the deoxygenated (T or taut) state.
2. **Abnormal Polymerization:** In the deoxygenated state, deoxyhemoglobin S molecules bind to one another via these sticky patches, leading to abnormal `polymerization and the formation of long, insoluble twisted tubular fibers.
3. **Cellular Distortion:** These stiff fibers physically distort [[Red Cells|erythrocytes]] into a rigid, crescent, or sickle shape.
4. **Vascular Occlusion and Lysis:** The rigid, sickled `erythrocytes` lose their normal pliability, causing them to easily occlude small capillaries (vaso-occlusion) and leading to premature cellular destruction (`hemolytic anemia). In addition, the cell membranes undergo dehydration due to potassium leakage and calcium influx.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from point mutation to the formation of sickle shaped erythrocytes and resulting vaso occlusion

### Factors Exacerbating Sickling

Any condition that decreases the oxygen affinity of hemoglobin (shifting the oxygen dissociation curve to the right) increases the proportion of `HbS` in the deoxygenated state, thereby promoting sickling.

**Mnemonic:** Think of the conditions that make it **HARD** for the cells to stay round!

- **H**ypoxia (decreased pO2)
- **A**cidosis (decreased pH)
- **R**aised [[2,3-bisphosphoglycerate]] (2,3-BPG)
- **D**ehydration (increases intracellular concentration of `HbS`)

### Clinical Manifestations

#### [[Sickle Cell Disease]] (Homozygous - HbSS)

Patients inherit two mutant genes and present with a severe clinical phenotype. Infants usually do not show symptoms until sufficient [[Types of Hemoglobin|fetal hemoglobin]] (`HbF) has been replaced by `HbS` (around 6 months of age).

- **Vaso-occlusive Crises:** Lifelong episodes of severe pain due to microvascular infarction in various organs (e.g., bones, spleen, lungs).
- **Chronic Hemolysis:** Presents with `hemolytic anemia`, [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] (jaundice), and increased risk of pigment gallstones.
- **Infections:** Increased susceptibility to infections, notably [[Enteric Fever|Salmonella]] osteomyelitis and infections by encapsulated bacteria due to splenic dysfunction (autosplenectomy).
- **Other complications:** Acute chest syndrome, stroke, renal dysfunction, and bone changes (marrow hyperplasia).

#### `Sickle Cell Trait (Heterozygous - HbAS)

Patients inherit one normal `beta-globin gene and one mutant gene, meaning their `erythrocytes`contain both`HbA and `HbS`.

- Usually asymptomatic and have a normal lifespan.
- Sickling only occurs under extreme physiological stress (e.g., severe hypoxia or dehydration).
- **Heterozygote Advantage:** Individuals with the trait show an increased resistance to [[malaria]] caused by Plasmodium falciparum. Because sickled cells have a shorter lifespan, the parasite cannot successfully complete its life cycle within the `erythrocytes`.

### Laboratory Diagnosis

- **`Sickling test:** Microscopic examination of a blood smear treated with a reducing agent (e.g., sodium dithionite) accelerates deoxygenation and visually induces the sickle shape.
- **`Hemoglobin electrophoresis:** At an alkaline pH (8.6), `HbS` migrates more slowly toward the anode (positive electrode) than normal `HbA`. This happens because the replacement of the negatively charged `glutamic acid` with a neutral `valine` makes `HbS` less negatively charged overall.
- **Molecular/DNA testing:** Restriction fragment length polymorphism (`RFLP) using the [[MstII restriction enzyme]]. The point mutation abolishes one of the MstII recognition sites, yielding a longer restriction fragment (1.35 kb) compared to the normal `beta-globin gene` (1.15 kb) on a Southern blot.

> [!warning] Diagram Alert
> representation of hemoglobin electrophoresis patterns showing normal HbA versus the slower migrating HbS

### Treatment and Management

- **Supportive Care:** Adequate hydration, analgesics for pain crises, and aggressive antibiotic therapy for infections.
- **Blood Transfusions:** Intermittent transfusions with packed `erythrocytes` reduce the risk of stroke, though this carries a risk of iron overload (`hemosiderosis).
- **`Hydroxyurea:** This anti-tumor drug is highly beneficial as it induces the synthesis of `fetal hemoglobin` (`HbF`). `HbF` does not co-polymerize with `HbS`, thereby diluting the mutant hemoglobin and preventing the formation of rigid polymers.
- **Curative approaches:** `Bone marrow transplantation (hematopoietic stem cell transplantation) and emerging [[Recombinant DNA technology#Gene Therapy|gene therapy]] techniques.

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
