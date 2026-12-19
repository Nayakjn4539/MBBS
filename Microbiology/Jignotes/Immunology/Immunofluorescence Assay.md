---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 360
---

# Immunofluorescence Assay

### Immunofluorescence Assay (IFA)

An Immunofluorescence Assay is a highly sensitive and specific serological technique used to detect the presence of specific antigens or [[Antibody]] in a biological sample. It utilizes Antibody tagged with a fluorescent dye (fluorochrome) to visualize the antigen-antibody complex under a fluorescence microscope.

#### Principle of Immunofluorescence
The technique relies on the properties of fluorescent compounds, most commonly fluorescein isothiocyanate (FITC). 
*   The fluorochrome absorbs high-energy, shorter-wavelength [[Radiation Carcinogenesis|ultraviolet light]] (UV light).
*   It then emits lower-energy, longer-wavelength visible light (fluorescence).
*   When attached to an [[Immunoglobulins|immunoglobulin]], this property allows the precise localization and visualization of the target [[antigen]] or Antibody as bright fluorescent spots against a dark background.

---

### Types of Immunofluorescence Assays

Immunofluorescence is broadly classified into two main types based on the target of detection and the number of antibodies used.

#### 1. Direct Immunofluorescence Assay (DFA)
This method is primarily used to detect an unknown **antigen** directly in a patient's clinical specimen (e.g., tissue biopsy, bodily fluid).

**Procedure:**
1.  A specimen containing the suspected antigen is smeared and fixed onto a glass slide.
2.  A known primary antibody, which is chemically conjugated to a fluorescent dye, is added to the slide.
3.  The slide is incubated to allow the antigen-antibody reaction to occur.
4.  The slide is thoroughly washed to remove any unbound, free Antibody.
5.  The smear is viewed under a fluorescence microscope. If the specific antigen is present, it will appear fluorescent.

**Disadvantage:** A separate, specifically labeled primary antibody must be prepared for every single antigen being tested, which is expensive and time-consuming.

> [!warning] Diagram Alert
> Direct Immunofluorescence Assay showing a single fluorescently labeled primary antibody binding directly to an antigen attached to a glass slide

#### 2. Indirect Immunofluorescence Assay (IFA)
This method is primarily used to detect unknown **Antibody** in a patient's serum or other body fluids. It is a two-step procedure.

**Procedure:**
1.  A known antigen is fixed onto a glass slide (commercially prepared slides are often used).
2.  The patient's test serum (containing the unknown, unlabeled primary antibody) is added to the slide and incubated.
3.  The slide is washed to remove unbound serum proteins.
4.  A secondary antibody labeled with a fluorescent dye is added. This secondary antibody is an antihuman globulin (it recognizes and binds to the Fc portion of human antibodies).
5.  The slide is washed again and viewed under a fluorescence microscope.

**Advantages:**
*   **Versatility:** A single fluorescently labeled antihuman globulin can be used to detect human antibodies against *any* antigen.
*   **Signal Amplification:** Multiple fluorescent secondary antibodies can bind to a single primary antibody, intensifying the fluorescence and increasing the test's sensitivity.

> [!warning] Diagram Alert
> Indirect Immunofluorescence Assay showing an unlabeled primary antibody bound to a fixed antigen, with multiple fluorescently labeled secondary antibodies bound to the primary antibody

---

### Comparison of Direct and Indirect IFA

| Feature | Direct Immunofluorescence (DFA) | Indirect Immunofluorescence (IFA) |
| :--- | :--- | :--- |
| **Primary Target Detected** | Unknown antigen in patient specimen | Unknown Antibody in patient serum |
| **Number of Antibodies Used**| One (Labeled primary antibody) | Two (Unlabeled primary antibody, labeled secondary antibody) |
| **Signal Amplification** | None (1:1 ratio of tag to target) | High (Multiple secondary antibodies bind to one primary) |
| **Sensitivity** | Lower | Higher |
| **Cost & Preparation** | Higher (Requires unique labeled antibody for each specific pathogen) | Lower (One universal labeled antihuman globulin works for all tests) |

---

### Clinical Applications

Immunofluorescence is widely used in diagnostic microbiology, virology, and autoimmunity.

*   **Viral Infections:**
    *   **Rabies:** Rapid diagnosis by detecting rabies virus antigen (e.g., Negri bodies) in brain smears, skin biopsies (nape of neck), or corneal smears using Direct IFA.
    *   **Respiratory Viruses:** Syndromic detection of [[respiratory syncytial virus]], [[influenza virus]], and adenoviruses from nasopharyngeal aspirates.
*   **Bacterial Infections:**
    *   **Syphilis:** Detecting antibodies against [[Treponema pallidum]] using Indirect IFA (FTA-ABS test).
    *   **Legionnaires' disease:** Detecting [[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]] in sputum or lung biopsies using Direct IFA.
    *   **Rickettsial Diseases:** Diagnosing [[scrub typhus]] and [[Q fever]] through specific antibody detection.
*   **Autoimmune Diseases:**
    *   Detecting autoantibodies such as antinuclear antibodies in patients with [[systemic lupus erythematosus]] (SLE).

---

### Mnemonics for Exam Readiness

**DAIA (Direct Antigen, Indirect Antibody)**
*   **D**irect IFA $\rightarrow$ Detects **A**ntigen
*   **I**ndirect IFA $\rightarrow$ Detects **A**ntibody

**SAD (Signal Amplification in Direct)**
*   **S**ignal **A**mplification is **D**eficient in Direct IFA (It only happens in Indirect IFA).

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
