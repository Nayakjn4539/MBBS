---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 971
---

# Rheumatoid Arthritis

### Definition and Overview
Rheumatoid arthritis (RA) is a chronic, multisystem, and inflammatory autoimmune disease of unknown aetiology. It is primarily characterized by a non-suppurative, inflammatory arthritis affecting the peripheral joints in a symmetrical distribution. As an organ non-specific (systemic) autoimmune disorder, RA also presents with widespread extra-articular manifestations involving the pulmonary, cardiovascular, and haematologic systems. 

### Epidemiology and Risk Factors
*   **Age of Onset:** The peak incidence typically occurs between the 3rd and 7th decades of life (ages 30 to 70 years).
*   **Gender:** There is a striking female preponderance, with the disease being 3 to 5 times more common in women than in men.
*   **Genetic Susceptibility:** 
    *   Strong association with the [[Major Histocompatibility Complex]] (MHC) class II antigens, specifically **HLA-DR4** and **HLA-DR1**.
    *   Linked to non-MHC genes such as **PTPN22** (encodes a protein tyrosine phosphatase that affects signalling in lymphocytes) and **CTLA4** (terminates activation and promotion of regulatory T cells, inhibiting T cell responses).
*   **Environmental Triggers:** Smoking and various infectious agents are heavily implicated as antigenic stimuli that trigger the disease in genetically predisposed individuals. 

### Aetiopathogenesis
The pathogenesis of RA is driven by a complex interplay of genetic predisposition, environmental triggers, and marked immunologic derangements:
1.  **Antigenic Trigger:** Microbial agents or environmental factors (like smoking) provide an antigenic stimulus. It is also proposed that [[superantigens]] produced by microorganisms bind directly to HLA-DR molecules, bypassing normal antigen presentation.
2.  **T-Cell Activation:** The disease is fundamentally driven by the unregulated activation of cell-mediated immunity, particularly **CD4+ T lymphocytes** (specifically the TH1 and TH17 subsets).
3.  **Cytokine Release & Cellular Cross-talk:** Activated CD4+ T cells release cytokines that activate endothelial cells and tissue [[macrophages]]. 
4.  **Autoantibody Production:** B cells are stimulated to produce autoantibodies, most notably **[[Pathology/Jignotes/Bones, Joints, Soft Tissue Tumours/Rheumatoid Arthritis|Rheumatoid factor]]** (RF). RF is typically an IgM (sometimes IgG) autoantibody directed against the Fc portion of the patient's own autologous IgG.
5.  **Immune Complex Formation:** Antigen-antibody complexes (IgG-RF complexes) form and deposit in the circulation and within the synovial fluid. 
6.  **Tissue Inflammation:** Deposition of these complexes activates the [[complement system]]. Neutrophils aggregate in the synovial fluid and phagocytose the immune complexes, transforming into characteristic **ragocytes**.
7.  **Joint Destruction:** The sustained inflammatory damage to the synovium leads to the activation of synovial cells and the formation of a **pannus**. The pannus causes progressive destruction of articular cartilage and subchondral bone, ultimately leading to fibrosis and joint ankylosis.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of rheumatoid arthritis starting from genetic susceptibility and antigenic stimulation down to joint deformity and ankylosis

### Clinical Features
#### Articular Manifestations
*   **Onset:** Usually insidious, beginning with a prodrome of fatigue, weakness, vague arthralgias, and morning joint stiffness.
*   **Joint Involvement:** Characterized by pain and swelling of the joints in a characteristically *symmetrical* fashion. 
*   **Common Sites:** Frequently involves the metacarpophalangeal joints (MCP) and proximal interphalangeal joints (PIP) of the hands, alongside larger joints like the wrists, elbows, ankles, and knees. 
*   **Deformities:** Persistent inflammation eventually leads to severe joint deformities, such as the classic **Swan neck deformity**.

#### Extra-articular and Systemic Manifestations
*   **Rheumatoid nodules:** Occur in approximately 20% of patients. These are large, painful, and tender subcutaneous nodules that locate preferentially over bony prominences and extensor surfaces (e.g., elbows, fingers) and persist for months to years.
*   **Pulmonary Involvement:** Affects 30–40% of patients. Manifestations include chronic pleuritis, [[pleural effusion]], interstitial pneumonitis, diffuse pulmonary fibrosis, and follicular bronchiolitis. RA can also present alongside pneumoconiosis as Caplan syndrome (rheumatoid pneumoconiosis).
*   **Neurological:** High incidence of compression neuropathies, most notably **[[Carpal tunnel syndrome]]**. 

**Mnemonic to remember key clinicopathological features of RA: SCAPES**
*   **S**ymmetrical joint involvement (PIP, MCP)
*   **C**arpal tunnel syndrome
*   **A**myloidosis (Secondary)
*   **P**ulmonary involvement (fibrosis, pleuritis)
*   **E**xtensor surface Rheumatoid nodules
*   **S**wan neck deformity

### Laboratory Diagnosis
A combination of serological testing and fluid analysis secures the diagnosis:
*   **Rheumatoid Factor (RF):** Positive in 70-80% of RA cases. While highly sensitive, it is not entirely specific to RA.
*   **Anticyclic citrullinated peptide antibody (Anti-CCP):** Considerably more specific for rheumatoid arthritis than RF, and highly associated with severe disease.
*   **Other Autoantibodies:** Patients may also demonstrate antinuclear antibodies (ANA), and antibodies to collagen type II or the cytoskeleton.
*   **Synovial fluid analysis:** Aspiration of affected joints typically yields fluid with high protein levels and abundant neutrophils. 

### Complications
| Complication | Pathological Mechanism |
| :--- | :--- |
| **Anemia of chronic disease** | Inflammatory cytokines drive iron sequestration by macrophages and direct inhibition of erythropoietin production, resulting in shortened red cell survival and impaired erythropoiesis. |
| **Secondary amyloidosis** | Prolonged chronic inflammation stimulates hepatic production of Serum Amyloid A (SAA), an acute-phase reactant. Over time, this leads to the systemic extracellular deposition of **[[AA related Amyloidosis\|AA amyloid]]**. Amyloidosis occurs in about 3% of patients with RA, often culminating in renal failure. |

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
