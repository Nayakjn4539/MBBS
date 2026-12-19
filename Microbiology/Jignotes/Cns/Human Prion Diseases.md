---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 475
---

# Human Prion Diseases

### Human Prion Diseases (Transmissible Spongiform Encephalopathies)

**Definition and Etiology**
`Human prion diseases are a group of fatal, neurodegenerative disorders caused by `prions, which are unconventional infectious agents composed entirely of misfolded proteins. They completely lack [[Nucleic Acids\|nucleic acid]] (no DNA or RNA). These diseases are pathologically characterized by `Transmissible Spongiform Encephalopathies ([[TSEs]]), presenting with a distinct lack of [[Termination of Acute Inflammatory Response|inflammatory response]] or `immune response.

#### Properties of Prions

- **Highly Resistant**: `Prions` are extremely resistant to standard [[Epilation Forceps#Sterilization|sterilization]] techniques, [[Radiation Carcinogenesis|ultraviolet light]], [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]], `autoclaving at 121°C, and typical chemical disinfectants (like `formaldehyde).
- **Non-immunogenic**: They do not elicit antibody production because they are aberrant variants of normal host proteins.
- **Long Incubation**: Extended [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] lasting from months to decades.

#### Pathogenesis and Molecular Mechanism

The central event in prion pathogenesis is the post-translational conformational change of the normal host protein into an infectious isoform.

| Feature                     | Cellular Prion Protein (`PrPc) | Scrapie Prion Protein (`PrPsc) |
| :-------------------------- | :--------------------------------- | :--------------------------------- |
| **Nature**                  | Normal physiological isoform       | Pathogenic infectious isoform      |
| **Secondary Structure**     | Rich in **alpha-helices**          | Rich in **beta-pleated sheets**    |
| **Solubility**              | Soluble                            | Insoluble (aggregates)             |
| **Protease Susceptibility** | Highly sensitive to `proteases     | Highly resistant to `proteases`    |
| **Location**                | Anchored to [[cell membrane]]      | Cytoplasmic vesicles, secreted     |

- **Mechanism**: The infectious `PrPsc` binds to normal `PrPc` on the neuronal cell membrane and induces its conformational change into more `PrPsc`.
- **Tissue Damage**: Accumulation of `PrPsc` forms amyloid plaques and intracellular fibrils inside `neurons. This leads to `vacuolation (spongiform changes), neuronal loss, and `astrocytic gliosis.

> [!warning] Diagram Alert
> flowchart showing the conversion of PrPc to PrPsc via direct protein-protein interaction, followed by neuronal accumulation and amyloid plaque formation

#### Classification of Human Prion Diseases

| Disease                                                | Etiology / Mode of Transmission                                                                                                                                                                                                                    | Key Clinical Notes                                                                                                           |
| :----------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------- |
| **[[Creutzfeldt-Jakob disease]] (`CJD)**               | **Sporadic**: Most common (somatic mutation/spontaneous conversion).<br>**Familial**: Germline mutation in PRNP gene.<br>**Iatrogenic**: `Corneal transplants, [[dura mater grafts]], `pituitary growth hormone, contaminated `EEG electrodes. | Usually affects adults aged 50–75 years. Rapidly progressive [[Vascular Dementia\|dementia]] leading to death within a year. |
| **Variant Creutzfeldt-Jakob disease (`vCJD)**      | Acquired via ingestion of beef contaminated with Bovine Spongiform Encephalopathy (`BSE or Mad cow disease).                                                                                                                               | Affects unusually young patients. Prominent psychiatric/behavioral symptoms early on.                                        |
| **`Kuru**                                              | Exposure to diseased `brain tissue through ritualistic cannibalism in New Guinea tribes.                                                                                                                                                           | Shivering, tremors, ataxia. Disease is nearly eradicated due to cessation of cannibalism.                                    |
| **Gerstmann-Sträussler-Scheinker syndrome (`GSS)** | Familial (Autosomal dominant mutation in `PRNP gene`).                                                                                                                                                                                             | Slowly progressive [[cerebellar ataxia]] and delayed `dementia`.                                                             |
| **Fatal Familial Insomnia (`FFI)**                 | Familial (Autosomal dominant mutation in `PRNP gene`).                                                                                                                                                                                             | Intractable `insomnia, dysautonomia, and cognitive decline.                                                                  |

_Mnemonic for Iatrogenic CJD transmission sources_: **CDE** - **C**orneal grafts, **D**ura mater/Derived Growth Hormone, **E**EG electrodes.

#### Clinical Manifestations

Regardless of the specific type, prion diseases typically present with a common clinical triad:

1.  **Progressive mental deterioration** (rapidly advancing `dementia`).
2.  **[[Myoclonus]]** (sudden, involuntary muscle jerks).
3.  **Motor/Cerebellar abnormalities** (ataxia, tremors, visual disturbances).

#### Laboratory Diagnosis

Because prions do not elicit an immune response, serology (antibody detection) is entirely useless.

- **Brain Biopsy / Autopsy (Gold Standard)**:
  - Light microscopy reveals spongiform degeneration, neuronal loss, and `astrocytic gliosis`.
  - _Hallmark_: Complete absence of `inflammatory cells or immune infiltrates.
- **[[Cerebrospinal Fluid]] (`Organization Of Nervous System) Analysis**:
  - Demonstrates elevated **`14-3-3 protein** (a marker of rapid neuronal destruction).
  - **[[Enzyme-Linked Immunosorbent Assay|ELISA]]**: Used to detect `Tau protein and specific `PrPsc`.
- **[[Electroencephalogram]] (`EEG)**:
  - Typically shows **high-voltage, triphasic sharp discharges** occurring on a slow background (highly suggestive of sporadic `CJD`).
- **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (Magnetic Resonance Imaging)**:
  - Shows **`cortical ribboning** (hyperintensity in the cerebral cortex) and hyperintensities in the [[basal ganglia]].
- **Genetic Testing**:
  - Sequencing of the **`PRNP gene`** (chromosome 20) is done to identify mutations for familial forms (`FFI`, `GSS`, familial `CJD`).

#### Treatment and Decontamination

- **Treatment**: There is no specific antiviral or cure available. The disease is 100% fatal. Management is strictly supportive and palliative.
- **Decontamination Protocol**: Because `prions` resist standard hospital sterilization, specialized protocols must be applied to surgical instruments:
  - Immerse instruments in **1N Sodium hydroxide (`NaOH)** or 5% `Sodium hypochlorite for 1 hour.
  - Followed by **`autoclaving`** at a higher temperature and pressure: **134°C for 1 hour** (standard is 121°C for 15-20 mins).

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
