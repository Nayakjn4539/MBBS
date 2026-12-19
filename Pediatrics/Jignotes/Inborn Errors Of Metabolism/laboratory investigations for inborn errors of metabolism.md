---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Metabolism
up: 458
---

# laboratory investigations for inborn errors of metabolism

### Basic Metabolic Screening (First-Line Investigations)
The initial evaluation of a sick child with a suspected [[Inborn errors of metabolism|inborn error of metabolism]] involves a basic metabolic screen. A useful mnemonic for this is **GELAAK**:
*   **G**lucose: Blood glucose to rule out [[Hypoglycemia in neonate|hypoglycemia]]
*   **E**lectrolytes: Serum [[Normal maintenance fluid and electrolyte requirements|electrolytes]] to calculate the [[anion gap]]
*   **L**actate: Arterial lactate (High levels in the absence of shock or hypoxemia suggest mitochondrial disorders, [[organic acidemias]], glycogen storage disorder type 1, or fatty acid oxidation defects)
*   **A**cid-base status: [[Etiology and management of respiratory acidosis|Arterial blood gas]] (ABG) analysis to check pH, PCO2, and bicarbonate for [[metabolic acidosis]] or [[respiratory alkalosis]]
*   **A**mmonia: Plasma ammonia (Elevated in urea cycle defects, organic acidemias, and fatty acid oxidation defects)
*   **K**etones: Blood and urine ketones (e.g., 3-hydroxybutyrate)

### Urine Metabolic Screen
*   **Urine pH**
*   **Reducing substances**: Detected by Benedict's test (Positive for non-glucose sugars like galactose or fructose, suggesting [[galactosemia]] or [[hereditary fructose intolerance]]).
*   **Ferric chloride test**: Yields a green color in the presence of phenylpyruvic acid, indicating [[Phenylketonuria|phenylketonuria]] (PKU).
*   **Dinitrophenylhydrazine test (DNPH)**: Detects keto-acids, forming a yellow-white precipitate in [[Organic Aciduria#Organic Acidurias|organic acidurias]] and [[maple syrup urine disease]] (MSUD).
*   **Nitroprusside test**: Used to screen for [[Homocystinurias|homocystinuria]].
*   **Sulfitest**: Checks for sulphites in urine.

### Other Routine Laboratory Tests
*   **Complete blood count (CBC) and peripheral smear**: 
    *   [[Definition and Classification of Anemia|Anemia]] and [[Drug Induced Thrombocytopenia\|thrombocytopenia]] may be seen in [[Gaucher disease]].
    *   Pancytopenia can occur in propionic acidemia and methylmalonic acidemia.
    *   Vacuolated lymphocytes may be found in neuronal ceroid lipofuscinosis, fucosidosis, and sialidosis.
    *   Acanthocytosis is seen in [[abetalipoproteinemia]].
*   **[[Liver function tests]] (LFT) and [[renal function tests]] (RFT)**: Deranged in urea cycle defects, peroxisomal disorders, and [[lysosomal storage disorders]]. Proximal tubular dysfunction with metabolic acidosis is seen in galactosemia, cystinosis, and Wilson disease.
*   **[[Creatine kinase|Creatine phosphokinase]] (CPK)**: Elevated in muscle disorders, [[glycogen storage disorders]], and fatty acid oxidation defects.
*   **Plasma uric acid**: Elevated in glycogen storage disease type 1 and low in sulfite oxidase deficiency.
*   **[[Lipid Metabolism And Transport|Lipid profile]]**: Deranged in glycogen storage disorders and lipid storage disorders (e.g., [[Niemann-Pick disease]]).
*   **Plasma copper and serum iron**: Copper is low in Wilson disease and [[Copper|Menkes disease]]; iron is high in [[hemochromatosis]].

### Special Diagnostic Tests
These tests detect specific abnormal metabolites in body fluids:
*   **Tandem mass spectrometry (TMS) / LC-MS/MS**: Uses a dried blood spot for acylcarnitine analysis to rapidly diagnose fatty acid oxidation defects and organic acidemias.
*   **Gas chromatography-mass spectrometry (GC-MS)**: Analyzes urine organic acids for diagnosing organic acidemias, fatty acid oxidation defects, and mitochondrial disorders.
*   **Ultrahigh performance liquid chromatography (U/HPLC)**: Performs quantitative amino acid analysis on plasma or [[cerebrospinal fluid]] (CSF) for disorders like phenylketonuria and maple syrup urine disease.
*   **Very long chain fatty acid (VLCFA) analysis**: Essential for diagnosing peroxisomal disorders.
*   **Transferrin isoforms pattern**: Used for identifying congenital disorders of glycosylation.
*   **Plasma chitotriosidase**: A biomarker used for screening and monitoring Gaucher disease and Niemann-Pick disease.
*   **Urine mucopolysaccharide screen and oligosaccharide screen**: Helps identify [[mucopolysaccharidoses]] and oligosaccharidoses.
*   **Specific enzyme assays**: Definitive diagnosis requires measuring enzyme activity in [[Functions of Blood|leukocytes]], plasma, skin fibroblasts, or a [[liver biopsy]].

### Molecular and Genetic Testing
While biochemical tests provide rapid answers, genetic confirmation is increasingly required for definitive diagnosis and prenatal counseling:
*   **Sanger sequencing**: Useful for identifying known hotspot mutations in a single gene.

### Biochemical Autopsy (Post-Mortem Evaluation)
If a critically sick child dies before a diagnosis is established, a biochemical autopsy is crucial for genetic counseling and future pregnancies. Samples must be collected within 1-2 hours of death:
| Sample Type | Storage Condition | Test Evaluated |
| :--- | :--- | :--- |
| **[[Plasma]]** | Frozen at -20°C in heparin | [[Amino acids]] |
| **Whole blood** | EDTA blood (refrigerated, not frozen); Dried blood spots | DNA extraction, Acylcarnitines |
| **Urine** | Frozen at -20°C in plain sterile tubes | Amino acids, Organic acids |
| **Cerebrospinal fluid** | Frozen at -70°C | Neurotransmitters, Amino acids |
| **Skin biopsy** | Kept in culture medium at 37°C (do not freeze) | Enzyme assays, DNA extraction |
| **Liver biopsy/Muscle biopsy/Kidney biopsy** | Immediately frozen in liquid nitrogen | Enzyme assays, DNA extraction |

> [!warning] Diagram Alert
> Algorithm for suspected metabolic disorder based on initial laboratory investigations like ammonia, pH, and ketones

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
