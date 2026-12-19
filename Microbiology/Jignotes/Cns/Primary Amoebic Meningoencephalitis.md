---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 476
---

# Primary Amoebic Meningoencephalitis

### Etiology and Epidemiology
* **Causative Agent**: [[Naegleria fowleri]], a free-living amoeba commonly referred to as the "brain-eating amoeba".
* **Habitat**: Warm fresh water (ponds, lakes, rivers, hot springs), soil, and warm-water discharges of industrial plants or unchlorinated swimming pools.
* **Disease**: Causes Primary Amoebic Meningoencephalitis (PAM), an acute, fulminant, and rapidly fatal infection of the [[central nervous system]].

### Morphology
Naegleria fowleri exists in distinctive morphological forms:
1. **Amoeboid Trophozoite**: The invasive, motile, and infective form found in humans. It produces food cups (also known as amoebostome) to ingest host tissue.
2. **Flagellated Trophozoite**: A transient, bi-flagellated, non-feeding form typically found in water.
3. **Cyst**: The environmentally resistant form. *Crucially, cysts are never found in human brain tissue or [[cerebrospinal fluid]].*

> [!warning] Diagram Alert
> Morphology of Naegleria fowleri showing the transition between amoeboid trophozoite, flagellated trophozoite, and cyst stages

### Pathogenesis
* **Entry Route**: The amoeboid form invades the nasal mucosa when contaminated water is forced into the nasal cavity (e.g., during swimming or diving).
* **CNS Invasion**: The parasite penetrates the cribriform plate and travels along the olfactory nerve to reach the brain.
* **Mechanisms of Tissue Damage**:
  * **Direct Ingestion**: Engulfs brain tissue directly by producing an amoebostome into which cytopathic enzymes are liberated.
  * **Contact-Dependent Cytolysis**: Mediated by the release of hemolytic proteins, cytolysins, and phospholipase enzymes.
* **Pathology**: Causes significant [[Tissue Necrosis|necrosis]] and hemorrhages in the nasal mucosa and olfactory bulbs, leading to an acute suppurative [[Acute Bacterial Meningitis|meningoencephalitis]].

*Mnemonic to remember Pathogenesis and Features of Naegleria fowleri:*
**N-A-E-G-L-E-R-I-A**
**N** - **N**asal entry (via cribriform plate)
**A** - **A**moebostome (food cups used to ingest tissue)
**E** - **E**ating brain tissue
**G** - **G**lucose is low in CSF
**L** - **L**akes and hot springs (warm fresh water habitat)
**E** - **E**levated protein & PMNs in CSF
**R** - **R**apidly fatal
**I** - **I**nvasion of olfactory nerve
**A** - **A**mphotericin B is the drug of choice

### Clinical Features
Primary Amoebic Meningoencephalitis clinically mimics acute bacterial meningitis.
* **Onset**: Acute and fulminant.
* **Symptoms**: Severe headache, high fever, neck stiffness, nausea, vomiting, altered mental status, and seizures.
* **Progression**: Rapid deterioration to hemorrhagic and necrotic brain lesions, coma, and death within a few days if untreated.

### Laboratory Diagnosis

#### 1. Cerebrospinal Fluid (CSF) Analysis
Cerebrospinal fluid examination is the primary diagnostic step. The biochemical and cellular findings closely mimic bacterial meningitis.

| Parameter | Finding in PAM |
| :--- | :--- |
| **Appearance** | Thick, purulent, and occasionally hemorrhagic |
| **Cell Count** | Highly elevated polymorphonuclear cells (> 20,000/µl) |
| **Protein** | Markedly elevated |
| **Glucose** | Reduced |

#### 2. Microscopy
* **Wet Mount Preparation**: Direct examination of fresh cerebrospinal fluid under a cover slip. Demonstrates highly motile amoeboid trophozoites with progressive, directional movement.
  * *Note*: A counting chamber should not be used because the trophozoites mimic leucocytes and can be mistakenly counted as white blood cells.
* **Staining**: Hematoxylin and eosin stain or Trichrome stain can be used for brain biopsy specimens or CSF sediment to visualize the trophozoites. 

#### 3. Culture
* **Media**: Cultivated on non-nutrient agar plates.
* **Supplement**: Seeded with a bacterial supplement, typically [[Escherichia coli]], which serves as a food source to support the growth of the amoebae.

#### 4. Molecular Methods
* **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)**: Highly sensitive and specific. Targets specific 5.8s rRNA genes and internal transcribed spacer genes of Naegleria fowleri.

#### 5. Imaging Methods
* **[[Computed Tomographyscan|Computed Tomography]] (CT)** and **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI)**: Reveal obliteration of basal cisterns and diffuse enhancement around the midbrain, subarachnoid space, and over the cerebrum.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise laboratory diagnosis of PAM starting from CSF collection to PCR confirmation

### Treatment
While there is no universally guaranteed effective treatment due to the rapid progression of PAM, prompt aggressive combination therapy is required.
* **Drug of Choice**: **[[Amphotericin B]]** (demonstrates considerable anti-Naegleria effect and has been the cornerstone of therapy in surviving cases).
* **Adjunct Therapies**: Often combined with [[rifampicin]], [[azithromycin]], and antifungal agents like [[miconazole]] and [[voriconazole]].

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
