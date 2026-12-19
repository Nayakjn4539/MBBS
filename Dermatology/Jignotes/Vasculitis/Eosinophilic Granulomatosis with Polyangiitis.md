---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 175
---

# Eosinophilic Granulomatosis with Polyangiitis

### Eosinophilic Granulomatosis with Polyangiitis (EGPA)

*Clinical Note: The provided reference texts primarily contain bibliographical citations regarding this condition. Therefore, comprehensive clinical details below (pathophysiology, clinical phases, and general diagnostic criteria) incorporate external medical knowledge to enhance understanding. Please independently verify this external information.*

#### Definition and Nomenclature
*   **Eosinophilic granulomatosis with polyangiitis (EGPA)** is the current, preferred medical terminology for the condition formerly named **[[Churg-Strauss syndrome]]**. 
*   It is a rare, systemic, necrotizing vasculitis that predominantly affects small to medium-sized blood vessels.

#### Pathogenesis and Phenotypes
The disease is characterized by a prominent type 2 helper T-cell (Th2) immune response, leading to profound tissue and blood [[Pulmonary Eosinophilia|eosinophilia]]. The clinical behavior of the disease can be divided into two distinct phenotypes based on autoantibody profiles:
*   **ANCA-positive phenotype**: Typically associated with classic vasculitic manifestations (e.g., [[glomerulonephritis]], mononeuritis multiplex, and purpura).
*   **ANCA-negative phenotype**: More frequently associated with severe eosinophilic tissue infiltration (e.g., cardiomyopathy, pulmonary infiltrates).

#### Clinical Presentation
The natural history of EGPA typically evolves through three sequential clinical phases (though they may overlap):
1.  **Allergic/Prodromal Phase**: Characterized by adult-onset [[asthma]] (present in >90% of patients), [[allergic rhinitis]], and nasal polyposis.
2.  **Eosinophilic Phase**: Marked by peripheral eosinophilia and eosinophilic infiltration of multiple organs, notably the lungs (lobar infiltrates) and gastrointestinal tract (eosinophilic gastroenteritis).
3.  **Vasculitic Phase**: Life-threatening systemic necrotizing vasculitis occurs, leading to:
    *   *Nervous System:* Mononeuritis multiplex (most common vasculitic manifestation).
    *   *Skin:* Palpable purpura, subcutaneous nodules, and allergic granulomatous vasculitis.
    *   *Cardiovascular:* Eosinophilic [[myocarditis]] and coronary arteritis (major cause of mortality).

> **Mnemonic for EGPA (Churg-Strauss): "Churg's APE"**
> *   **A**sthma / **A**llergies / **A**NCA
> *   **P**olyangiitis / **P**urpura / **P**eripheral neuropathy
> *   **E**osinophilia (hallmark feature)

#### Associated Conditions and Triggers
*   **Drug-Induced EGPA:** Certain medications can trigger the syndrome. For example, fluticasone use has been linked to cutaneous allergic granulomatous vasculitis, serving as an underrecognized cause of drug-induced cutaneous EGPA.
*   **Wells syndrome:** Also known as eosinophilic cellulitis, this condition shares a distinct clinicopathological relationship with EGPA and must be considered in the differential diagnosis or as a related spectrum disorder.

#### Diagnosis and Evaluation
*   **Laboratory findings:** Complete blood count reveals marked eosinophilia. Testing for antineutrophil cytoplasmic antibodies (ANCA), specifically myeloperoxidase (MPO-ANCA / p-ANCA), is positive in roughly 40-60% of patients. 
*   **Imaging:** Cardiac magnetic resonance imaging (MRI) and positron-emission tomography (PET) are highly valuable tools used to evaluate cardiac involvement and map systemic disease activity.
*   **Histopathology:** Tissue biopsy (e.g., skin, nerve, or lung) classically demonstrates extravascular eosinophils, necrotizing granulomas, and small-vessel vasculitis.

> [!warning] Diagram Alert
> Flowchart illustrating the diagnostic algorithm for EGPA, detailing the progression from clinical suspicion (asthma + eosinophilia) to ANCA serology testing, imaging (cardiac MRI/PET), and confirmatory tissue biopsy

#### Treatment and Management
Management strategies depend on disease severity and organ involvement, often requiring aggressive immunosuppression:
*   **First-line therapy:** Systemic [[Topical and Systemic Corticosteroids|corticosteroids]] are the cornerstone of induction therapy. Severe organ-threatening disease (e.g., cardiac, neurological, or renal involvement) requires the addition of [[cyclophosphamide]].
*   **Refractory or Relapsing Disease:** 
    *   **[[Rituximab]]**: A monoclonal antibody targeting CD20 on B-cells, proven effective in the treatment of refractory or relapsing EGPA.
    *   **[[Interferons|Interferon-alpha]]**: Has demonstrated efficacy in Phase II clinical trials for the treatment of refractory cases.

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
