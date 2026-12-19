---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 397
---

# Disorders of Phagocytosis

Disorders of phagocytosis are a category of primary immunodeficiency diseases resulting from quantitative or qualitative defects in phagocytes (such as [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]]). These defects impair the host's innate ability to engulf and destroy invading microorganisms, rendering the patient highly susceptible to recurrent bacterial infections and fungal infections. 

#### 1. [[Chronic Granulomatous Disease]] (CGD)
This is one of the most prominent phagocytic immunodeficiencies, characterized by the inability of phagocytes to generate a normal respiratory burst (or oxidative burst).

*   **Genetic Defect:** Most commonly an X-linked recessive trait caused by mutations in the CYBB gene or Phox gene.
*   **Enzyme Deficiency:** Deficiency of the NADPH oxidase enzyme complex.
*   **Pathogenesis:** Due to the lack of NADPH oxidase, phagocytes cannot generate superoxide radicals and [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]]. Microbes are engulfed but cannot be killed intracellularly.
*   **Clinical Features:** Patients are at a high risk for recurrent, severe infections (abscesses, pneumonias, osteomyelitis) primarily caused by catalase-positive organisms.
*   **Laboratory Diagnosis:**
    *   **Nitro blue tetrazolium test (NBT test):** Normal phagocytes turn the yellow dye into blue/black crystals during the oxidative burst. In CGD, the dye remains colorless.
    *   **Dihydro Rhodamine test (DHR test):** A highly sensitive flow cytometry assay that measures fluorescent oxidation products; it is the modern diagnostic standard.

> **Mnemonic for Catalase-Positive Organisms in CGD:**
> **"SPACE"** 
> **S** – *[[Staphylococcus aureus]]* (Most common)
> **P** – *[[Pseudomonas aeruginosa]]*
> **A** – *Aspergillus species*
> **C** – *Candida species* / *Corynebacterium*
> **E** – *Enterobacteriaceae* (e.g., *[[Klebsiella]]*, *[[Escherichia coli]]*)

#### 2. Chediak-Higashi Syndrome
A rare, multisystem immunodeficiency disorder defined by defective intracellular transport and granule fusion.

*   **Genetic Defect:** [[Autosomal recessive]] condition caused by a mutation in the LYST gene.
*   **Pathogenesis:** The core defect is the failure of phagosome-lysosome fusion. Engulfed bacteria in the phagosome are not exposed to the lytic enzymes of the lysosome.
*   **Microscopic Hallmark:** The presence of characteristic peroxidase positive giant granules within the cytoplasm of [[Functions of Blood|leukocytes]] (visible on peripheral blood smear).
*   **Clinical Features:**
    *   Recurrent pyogenic infections.
    *   Oculocutaneous albinism (lack of pigment in skin, hair, and eyes).
    *   Progressive neurologic abnormalities and bleeding tendencies.

> **Mnemonic for Chediak-Higashi Syndrome:**
> **"CHEDIAK"**
> **C** – Coagulation defects (mild bleeding)
> **H** – Hereditary (Autosomal recessive)
> **E** – Eye and skin [[albinism]]
> **D** – Defective phagosome-lysosome fusion
> **I** – Infections (recurrent, pyogenic)
> **A** – Abnormal giant granules
> **K** – Killer cell defect (impaired [[Natural Killer cells]])

#### 3. Other Rare Phagocytic Disorders
*   **Myeloperoxidase deficiency:** Lack of the myeloperoxidase enzyme impairs the conversion of hydrogen peroxide to hypochlorite (bleach), leading to delayed microbial killing. Fungal infections are common.
*   **Leukocyte adhesion deficiency (LAD):** An inability of leukocytes to adhere to vascular endothelium and migrate to sites of inflammation. 
*   **Job's syndrome (or [[Hyper-IgE syndrome]]):** Characterized by impaired neutrophil chemotaxis, leading to recurrent "cold" (non-inflamed) staphylococcal abscesses, severe eczema, and elevated IgE levels.
*   **Lazy leukocyte syndrome:** A rare defect specifically involving impaired leukocyte chemotaxis and mobility.
*   **Tuftsin deficiency:** Lack of tuftsin, a peptide that normally coats bacteria to stimulate [[Phagocytosis|phagocytosis]].
*   **Shwachman's disease (Shwachman-Diamond syndrome):** Characterized by bone marrow failure leading to [[neutropenia]], coupled with exocrine pancreatic insufficiency.

> [!warning] Diagram Alert
> flowchart showing the sequence of normal phagocytosis including chemotaxis, engulfment, phagosome formation, phagolysosome fusion, and oxidative burst, highlighting exactly where specific disorders like chediak-higashi syndrome and chronic granulomatous disease block the normal cellular pathway

#### Summary Comparison of Major Phagocytic Defects

| Feature | Chronic Granulomatous Disease | Chediak-Higashi Syndrome |
| :--- | :--- | :--- |
| **Primary Defect** | Defective oxidative burst | Defective phagosome-lysosome fusion |
| **Gene/Enzyme Involved** | CYBB gene / NADPH oxidase | LYST gene |
| **Inheritance Pattern** | Mostly X-linked recessive | Autosomal recessive |
| **Key Diagnostic Finding** | Negative Nitro blue tetrazolium test | Peroxidase positive giant granules |
| **Distinguishing Clinical Sign** | Susceptibility to catalase-positive organisms | Oculocutaneous albinism |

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
