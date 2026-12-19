---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 165
---

# Helicobacter Pylori

### Morphology and General Characteristics

- **Morphology**: `Helicobacter pylori is a curved, spiral, or seagull-shaped [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]].
- **Motility**: It exhibits rapid, corkscrew motility driven by 4 to 8 `unipolar flagella.
- **Oxygen Requirement**: It is `microaerophilic (requires 5% O2, 10% CO2, and 85% N2 for optimal growth).
- **Biochemical Reactions**: Strongly urease positive (differentiates it from _Campylobacter_), `oxidase positive, and `catalase positive.

### Pathogenesis and Virulence Factors

`Helicobacter pylori` is uniquely adapted to colonize the harsh, acidic environment of the stomach (infecting roughly 50% of the world's population). Transmission occurs primarily via the person-to-person route.

- **Motility**: The `unipolar flagella` allow the bacteria to swim through and penetrate the highly viscous `gastric mucus layer.
- **Acid-resistance**:
  - **Urease enzyme**: Produces abundant [[ammonia]] by splitting urea, which effectively buffers and neutralizes `gastric acid in the microenvironment surrounding the bacteria.
  - **Ure-I protein**: Regulates the passage of urea across the bacterial cell membrane.
- **Adhesins**: Blood group antigen-binding adhesion binds directly to the Lewis blood group antigen expressed on gastric epithelial cells.
- **Toxins and Tissue Injury**:
  - **Vacuolating cytotoxin (VacA)**: Induces the formation of large vacuoles in the cytoplasm of host epithelial cells, leading to cellular damage.
  - **Cytotoxin-associated Gene A (CagA)**: Encodes a `type IV secretion system (a syringe-like structure) that injects effector molecules into host cells, modulating cellular metabolism and increasing carcinogenic risk.
  - Ammonia produced by `urease directly damages the `gastric mucosa and potentiates the effects of cytotoxins.

> [!warning] Diagram Alert
> Pathogenesis of Helicobacter pylori showing penetration of the gastric mucous layer, adherence to epithelial cells, and neutralization of stomach acid via urease-mediated ammonia production

### Clinical Manifestations

Untreated infections are typically chronic and can be lifelong. While many individuals remain asymptomatic, colonization often triggers an inflammatory response resulting in:

- **Gastritis**: [[Acute gastritis]] progressing to `chronic superficial gastritis and `chronic atrophic gastritis.
- **Peptic Ulcer Disease**:
  - **Duodenal ulcers**: Pain typically occurs _following a meal_. >95% of duodenal ulcers are associated with `Helicobacter pylori`.
  - **Gastric ulcers**: Pain occurs typically on an _empty stomach_.
- **Malignancies**: Chronic infection acts as a major risk factor for [[gastric adenocarcinoma]] and gastric B-cell lymphoma (`MALToma).
- **Other conditions**: [[Pernicious anemia]] and `autoimmune gastritis.
- _Note_: Colonization has an inverse/protective relationship with [[Gastro-oesophageal reflux Disease|gastroesophageal reflux disease]] (GERD) and [[Barrett's esophagus]].

### Laboratory Diagnosis

| Test Category                                                                                             | Diagnostic Modality                        | Key Features & Interpretation                                                                                                                                                                   |
| :-------------------------------------------------------------------------------------------------------- | :----------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Invasive Tests** (Require [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy\|Endoscopy]] & Biopsy) | **Histopathology**                         | Requires specialized stains like Warthin-Starry silver stain or Giemsa to visualize the organisms in gastric crypts.                                                                        |
|                                                                                                           | **Biopsy Urease Test** (Rapid Urease Test) | Gastric biopsy is placed in a broth containing urea and a pH indicator. Presence of `urease` produces ammonia, raising pH and changing color. Highly rapid and sensitive.                       |
|                                                                                                           | **Bacterial Culture**                      | Cultured on `Skirrow's medium or `chocolate agar at 37°C under `microaerophilic conditions. Most specific but least sensitive test.                                                             |
| **Non-invasive Tests**                                                                                    | **Urea Breath Test**                       | Patient ingests radio-labeled urea (C13 or C14). Active `urease` splits it into labeled CO2, which is exhaled and measured. Excellent for diagnosing and confirming eradication post-treatment. |
|                                                                                                           | **Serology**                               | [[Enzyme-Linked Immunosorbent Assay\|ELISA]] used to detect circulating `IgG antibodies against _H. pylori_.                                                                                    |

### Treatment and Management

Eradication requires a multi-drug regimen because single-agent therapy leads to rapid drug resistance.

**First-Line Triple Therapy (7–14 days)**

> **Mnemonic for 1st line:** **"CAP"**
>
> - **C**larithromycin
> - **A**moxicillin (or Metronidazole for penicillin-allergic patients)
> - **P**roton pump inhibitor (e.g., [[Omeprazole]])

**Second-Line Quadruple Therapy (14 days)**
Used if first-line therapy fails (confirmed via urea breath test after a 1-month gap).

> **Mnemonic for 2nd line:** **"TOMB"**
>
> - **T**etracycline
> - **O**meprazole (`Proton pump inhibitor)
> - **M**etronidazole
> - **B**ismuth subsalicylate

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
