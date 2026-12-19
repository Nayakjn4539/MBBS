---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 462
---

### Pneumococcal Meningitis

**Etiological Agent**

- **Organism**: `Streptococcus pneumoniae (commonly referred to as `pneumococcus).
- **Morphology**: `Gram-positive cocci typically arranged in pairs (`diplococci), possessing a characteristic `lanceolate shape (or `flame shape).
- **Virulence Factors**: The most critical virulence determinant is the `polysaccharide capsule, which is highly antiphagocytic. Additional factors include `pneumolysin, autolysin, and `IgA1 protease.
- _Mnemonic_ for Capnophilic organisms (requiring 5-10% CO2 for optimal growth): **SHIN** -> **S**treptococcus pneumoniae, **H**aemophilus influenzae, **N**eisseria.

**Epidemiology and Risk Factors**
`Streptococcus pneumoniae` is the most common cause of `pyogenic meningitis in adults and children older than 2 months.

- **Predisposing Host Factors**:
  - `Alcoholism, [[Immunization during illness#Malnutrition|malnutrition]], and advanced age.
  - [[Splenectomy]] or functional `asplenia (e.g., [[sickle cell disease]]).
  - Antecedent viral respiratory infection (e.g., influenza), which impairs local respiratory defenses.
  - Contiguous suppurative infections such as [[otitis media]], `mastoiditis, or `sinusitis.
  - `Head trauma or neurosurgical defects allowing direct access to the [[central nervous system]] (`CNS`).

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of pneumococcal meningitis starting from nasopharyngeal colonization, leading to hematogenous spread or direct extension, and resulting in meningeal inflammation

**Pathogenesis**

- **Source**: Endogenous spread from a carrier's own [[nasopharynx]] or exogenous acquisition via `respiratory droplets.
- **Routes of CNS Invasion**:
  - _Hematogenous spread_ (most common): Dissemination through the `bloodstream (`bacteremia) into the `subarachnoid space.
  - _Direct extension_: Spread from a nearby infected focus (e.g., [[middle ear]] or [[paranasal sinuses]]).
- **Inflammatory Response**: Multiplication of encapsulated bacteria in the `meninges induces an acute [[Termination of Acute Inflammatory Response|inflammatory response]] characterized by a massive influx of `polymorphonuclear leukocytes, leading to `purulent exudate formation.

**Clinical Features**
Pneumococcal meningitis is a `medical emergency with a sudden, fulminant onset.

- **Classic Triad**: High-grade [[fever]], `neck stiffness (nuchal rigidity), and altered mental status (confusion, stupor, or coma).
- Other prominent symptoms include intense `headache, `vomiting, and `photophobia (intolerance to bright light).
- **Signs of Meningeal Irritation**:
  - Kernig's sign: Inability to completely straighten the leg when the hip is flexed at a 90-degree angle.
  - Brudzinski's sign: Severe neck stiffness causes the patient's hips and knees to involuntarily flex when the neck is flexed.

**Laboratory Diagnosis**
A [[lumbar puncture]] is urgently indicated to obtain [[cerebrospinal fluid]] (`Organization Of Nervous System) for analysis.

**CSF Analysis in Pyogenic Meningitis**
| Parameter | Normal Value | Finding in Pyogenic Meningitis |
| :--- | :--- | :--- |
| `CSF pressure | Normal | Highly elevated (50-150 mm H2O) |
| `Total leukocyte count | 0-5 cells/mm³ | Highly elevated (100 - 10,000 cells/mm³) |
| Predominant cell type | Lymphocytes | [[Leukocyte Classification#Neutrophils\|Neutrophils]] (`Polymorphonuclear leukocytes`) |
| Glucose level | 40-70 mg/dL | Markedly decreased (<40 mg/dL) |
| `Protein level | 15-45 mg/dL | Markedly increased (>45 mg/dL, often >250 mg/dL) |

**Microscopy and Antigen Detection**

- **Gram Stain**: Reveals `Gram-positive diplococci that are `lanceolate shaped. They are often surrounded by a clear halo (indicating the `capsule) and are observed intracellularly or extracellularly alongside numerous `pus cells.
- `Quellung reaction (Capsular swelling test): Positive when the sample is treated with type-specific antisera, causing the capsule to appear swollen and refractile.
- **Antigen Detection**: Latex agglutination test or `counterimmunoelectrophoresis ([[CIEP]]) can rapidly detect the capsular polysaccharide antigen in `CSF`, [[blood]], or `urine.

> [!warning] Diagram Alert
> Microscopic view of Gram-stained CSF showing numerous polymorphonuclear leukocytes and extracellular Gram-positive, lanceolate-shaped diplococci surrounded by clear halos

**Culture and Biochemical Identification**

- Requires enriched media such as `Blood agar or `Chocolate agar. Incubation is best at 37°C in an environment with 5-10% CO2.
- **Colony Morphology**: Colonies are initially small and dome-shaped. Upon prolonged incubation, central autolysis creates a characteristic draughtsman appearance (or carrom coin appearance).
- **Hemolysis**: Produces `alpha hemolysis (greenish discoloration) on blood agar aerobically.
- **Key Biochemical Tests**:
  - [[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]: Negative.
  - `Optochin sensitivity: Sensitive (produces a wide zone of inhibition ≥14 mm).
  - Bile solubility test: Positive (bacterial cells lyse in the presence of bile salts).
  - `Inulin fermentation: Positive.

**Molecular Methods**

- `Multiplex PCR targeting species-specific genes in `CSF` offers high sensitivity and simultaneous detection of other common meningitis agents.

**Treatment and Management**

- **Empiric Therapy**: Prompt initiation of [[Vancomycin]] plus a third-generation cephalosporin (e.g., [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] or `Cefotaxime).
- **Specific Therapy**: If the isolated strain is proven susceptible, Penicillin G or [[Ampicillin]] can be used.
- **Adjunctive Therapy**: Administration of [[Dexamethasone]] (a corticosteroid) shortly prior to or simultaneously with the first dose of antibiotics is highly recommended to diminish the intense `CNS inflammation.

**Prevention**

- `Pneumococcal conjugate vaccine ([[Childhood Immunization Programme|PCV]]): Recommended for routine administration in infants and children (contains capsular polysaccharides conjugated to a carrier protein, such as diphtheria toxoid).
- Pneumococcal polysaccharide vaccine (`PPV, e.g., 23-valent): Recommended for adults older than 60 years and individuals with predisposing pathologies (e.g., `sickle cell disease`, `asplenia`).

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
