---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 358
---
# Enzyme Linked Immuno-sorbent Assays

# [[Enzyme-Linked Immunosorbent Assay]] (ELISA)

## Basic Principles
The Enzyme-Linked Immunosorbent Assay (ELISA) is an extremely sensitive and specific heterogeneous immunoassay used for the detection of either an [[antigen]] or an [[Antibody]] in a clinical sample. 
*   **Immunosorbent component:** An absorbing material (e.g., polystyrene or polyvinyl) is used as the solid phase to specifically absorb the target antigen or Antibody. The assay is typically performed in a 96-well microtiter plate (micro-ELISA) or in tubes (macro-ELISA).
*   **Enzyme label:** An [[Enzyme|enzyme]] is covalently conjugated to one of the immunological components (usually the secondary antibody).
*   **Substrate-chromogen system:** In the final step, an enzyme-specific substrate is added. The enzyme acts on the substrate to activate a chromogen, producing a visible color change. 
*   **Detection:** The intensity of the color is directly proportional to the amount of bound antigen or antibody and is measured using a spectrophotometer (ELISA reader).

### Common Enzymes and Substrate-Chromogen Systems
| Enzyme | Substrate | Chromogen |
|---|---|---|
| Horseradish peroxidase | [[Hydrogen Peroxide as Disinfectant\|Hydrogen peroxide]] | Tetramethyl benzidine (TMB) or o-phenyl-diamine dihydrochloride |
| [[Alkaline phosphatase]] | p-Nitrophenyl phosphate | p-Nitrophenol |

---

## Types of ELISA

### 1. Indirect ELISA
*   **Purpose:** Primarily used for antibody detection in a patient's serum (e.g., screening for HIV antibodies).
*   **Procedure:**
    1.  The well of a microtiter plate is coated with a known antigen.
    2.  The test serum is added. If the specific primary antibody is present, it binds to the coated antigen.
    3.  After washing away unbound components, an enzyme-conjugated anti-human immunoglobulin (secondary antibody) is added, which binds to the Fc region of the primary antibody.
    4.  The substrate is added.
*   **Interpretation:** The enzyme acts on the substrate to produce color. The presence of color indicates a **positive test**.

> [!warning] Diagram Alert
> flowchart showing the steps of indirect elisa: well coated with antigen -> addition of patient antibody -> addition of enzyme-linked secondary antibody -> substrate addition and color change

### 2. Sandwich ELISA
*   **Purpose:** Primarily used for [[Streptococcus pyogenes#Antigen Detection|antigen detection]] in a specimen (e.g., [[Viral Hepatitis B and C\|Hepatitis B surface antigen]] or rotavirus in feces).
*   **Procedure:**
    1.  The well is precoated with a specific capture antibody.
    2.  The clinical sample is added. Any target antigen present will bind to the capture antibody.
    3.  After washing, an enzyme-labeled secondary antibody is added. This antibody recognizes a different epitope on the same antigen, creating an antibody-antigen-antibody "sandwich."
    4.  The substrate-chromogen system is added.
*   **Interpretation:** The intensity of the developed color is directly proportional to the concentration of the antigen in the sample.

> [!warning] Diagram Alert
> drawing of sandwich elisa demonstrating capture antibody anchored to the solid phase, the target antigen in the middle, and the enzyme-labeled detection antibody binding on top

### 3. Competitive ELISA
*   **Purpose:** Used for the detection of either antigens or antibodies. It is especially useful when the antigen has only one epitope or when detecting HIV antibodies.
*   **Procedure (for antibody detection):**
    1.  The well is coated with a known antigen.
    2.  The patient's serum (containing unlabeled antibodies) and an enzyme-labeled specific antibody are added to the well.
    3.  The antibodies from the patient compete with the enzyme-labeled antibodies for the limited antigen binding sites.
    4.  The wells are washed, and the substrate is added.
*   **Interpretation:** A **positive result** shows **no color** (or reduced color intensity), because the patient's unlabeled antibodies successfully blocked the enzyme-labeled antibodies from binding. A negative result yields a strong color.

---

## Modifications of ELISA

### ELISPOT Test
*   **Concept:** A highly sensitive modification of ELISA used to quantitatively detect cells producing specific Antibody or [[Cytokines|cytokines]] (e.g., plasma cells or activated [[macrophages]]).
*   **Procedure:**
    1.  The well is coated with a capture antibody specific for the target cytokine.
    2.  A cell suspension is added and incubated. The cells settle and secrete cytokines, which are immediately bound by the capture antibodies forming a localized ring of antigen-antibody complexes.
    3.  Cells are washed away, and an enzyme-labeled anti-cytokine antibody is introduced.
    4.  A chromogenic substrate that forms an insoluble colored precipitate is added.
*   **Interpretation:** The colored product precipitates and forms a visible spot. The number of spots corresponds precisely to the number of cytokine-secreting cells.

---

## Advantages and Clinical Applications

### Advantages
*   Nearly as sensitive as [[Radioimmunoassay]] (RIA) without the associated radiation hazards.
*   Highly specific and requires only microliter quantities of test reagents.
*   Easily automated and ideal for processing large numbers of samples in blood banks and reference laboratories.

### Applications
*   **Infectious Diseases:** Detection of HIV antibodies, hepatitis B markers (HBsAg, HBeAg), hepatitis C antibodies, and mycobacterial antibodies.
*   **Stool Diagnostics:** Detection of rotavirus or [[Clostridium Perfringens#Enterotoxin|enterotoxin]] of *Escherichia coli* in fecal samples.
*   **General Medicine:** Pregnancy detection, and monitoring serum levels of proteins or drugs.

---

### Mnemonic
To remember the primary types of ELISA, remember **"SICE"**:
*   **S**andwich = Antigen detection (trapped between two antibodies)
*   **I**ndirect = Antibody detection (using a labeled secondary antibody)
*   **C**ompetitive = Competition means **Colorless** is positive!
*   **E**LISPOT = Evaluates cell secretions (cytokines)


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
