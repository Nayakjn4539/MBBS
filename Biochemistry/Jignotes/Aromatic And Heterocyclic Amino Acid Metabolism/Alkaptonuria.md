---
status: pending
tags: []
  [
    Alkaptonuria,
    HomogentisateOxidase,
    PhenylalanineMetabolism,
    TyrosineMetabolism,
    Ochronosis,
    GarrodsTetrad,
    Nitisinone,
  ]
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 519
---

# Alkaptonuria

### Overview of Alkaptonuria

`Alkaptonuria is a rare [[Inborn errors of metabolism|inborn error of metabolism]] that affects the catabolism of the `aromatic amino acids [[phenylalanine]] and [[tyrosine]]. It holds significant historical importance as it was the first disease described by Sir Archibald Garrod as an "inborn error of metabolism" and is a classic member of Garrod's tetrad (along with albinism, pentosuria, and cystinuria).

- **Mode of Inheritance:** `Autosomal recessive trait.
- **Incidence:** Ranges from 1 in 25,000 to 2-5 per million live births depending on the population.

### Biochemical Defect and Pathogenesis

> [!warning] Diagram Alert
> Metabolic pathway showing the catabolism of phenylalanine and tyrosine, highlighting the blockade at homogentisate oxidase and the subsequent accumulation of homogentisic acid

The fundamental biochemical defect lies in the degradation pathway of `phenylalanine` and `tyrosine`.

- **Enzyme Deficiency:** There is a complete lack or severe deficiency of the enzyme homogentisate oxidase (also known as `homogentisate 1,2-dioxygenase), which is an iron metallo-protein.
- **Normal Pathway:** Under normal physiological conditions, this enzyme cleaves the benzene ring of `homogentisic acid (homogentisate) to form `4-maleylacetoacetate.
- **Consequence of Blockade:** Because of the enzyme deficiency, `homogentisic acid` accumulates heavily in the blood and body tissues and is excreted in large amounts in the urine.
- **Pigment Formation:** When exposed to oxygen, `homogentisic acid` spontaneously auto-oxidizes to benzoquinone acetate. This intermediate quickly polymerizes to form a black or brown melanin-like pigment known as `alkapton.

### Clinical Features

`Alkaptonuria` is a largely benign condition during early life and does not affect life expectancy or intelligence, but it leads to severe musculoskeletal morbidity in adulthood.

1.  **Urine Changes (Infancy & Childhood):**
    - The earliest sign, often noted in infancy, is that the urine turns dark or black upon standing or exposure to air, resulting in dark-stained diapers.
2.  **Ochronosis (Adulthood):**
    - By the third or fourth decade of life, patients develop `ochronosis, which is the deposition of the dark `alkapton`pigment in`connective tissues.
    - Visible bluish-black pigmentation appears in the [[sclera]], the cartilages of the nose, and the pinna of the ear.
3.  **Musculoskeletal Manifestations:**
    - The `alkapton` pigment strongly binds to [[Alveolar-Capillary Membrane|collagen]] in joint cavities and `intervertebral discs, leading to tissue damage.
    - This causes severe, early-onset [[arthritis]] (ochronotic arthritis), intense backache, and joint pain later in life.
4.  **Neurological Status:**
    - Unlike many other amino acid disorders (e.g., Phenylketonuria), there is strictly no [[Somatotropes|intellectual disability]] (mental retardation) associated with this disease.

### Laboratory Diagnosis

Diagnosing `alkaptonuria` relies heavily on urine analysis and detecting the reducing properties of the accumulated substrate.

| Diagnostic Test          | Finding in Alkaptonuria                                    | Biochemical Rationale                                                                                         |
| :----------------------- | :--------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------ |
| **Urine Standing Test**  | Turns black or dark brown progressively from the top layer | Spontaneous oxidation of `homogentisic acid`; accelerated by exposure to sunlight, oxygen, or alkalinization. |
| **Benedict's Test**      | Strongly Positive                                          | `Homogentisic acid` acts as a strong reducing agent.                                                          |
| **Ferric Chloride Test** | Positive (transient blue-green color)                      | Detects the presence of the aromatic ring in `homogentisic acid`.                                             |
| **Silver Nitrate Test**  | Positive (reduction of silver)                             | Caused by the strong reducing activity of the acid.                                                           |

- **Advanced Testing:** Gas Chromatography/Mass Spectrometry (GC/MS) provides a definitive diagnosis by detecting elevated `homogentisic acid`.
- **Radiological Findings:** X-rays may reveal a "bamboo spine" appearance or the vacuum phenomenon (air spaces in the intervertebral discs).

### Treatment and Management

While not life-threatening, `alkaptonuria` requires management to prevent severe arthritic complications.

- **Dietary Restriction:** A low-protein diet with minimal intake of `phenylalanine` and `tyrosine` (less than 500 mg/day) is recommended to decrease the production of `homogentisic acid`.
- **Substrate Reduction Therapy:** `Nitisinone (NTBC) is the primary pharmacological treatment. It acts upstream by inhibiting `4-hydroxyphenylpyruvate dioxygenase, preventing the synthesis and subsequent accumulation of `homogentisic acid`.
- **Vitamin Therapy:** Supplementation with high doses of Vitamin C ([[Vitamin C|ascorbic acid]]) has been historically employed as it acts as a powerful antioxidant, helping to reduce the oxidation and polymerization of homogentisate into `alkapton`.
- **Symptomatic Care:** Anti-inflammatory medications and eventual joint replacement surgeries may be necessary for `ochronotic arthritis in older patients.

> **Mnemonic for Alkaptonuria:**
> **H.O.M.O.**
> **H**omogentisate oxidase deficiency
> **O**chronosis (black pigment in cartilage/sclera)
> **M**usculoskeletal issues (severe arthritis)
> **O**xidation of urine turns it black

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
