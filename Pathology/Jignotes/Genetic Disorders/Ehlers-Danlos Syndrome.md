---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 103
---


# Ehlers-Danlos Syndrome (EDS)

*Please note: While the core concepts of EDS (such as its relation to collagen defects, autosomal dominant inheritance of some variants, and the hypermobile subtype) are drawn from the provided sources, detailed classifications, specific gene mutations, and comprehensive clinical criteria have been supplemented with external medical knowledge to provide a complete exam-ready response. You may want to independently verify the external information.*

## Overview
Ehlers-Danlos Syndromes represent a clinically and genetically heterogeneous group of inherited connective tissue disorders. They are fundamentally characterized by defects in the synthesis, processing, or structure of [[Alveolar-Capillary Membrane|collagen]].

## Pathogenesis and Molecular Basis
The structural integrity and tensile strength of connective tissues heavily depend on normal collagen biosynthesis. The pathogenesis of EDS is linked to genetic mutations that disrupt various stages of this pathway:
- **Defective Collagen Synthesis:** Abnormalities can occur in the primary amino acid sequence, procollagen endopeptidase processing, hydroxylation, or cross-linking of collagen fibers.
- **Tissue-Specific Effects:** The specific structures affected by these defects—such as [[blood vessels]], skin, bone, and ligaments—are predictable based on the type of collagen that predominates in that particular tissue. 
- **Inheritance Patterns:** EDS is classified as a group of [[Mendelian disorders]]. While inheritance patterns vary among the subtypes, several common variants exhibit an [[autosomal dominant]] pattern.

## Clinical Classification and Features
Although there are multiple subtypes of EDS, they generally share a classic triad of clinical findings: **skin hyperextensibility**, **joint hypermobility**, and **tissue fragility**. 

### 1. Hypermobile Ehlers-Danlos syndrome (hEDS)
- **Epidemiology:** This is the most common form of EDS (formerly known as EDS Type III).
- **Clinical Presentation:** Characterized by profound joint hypermobility, frequent subluxations/dislocations, and chronic musculoskeletal pain. Skin features are typically milder than in the classic type.
- **Genetics:** The specific genetic mutation for most cases remains unknown, though it shows an autosomal dominant inheritance pattern.

### 2. Classic EDS (cEDS)
- **Clinical Presentation:** Patients exhibit highly elastic (stretchy), velvety skin, significant joint hypermobility, and easy bruising. Wound healing is poor, leading to widened, atrophic, "papyraceous" (cigarette-paper-like) scars.
- **Genetics:** Typically caused by mutations in the *COL5A1* or *COL5A2* genes, which encode for **Type V collagen**.

### 3. Vascular EDS (vEDS)
- **Clinical Presentation:** The most severe and life-threatening variant. It is characterized by severe fragility of blood vessels and organs. Patients are at high risk for spontaneous rupture of major arteries, the intestine, or the gravid uterus.
- **Genetics:** Caused by mutations in the *COL3A1* gene, affecting **Type III collagen** (a major component of blood vessels and hollow organs).

### 4. Kyphoscoliotic EDS (kEDS)
- **Clinical Presentation:** Features severe neonatal hypotonia, progressive scoliosis (starting at birth or early childhood), and ocular fragility (e.g., risk of scleral rupture).
- **Genetics:** Typically autosomal recessive. It is caused by a deficiency in *lysyl hydroxylase*, an enzyme essential for proper collagen cross-linking.

### 5. Arthrochalasia EDS (aEDS)
- **Clinical Presentation:** Presents with extreme joint hypermobility and congenital bilateral hip dislocation.
- **Genetics:** Associated with defective procollagen endopeptidase processing, preventing the proper cleavage of procollagen into mature collagen fibrils.

## Diagnosis
- **Clinical Evaluation:** Assessment of joint hypermobility (e.g., Beighton score), skin elasticity, and a thorough family history.
- **Genetic Testing:** In the era of [[next-generation sequencing]] (NGS), molecular diagnostics (using targeted gene panels or whole-exome sequencing) have become the gold standard to identify the specific mutations underlying the various EDS subtypes.
- **Biochemical Analysis:** Cultured skin fibroblasts can be used to evaluate abnormal collagen synthesis, such as assessing procollagen endopeptidase activity or abnormal electrophoretic mobility of collagen chains.

---
**Mnemonic for Ehlers-Danlos Syndrome**

**FLEX**:
- **F** – **F**ragile skin and vessels
- **L** – **L**axity of joints (hypermobility)
- **E** – **E**xtensible, elastic skin
- **X** – **X**-linking of collagen is defective (along with other processing steps)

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
