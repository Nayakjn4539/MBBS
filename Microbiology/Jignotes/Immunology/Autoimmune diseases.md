---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 392
---

# Autoimmune diseases

### Autoimmunity and Autoimmune Diseases

[[Autoimmunity]] is a condition in which the body's own immunologically competent cells or antibodies act against its self-antigens, resulting in structural or functional damage. The concept was first introduced by Paul Ehrlich, who termed this phenomenon "horror autotoxicus". 

Under normal circumstances, the immune system does not react against its own antigens due to a protective mechanism known as [[Immunological tolerance]]. Any breach or failure in these tolerance mechanisms predisposes the host to various autoimmune diseases.

> [!warning] Diagram Alert
> Mechanisms of peripheral tolerance including anergy, phenotypic skewing, apoptosis, and T cell help to stimulate self-reacting B cells.

#### Mechanisms of Autoimmunity
The breakdown of immunological tolerance and subsequent development of autoimmunity can occur via several mechanisms:
*   **Release of Sequestered antigens**: Certain antigens (e.g., lens proteins of the eye, sperm) are normally hidden from the immune system. If exposed following trauma or infection, they can trigger an immune response.
*   **Cross-reacting foreign antigens**: Also known as molecular mimicry, occurs when foreign microbial antigens share structural specificities with host self-antigens, inducing an immune response that mistakenly attacks host tissues.
*   **Expression of Neoantigens (Antigen Alteration)**: Normal self-antigens can be biologically altered (e.g., by drugs, infections, or in cancer cells), causing the immune system to recognize them as non-self.
*   **T and B cell defects**: Abnormalities in central or peripheral tolerance allow self-reactive lymphocytes to survive and proliferate.
*   **Presence of Forbidden clones**: Mutated lymphocyte clones that react against self-tissue.

#### Classification of Autoimmune Diseases
Autoimmune diseases are broadly classified based on the extent of tissue involvement into haemocytolytic, localized (organ-specific), and systemic (non-organ-specific) categories. 

**Table 1: Categories of Autoimmune Diseases and their Immune Responses**

| Category | Disease | Target Antigen / Mechanism | Clinical Manifestation |
| :--- | :--- | :--- | :--- |
| **Haemocytolytic** | [[Auto-immune hemolytic anemia\|Autoimmune hemolytic anemia]] | Autoantibodies to RBC membrane proteins. | Complement-mediated lysis or antibody-mediated opsonization of RBCs. |
| | Drug-induced hemolytic anemia | Drugs alter RBC membrane antigens. | Hemolysis of RBCs. |
| | [[Pernicious anemia]] | Intrinsic factor (membrane-bound protein on gastric parietal cells). | Vitamin B12 deficiency. |
| | Idiopathic thrombocytopenic purpura | Platelet membrane proteins (glycoproteins IIb-IIIa or Ib-IX). | Platelet destruction causing purpura. |
| **Localised / Organ-Specific** | [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]] | Thyroid proteins and cells. | Hypothyroidism. |
| | Goodpasture's syndrome | Basement membrane antigens on kidney glomeruli and lung alveoli. | Progressive kidney damage and pulmonary hemorrhage. |
| | [[Type 1 Diabetes Mellitus]] | Islet cells of the pancreas. | Insulin deficiency. |
| | [[Myasthenia gravis]] | Acetylcholine receptors. | Muscle weakness. |
| | Grave's disease | TSH receptors. | Hyperthyroidism. |
| **Systemic (Non-Organ-Specific)** | [[Systemic lupus erythematosus]] (SLE) | Autoantibodies against DNA, nuclear proteins, RBC, and platelet membranes. | Multisystem inflammation and damage due to immune complex deposition. |
| | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA) | Autoantibodies against host IgG Fc region (RA factor) and Anticitrullinated peptide antibodies. | Chronic inflammation of synovium; affects small joints of hands, feet, cervical spine. |
| | [[Sjogren syndrome]] | RNP antigens SS-A (Ro) and SS-B (La) on salivary/lacrimal glands. | Dry eyes (keratoconjunctivitis sicca) and dry mouth ([[xerostomia]]). |
| | [[Scleroderma]] (Systemic sclerosis) | Nuclear antigens (DNA topoisomerase and centromere) in heart, lungs, GIT, kidney. | Progressive fibrosis of skin and internal organs. |
| | [[Seronegative spondyloarthropathies]] | Associated with HLA B27 (e.g., Ankylosing spondylitis, Reiter's syndrome, Psoriatic arthritis). | Arthritis of sacroiliac joints and peripheral joints. |
| | [[Multiple sclerosis]] | Brain white matter. | Self-reactive T cells destroy myelin sheath causing neurologic dysfunctions. |

> **Mnemonic for Systemic Autoimmune Diseases:**
> **MR. SSS**
> **M**ultiple sclerosis, **R**heumatoid arthritis, **S**ystemic lupus erythematosus, **S**jogren syndrome, **S**cleroderma.

#### Pathogenesis Based on Hypersensitivity Types
Autoimmune tissue damage is mediated through classical hypersensitivity mechanisms:
*   **Type II Hypersensitivity (Cytotoxic)**: Mediated by antibodies directly targeting cell surfaces. Examples include Autoimmune hemolytic anemia, Goodpasture's syndrome, and Grave's disease.
*   **Type III Hypersensitivity (Immune Complex)**: Deposition of circulating antigen-antibody complexes causes systemic inflammation. Examples include Systemic lupus erythematosus and Rheumatoid arthritis.
*   **Type IV Hypersensitivity (Cell-Mediated)**: Mediated by autoreactive T-lymphocytes. Examples include Multiple sclerosis and Hashimoto's thyroiditis.

#### Laboratory Diagnosis
Diagnosis heavily relies on the detection of specific autoantibodies in the patient's serum and tissue biopsies:
*   **Coombs test**: Used to diagnose Autoimmune hemolytic anemias. Red cells are incubated with anti-human IgG antiserum, which causes agglutination if IgG autoantibodies are bound to the RBCs.
*   **Goodpasture's syndrome Diagnostics**: Biopsies stained with fluorescent-labeled anti-IgG and anti-C3b reveal characteristic linear deposits along the basement membranes.
*   **Systemic lupus erythematosus Diagnostics**: Confirmed by the detection of Antinuclear antibodies (ANA) using an Indirect immunofluorescence assay (most widely used) or ELISA.
*   **Rheumatoid arthritis Diagnostics**: 
    *   **Rheumatoid factor (RA factor)**: An IgM autoantibody directed against the Fc portion of host IgG. It has good sensitivity but can yield false positives in other autoimmune diseases. The historical test used for this was the Rose-Waaler test.
    *   **Anticitrullinated peptide antibodies (ACPA)**: Autoantibodies to citrulline protein. Highly specific for RA, though positive in only about 67% of cases.

#### Treatment
The primary mode of medical management for most autoimmune conditions involves mitigating the aberrant immune response using [[Immunosuppressive therapy]].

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
