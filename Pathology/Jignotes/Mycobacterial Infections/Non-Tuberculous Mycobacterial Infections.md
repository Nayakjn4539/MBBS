---
status: pending
tags: []
subject: Pathology
topic: Mycobacterial Infections
up: 287
---

# Non-Tuberculous Mycobacterial Infections

### Non-Tuberculous Mycobacterial Infections (NTM)

Nontuberculous mycobacteria (NTM) refer to a diverse group of environmental mycobacteria that are distinct from the Mycobacterium tuberculosis complex and the highly fastidious [[Mycobacterium leprae]]. The prevalence of NTM disease has increased globally, emerging as a significant opportunistic and structural respiratory pathogen. 

#### Aetiology and Common Pathogens
Over 150 species of NTM exist, but human disease is predominantly caused by:
*   **Mycobacterium avium complex (MAC)**: The most frequent human pathogen in this group, comprising Mycobacterium avium, Mycobacterium intracellulare, and Mycobacterium chimaera.
*   **Mycobacterium abscessus complex**: A group of rapidly growing mycobacteria.
*   **Mycobacterium kansasii**.

#### Epidemiology and Transmission
*   **Environmental Reservoir**: NTM are ubiquitous in the environment, particularly residing in water and soil. 
*   **Transmission**: Usually acquired through environmental exposure (inhalation or ingestion) rather than human-to-human transmission.
*   *Exception*: Limited human-to-human transmission of NTM has been documented among patients with [[cystic fibrosis]].
*   **Biofilms**: NTM possess a strong tendency to form biofilms on medical devices, serving as a notable source of healthcare-associated infections.

#### Risk Factors and Host Vulnerability
Normal host defense mechanisms effectively prevent NTM infections in healthy individuals. Disease typically occurs in vulnerable populations with specific defects:

| Category | Associated Conditions / Factors |
| :--- | :--- |
| **Structural Lung Disease** | Cystic fibrosis, [[bronchiectasis]], primary ciliary dyskinesia, chronic obstructive pulmonary disease (COPD), [[pneumoconiosis]] |
| **Immunosuppression** | [[Human immunodeficiency virus]] (HIV) infection, [[organ transplantation]], therapy with [[Immunosuppressants\|TNF inhibitors]] |
| **Genetic Defects** | Inherited defects in IL-12/IFN-γ pathways, presence of anti-IFN-γ autoantibodies |

#### Clinical Presentations
The clinical spectrum of NTM varies based on the entry route and host immune status:
1.  **Chronic Pulmonary Disease**: The most common presentation, typically seen in patients with underlying lung damage. 
2.  **Disseminated Disease**: Classically observed in profoundly immunosuppressed individuals, especially those with advanced [[HIV  AIDS|HIV/AIDS]] and severe T-cell immunodeficiency.
3.  **Lymphadenitis**: Often presents as localized cervical lymphadenopathy in children.
4.  **Cutaneous Disease**: Commonly associated with rapidly growing mycobacteria following surgical procedures or trauma.

> [!warning] Diagram Alert
> Flowchart illustrating the divergent clinical pathways of NTM exposure based on host immune competence versus underlying structural lung disease

#### Clinicopathological Features of MAC Infection
The pathology of Mycobacterium avium complex (MAC) infection sharply contrasts depending on the host's immune competence:

**1. In Patients with Intact Immunity (Structural Lung Disease):**
*   **Clinical**: Productive cough, fever, and weight loss.
*   **Radiography**: Shows fibrocavitary lesions predominantly in the upper lobes, or multifocal clusters of small nodules representing nodular bronchiectasis.

**2. In Immunocompromised Patients (Advanced HIV/AIDS):**
*   **Clinical**: Characterized by widespread disseminated infections throughout the [[mononuclear phagocyte system]] (lungs, gastrointestinal tract, etc.). Presents with drenching night sweats, fever, and severe weight loss.
*   **Gross Pathology**: The liver, [[spleen]], and [[lymph nodes]] are massively enlarged. These organs may exhibit a distinctive yellowish pigmentation due to the massive accumulation of bacilli-laden macrophages.
*   **Microscopic Pathology (Hallmark)**: Tissues reveal abundant, swollen [[macrophages]] engorged with countless acid-fast bacilli (AFB). 
*   *Key Distinction*: Unlike classic tuberculosis, well-formed granulomas, lymphocytic infiltrates, and caseation necrosis (tissue destruction) are distinctly **rare** in profoundly immunocompromised hosts.

#### Laboratory Diagnosis
*   **Microscopy**: Organisms are visualized using special stains such as the[[National Tuberculosis Elimination Program|Ziehl-Neelsen stain]]] or Fite-Faraco stain, appearing as bright red acid-fast bacilli.
*   **Culture**: Can be isolated on standard mycobacterial media, though differentiation from *M. tuberculosis* relies on specific biochemical or molecular techniques.
*   **Molecular Diagnostics**: Advanced techniques like [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) and high-pressure liquid chromatography of mycolic acids are now heavily utilized to rapidly and accurately distinguish between specific NTM species (e.g., differentiating *M. avium* from *M. intracellulare* and *M. chimaera*).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
