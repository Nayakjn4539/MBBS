---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 109
---

# Mucopolysaccharidoses

### Overview of Mucopolysaccharidoses

Mucopolysaccharidoses (MPS) are a group of rare, inherited [[lysosomal storage diseases]] characterized by the accumulation of [[mucopolysaccharides]] (also known as [[glycosaminoglycans]] or GAGs) due to specific lysosomal enzyme deficiencies. 

Normally, glycosaminoglycans form a significant portion of the ground substance synthesized by connective tissue fibroblasts, and a fraction of these are routinely degraded within the [[lysosomes]]. When the specific degradative enzymes are lacking, these complex carbohydrates accumulate in various tissues, leading to progressive multisystem organ damage.

> [!warning] Diagram Alert
> Flowchart illustrating the normal catabolism of glycosaminoglycans versus the metabolic block in Mucopolysaccharidoses, leading to lysosomal engorgement and cellular dysfunction

### Etiopathogenesis and Inheritance

*   **Enzyme Deficiencies:** The diseases result from a lack of specific enzymes required for the sequential breakdown of glycosaminoglycans.
*   **Accumulating Metabolites:** The major uncleaved substrates that accumulate in lysosomes include [[dermatan sulfate]], heparan sulfate, [[keratan sulfate]], and [[chondroitin sulfate]].
*   **Inheritance Pattern:** All variants of mucopolysaccharidoses are inherited as an autosomal recessive trait, with the notable exception of [[Lysosomal storage disorders|Hunter syndrome]] (MPS II), which is an X-linked recessive disease.

### General Morphological and Clinical Features

The accumulated mucopolysaccharides are found in mononuclear phagocytes, [[Mechanisms maintining Fluidity of Blood|endothelial cells]], intimal smooth muscle cells, and [[Scleroderma|fibroblasts]] throughout the body. This widespread deposition produces characteristic clinical and morphological findings across several clinical variants (MPS I to MPS VII):

*   **Facies:** Patients typically present with coarse facial features (historically referred to as gargoylism).
*   **Organomegaly:** Massive [[Chronic Liver Disease|hepatosplenomegaly]] occurs due to the accumulation of metabolites in the macrophages of the liver and spleen.
*   **Ocular Findings:** Corneal clouding is a prominent feature in most variants, leading to impaired vision.
*   **Skeletal and Joint Manifestations:** Accumulation in connective tissues leads to skeletal deformities and prominent joint stiffness.
*   **Neurological:** Severe [[Somatotropes|intellectual disability]] and mental retardation are common due to central nervous system involvement.
*   **Cardiovascular:** Subendothelial arterial deposits commonly affect the coronary arteries, resulting in severe coronary disease and myocardial ischemia. Myocardial infarction and cardiac decompensation are significant causes of death.
*   **Hematological:** The peripheral blood smear often reveals distinct vacuoles in [[Functions of Blood|leukocytes]].

### Major Clinical Syndromes

The two most well-recognized and frequently tested syndromes within this category are Hurler syndrome and Hunter syndrome.

#### Hurler Syndrome (MPS I)
*   **Enzyme Deficiency:** alpha-L-iduronidase.
*   **Accumulating Metabolites:** Dermatan sulfate and heparan sulfate.
*   **Inheritance:** [[Autosomal recessive]].
*   **Clinical Presentation:** This is the most severe form. Affected children appear normal at birth but develop severe mental retardation, coarse facial features, and massive hepatosplenomegaly by age 1 to 2. It characteristically features corneal clouding and a high incidence of coronary artery disease.

#### Hunter Syndrome (MPS II)
*   **Enzyme Deficiency:** L-iduronate sulfatase.
*   **Accumulating Metabolites:** Dermatan sulfate and heparan sulfate.
*   **Inheritance:** X-linked recessive. 
*   **Clinical Presentation:** Generally exhibits a milder clinical course compared to Hurler syndrome. The crucial distinguishing clinical feature is the **absence of corneal clouding**.

> **Mnemonic to remember Hunter syndrome:** 
> *"The **Hunter** needs to see clearly to aim (No **corneal clouding**), and he shoots with an **X-bow** (**X-linked recessive**)."*

### Comparison of Hurler and Hunter Syndromes

| Feature | Hurler syndrome (MPS I) | Hunter syndrome (MPS II) |
| :--- | :--- | :--- |
| **Deficient Enzyme** | alpha-L-iduronidase | L-iduronate sulfatase |
| **Inheritance** | Autosomal recessive | X-linked recessive |
| **Accumulated Metabolites** | Dermatan sulfate, Heparan sulfate | Dermatan sulfate, Heparan sulfate |
| **Corneal Clouding** | Present | Absent |
| **Clinical Course** | Severe, rapidly progressive | Milder course |

> [!warning] Diagram Alert
> Side-by-side comparative illustration or clinical photograph of a patient with Hurler syndrome (showing corneal clouding) versus Hunter syndrome (showing clear corneas), highlighting key phenotypic differences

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
