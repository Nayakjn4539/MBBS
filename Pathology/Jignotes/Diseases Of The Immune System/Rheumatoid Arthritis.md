---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 159
---
# Rheumatoid Arthritis (RA)

[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] is a chronic, non-suppurative, systemic autoimmune disease of unknown aetiology. While the primary and most prominent manifestation is an inflammatory arthritis affecting the peripheral joints in a symmetrical distribution, it is a multisystem disorder with significant extra-articular manifestations. 

### Epidemiology
*   **Age of Onset:** Typically presents in the 3rd to 4th decades of life (between 40 and 70 years of age).
*   **Gender:** Shows a strong female preponderance, occurring 3 to 5 times more frequently in women than in men.

### Aetiopathogenesis

The exact aetiology is unknown, but RA occurs in an immunogenetically predisposed individual following exposure to a microbial agent or environmental factor that acts as a trigger antigen. 

**1. Genetic Susceptibility**
*   High association with HLA-DR4 and HLA-DR1 (MHC class II genes).
*   Associated with non-HLA gene polymorphisms such as PTPN22 (affects signalling in lymphocytes) and CTLA4 (interferes with self-tolerance).

**2. Immunologic Derangements**
*   **Trigger:** Antigenic stimulation (e.g., infection, smoking) or superantigens binding to HLA-DR molecules initiate the response.
*   **T-Cell Activation:** Unregulated activation of CD4+ T lymphocytes leading to cell-mediated immunity within the synovium.
*   **Autoantibody Production:** Formation of Rheumatoid factor (RF), which is an IgM autoantibody (and sometimes IgG) directed against the Fc portion of autologous IgG.
*   **Immune Complexes:** Formation of antigen-antibody complexes (IgG-RF complexes) in the circulation and synovial fluid.
*   **Tissue Destruction:** Phagocytosis of immune complexes by ragocytes, activation of the [[complement system]], and recruitment of endothelial cells and macrophages lead to inflammatory damage. This results in destruction of cartilage and bone, fibrosis, and ultimately ankylosis.

> [!warning] Diagram Alert
> Flowchart illustrating the molecular and cellular pathogenesis of rheumatoid arthritis, from antigenic stimulation and genetic susceptibility to joint deformity and ankylosis.

### Clinical Features

**Articular Manifestations**
*   **Onset:** Insidious, beginning with a prodrome of fatigue, weakness, joint stiffness, and vague arthralgias and myalgias.
*   **Joint Involvement:** Involves three or more joints symmetrically. Typically affects the metacarpophalangeal joints and proximal interphalangeal joints of the hands, as well as wrists, elbows, ankles, and knees.
*   Unlike the migratory polyarthritis of rheumatic fever, the arthritis in RA usually persists in the involved joints.
*   **Deformities:** Chronic inflammation leads to joint deformities, famously including the Swan neck deformity.

**Extra-Articular Manifestations**
RA is a multisystem disease. Common systemic involvements include:
*   **Skin:** Rheumatoid nodules occur in about 20% of patients, typically located over the extensor surfaces of the elbows and fingers. These nodules are larger, painful, and tender, persisting for months to years (in contrast to the painless nodules of rheumatic fever).
*   **Lungs:** Pulmonary involvement is seen in 30–40% of patients. Presentations include chronic pleuritis, [[pleural effusion]], interstitial pneumonitis, pulmonary fibrosis, and follicular bronchiolitis. It can also present as Caplan syndrome (rheumatoid pneumoconiosis).
*   **Nervous System:** Peripheral manifestations such as [[Carpal tunnel syndrome]].
*   **Haematologic:** Can result in Anaemia of chronic disease.

> **Mnemonic for Extra-Articular Features of RA:** **PLAN**
> *   **P**ulmonary (Pleuritis, Fibrosis, Pneumonitis)
> *   **L**umps (Rheumatoid nodules)
> *   **A**naemia of chronic disease / [[Amyloidosis]]
> *   **N**erve compression (Carpal tunnel syndrome)

### Pathology and Morphology

**Synovial and Joint Changes**
*   **Pannus Formation:** The hallmark of RA joint destruction is the formation of pannus (inflamed granulation tissue over the articular cartilage). 
*   **Synovial Fluid Analysis:** Shows neutrophils, high protein content, and occasionally lipid droplets exhibiting a maltese cross pattern under polarized light. 

| Feature | Rheumatoid Arthritis Characteristics |
| :--- | :--- |
| **Type of Inflammation** | Chronic, nonsuppurative |
| **Predominant Cells** | CD4+ T lymphocytes, macrophages, plasma cells |
| **Key Joint Lesion** | Pannus leading to cartilage/bone destruction |
| **Synovial Fluid** | High protein, abundant [[Leukocyte Classification#Neutrophils\|neutrophils]], immune complexes |

### Laboratory Diagnosis

*   **Rheumatoid factor (RF):** Present in about 80% of cases.
*   **Other Autoantibodies:** Presence of antinuclear factor (ANF), antibodies to collagen type II, and antibodies to the cytoskeleton.
*   **Globulins:** Increased gamma-globulin (IgG and IgM) in the synovial fluid.
*   **LE Cell Test:** Can occasionally be positive in RA.

### Complications

1.  **Anaemia of chronic disease:** A common haematological complication.
2.  **Secondary amyloidosis (Reactive systemic amyloidosis):** Characterized by the deposition of AA protein (derived from serum amyloid-associated protein, an acute-phase reactant) in organs such as the liver, spleen, and kidneys.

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
