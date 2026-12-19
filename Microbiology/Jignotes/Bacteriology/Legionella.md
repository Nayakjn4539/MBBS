---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 167
---

# Legionella

### Morphology and Staining

- **Shape & Size**: `Legionella species are fastidious, pleomorphic [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]]. In nature, they appear as relatively slender rods, whereas in clinical material, they appear coccobacillary in shape.
- **Motility**: Actively motile via polar or subpolar [[flagella]] (monotrichous).
- **Capsule & Spores**: They are non-sporing and unencapsulated.
- **Intracellular nature**: They are `facultative intracellular parasites that survive and multiply within host [[macrophages]].
- **Staining**: They stain very poorly with standard Gram stains. Thus, they are best visualized using the silver impregnation method or Gimenez stain. Note that _`Legionella micdadei_ is uniquely, weakly acid-fast when decolorized with 0.25–0.5% sulfuric acid in the modified `Ziehl-Neelsen technique.

### Culture Characteristics

- **Growth Requirements**: _Legionella_ species are strict aerobes and are highly fastidious. They have a specific nutritional requirement for `L-cysteine, iron, and alpha-ketoglutarate.
- **Media**: The gold standard selective medium is `Buffered charcoal yeast extract agar (`BCYE agar) maintained at a pH of 6.8–6.9.
- **Colony Appearance**: After incubation at 35–37°C in 5% CO₂ for 3 to 5 days (sometimes up to 10 days), they form round colonies with an entire edge. They are glistening, convex, green or pink iridescent, and exhibit a speckled opalescence resembling a "ground glass" appearance.

> [!warning] Diagram Alert
> Microscopic view of Legionella pneumophila appearing as red-stained rods inside the cytoplasm of macrophages using Gimenez stain, alongside a culture plate showing ground-glass colonies on BCYE agar.

### Biochemical Reactions

- [[Catalase]] positive.
- `Oxidase variable.
- Positive for the hydrolysis of gelatin and starch.
- **Hippurate hydrolysis test**: Positive uniquely for _[[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]]_, helping differentiate it from other species.

### Epidemiology and Habitat

- **Natural Reservoir**: Ubiquitous in aquatic environments; found in soil, water, and parasitizing environmental `protozoa and `amebae.
- **Artificial Habitats**: Capable of colonizing cooling towers, `humidifiers, [[air-conditioning systems]], and `water distribution systems. They are notably chlorine-tolerant and can survive standard water treatment procedures.
- **Transmission**: Infection occurs via inhalation of infectious `aerosols generated from contaminated water sources. There is **no** person-to-person transmission.

### Pathogenesis

Following inhalation, _Legionella_ attaches to the respiratory epithelium and is engulfed by alveolar `macrophages`. As a `facultative intracellular parasite, it avoids intracellular destruction by inhibiting `phagosome-lysosome fusion. It multiplies freely within the host's cellular cytoplasm until the host cell eventually dies and ruptures, releasing the bacteria to infect neighboring cells. The state of the host's [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] dictates the severity of the infection.

### Clinical Manifestations

_Legionella pneumophila_ (mainly serogroup 1) accounts for 85–90% of human diseases. It causes two distinctly different clinical syndromes:

| Feature                   | Legionnaires' disease                                                                                                       | `Pontiac fever                             |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------ | :----------------------------------------- |
| **Nature of illness**     | Severe, atypical `lobar pneumonia                                                                                               | Mild `influenza-like illness               |
| **Incubation period**     | 2 to 10 days                                                                                                                    | Shorter (usually < 2 days)                 |
| **Patient profile**       | Immunocompromised, advanced age, smokers, chronic lung disease                                                                  | Otherwise healthy individuals              |
| **Pneumonia**             | Present (multisystem involvement)                                                                                               | Absent                                     |
| **Symptoms**              | High fever, nonproductive cough, `watery diarrhea, nausea, vomiting, and neurologic symptoms (confusion/altered mental status). | Fever, chills, malaise, myalgia, headache. |
| **Mortality / Prognosis** | High mortality (5–30%) if untreated                                                                                             | Excellent; self-limiting within 1 week     |

_Note: Rare extrapulmonary manifestations can occur due to blood-borne dissemination, leading to conditions like [[myocarditis]], [[pericarditis]], and `prosthetic valve endocarditis._

### Laboratory Diagnosis

- **Specimen Collection**: `Sputum, `bronchial aspirate, bronchoalveolar lavage fluid, [[pleural fluid]], or lung biopsy.
- **Direct Microscopy**: Gram stain reveals numerous [[Leukocyte Classification#Neutrophils|neutrophils]] but rarely any bacteria. Direct immunofluorescence test (DIF) using specific labeled monoclonal or polyclonal antibodies is more specific.
- **Antigen Detection**: The urinary antigen test using `enzyme immunoassay is highly valuable. It delivers rapid results (within hours) and remains positive even after the initiation of antibiotic therapy. _Note: It primarily detects only L. pneumophila serogroup 1._
- **Culture**: Isolation on `BCYE agar` provides definitive diagnosis (100% specific).
- **Molecular Methods**: [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) to detect specific microbial DNA/RNA provides high sensitivity and speed.
- **Serology**: An indirect immunofluorescence assay demonstrating a fourfold rise in antibody titer between acute and convalescent sera confirms the diagnosis retrospectively.

### Treatment & Prevention

- **Treatment for Legionnaires' Disease**: The drugs of choice are `Macrolides (e.g., [[azithromycin]], [[erythromycin]]) or [[Fluroquinolones|Fluoroquinolones]] (e.g., [[levofloxacin]], [[ciprofloxacin]]). [[Rifampin]] is also highly effective but usually used in combination.
- **Treatment for Pontiac Fever**: Managed symptomatically without the need for antibiotics.
- **Prevention**: Routine environmental cultures of hospital water supplies. Eradication of the organism from aquatic reservoirs requires superheating (above 60°C) and flushing, commercial `copper and silver ionization systems, or robust `hyperchlorination. No vaccine is available.

---

**Mnemonic for Legionella features: "LEGION"**
**L** – **L**-cysteine required for culture on BCYE agar
**E** – **E**rythromycin/Macrolides are the drugs of choice
**G** – **G**ram stain is poor; **G**round-glass colonies; **G**imenez stain used
**I** – **I**ntracellular parasite (macrophages); **I**nhalation of aerosols
**O** – **O**ld men (advanced age risk factor); **O**utbreaks from cooling towers/water systems
**N** – **N**eurologic symptoms & **N**onproductive cough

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
