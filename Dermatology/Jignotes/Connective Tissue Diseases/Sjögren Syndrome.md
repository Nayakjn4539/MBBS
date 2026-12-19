---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 158
---

# Sjögren Syndrome

Sjögren syndrome is a chronic autoimmune disorder characterized primarily by the lymphocytic infiltration of the [[Cholinergic Drugs|exocrine glands]], most notably the [[salivary glands]] and lacrimal glands. 

#### Epidemiology
* **Age & Gender:** The vast majority of patients are 50 years of age or older, and more than 90% of the affected individuals are women.

#### Classification
* **Primary Sjögren syndrome:** Occurs in isolation. These patients have a higher incidence of [[xerostomia]] and interstitial lung disease compared to those with secondary disease.
* **Secondary Sjögren syndrome:** Defined by the presence of xerostomia and keratoconjunctivitis sicca in patients who have other pre-existing connective tissue diseases. 
    * *Clinical Clues:* The presence of [[arthritis]], [[leukopenia]], [[proteinuria]], or low complement levels strongly suggests the secondary variant.

#### Clinical Features
**Glandular Manifestations**
* **[[Xerophthalmia]]:** Dry eyes, reflecting diminished glandular secretion from the lacrimal glands.
* **Xerostomia:** Dry mouth, which may result in a smooth, shiny appearance of the dorsal tongue. 

**Extraglandular Manifestations**
Extraglandular disease occurs in approximately one-third of patients.
* **[[Vasculitis]]:** A prominent extraglandular complication.
* **Cutaneous Findings:** Can be associated with multiple lesions of primary cutaneous nodular amyloidosis and the development of glomeruloid hemangioma. 

#### Diagnosis and Criteria
Classically, the diagnosis is established when there is objective evidence of two out of the three following major criteria:
1. Xerophthalmia
2. Xerostomia
3. An associated autoimmune disorder, rheumatic disorder, or lymphoproliferative disorder

*Note: The absence of sicca symptoms or specific autoantibodies does not definitively exclude Sjögren syndrome, as some patients present with predominantly extraglandular disease.*

> [!warning] Diagram Alert
> flowchart depicting the diagnostic algorithm for Sjögren syndrome including clinical criteria, serology, and biopsy indications

#### Investigations
**Serology and Blood Tests**
* **Anti-Ro/SSA antibodies:** Present in approximately 80% of patients.
* **Anti-La/SSB antibodies:** Present in approximately 40% of patients.
* **Anti-fodrin antibodies:** IgA antibodies and IgG antibodies against alpha-fodrin (a major component of the eukaryotic membrane cytoskeleton) are detected in 88% and 64% of patients, respectively, in some study populations.
* **General Inflammatory Markers:** Elevated ESR (ESR), elevated [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP), and high titers of IgG, IgA, and IgM (hypergammaglobulinemia) are common.
* **Other tests:** [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|Rheumatoid factor]] is usually positive, and cryoglobulins may be demonstrated.

**Clinical & Histological Testing**
* **Schirmer test:** Used to diagnose and measure diminished glandular secretion from the lacrimal glands.
* **Labial salivary gland biopsy:** Regarded as the most definitive test. 
    * *Procedure:* Tissue is obtained from inside the lower lip.
    * *Histopathology:* Demonstrates a dense lymphocytic infiltrate with many plasma cells and fewer histiocytes forming aggregates within the minor salivary glands.
    * *Focus Score:* A positive biopsy typically shows more than one focus of 50 or more [[lymphocytes]] per 4 mm² of tissue.
    * *Early Stages:* Lymphoepithelial islands frequently predominate early in the disease process, while few lymphoid aggregates are present.

#### Differential Diagnosis

| Disease Entity | Key Differentiating Features |
| :--- | :--- |
| **Diffuse infiltrative lymphocytosis syndrome (DILS)** | Seen in [[HIV  AIDS\|HIV infection]]; features massive parotid enlargement, prominent renal/lung/GI manifestations, and a notably *low* frequency of autoantibodies. |
| **[[Sarcoidosis]]** | Can cause glandular enlargement and sicca symptoms; histology will show non-caseating granulomas rather than pure lymphocytic foci. |
| **[[Amyloidosis]]** | May infiltrate glands causing dysfunction; confirmed by Congo red stain and apple-green birefringence. |
| **[[Lymphoma]]** | Can present with gland enlargement; requires careful histologic analysis to rule out malignancy, especially since Sjögren patients have a higher baseline risk. |

> **Mnemonic for Sjögren Syndrome Diagnosis: "SICCA"**
> **S**alivary gland biopsy (Definitive test)
> **I**mmunoglobulins elevated (Hypergammaglobulinemia, Rheumatoid Factor)
> **C**onjunctivitis sicca (Xerophthalmia)
> **C**avity dryness (Xerostomia)
> **A**utoantibodies (Anti-Ro/SSA, Anti-La/SSB, Anti-fodrin)

#### Treatment and Management
Treatment has largely been symptomatic, though disease-modifying therapies are emerging.

**1. Symptomatic & Local Therapy**
* **Artificial lubricants:** Helpful for managing ocular, oral, nasal, and vaginal dryness.
* **Acid maltose lozenges:** Less expensive option that provides symptomatic relief, partially through mechanical stimulation of salivation.
* **Topical Immunomodulators:** Topical cyclosporine shows promise for local treatment, and topical human interferon can be utilized for oral lesions.
* **Heat Avoidance:** In hot climates, patients with impaired sweating must be strictly counseled to avoid [[heatstroke]].

**2. Systemic Pharmacologic Therapy**
* **Secretagogues:** Pilocarpine and cevimeline are helpful to stimulate salivation and may have a role in treating dry eyes. Pilocarpine (10 mg/day) improves subjective eye symptoms and rose bengal staining, though actual increases in tear production measured by the Schirmer test are not always substantiated.
* **Biologics:** Biologic TNF inhibitors (e.g., [[infliximab]]) show some promise for patients with severe systemic disease manifestations.
* **Gene Therapy:** Currently under investigation and shows promise in animal models.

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
