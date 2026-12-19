---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 599
---


# Salmonella Enterocolitis ([[Enteric Fever]])

Enteric fever (also known as [[typhoid fever]] or bilious fever) is an acute systemic infection primarily caused by the Gram-negative bacillus **Salmonella typhi** and **Salmonella paratyphi**. Another species, **Salmonella typhimurium**, is typically responsible for causing [[food poisoning]]. The severity and extent of the clinical disease depend heavily on the specific bacterial type and strain. 

### Aetiology and Antigenic Structure
Salmonella species possess specific protective antigens that promote host tissue destruction and evade immune responses.

| Antigen Type | Location/Source | Characteristics |
| :--- | :--- | :--- |
| **O antigen** | Bacterial cell wall | Heat-stable lipopolysaccharide (LPS); represents the somatic antigen. |
| **H antigen** | Bacterial flagella | Derived from structural proteins; responsible for motility. |
| **Vi antigen** | Bacterial capsule | Polysaccharide capsular antigen associated with virulence; found on the surface of freshly isolated strains. |

### Pathogenesis

The pathogenesis of enteric fever involves a sequential spread of the bacteria from the gut to the systemic circulation and subsequent localization in various organs.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of enteric fever from oral ingestion of bacilli to systemic dissemination and organ localization

1. **Ingestion**: Typhoid bacilli are ingested through contaminated food or water.
2. **Incubation**: An initial asymptomatic [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] of approximately 2 weeks occurs.
3. **Invasion**: The bacilli invade the lymphoid follicles and **Peyer's patches** of the small intestine where they proliferate.
4. **Dissemination**: The bacteria invade the bloodstream, causing **bacteraemia**. This stage correlates with the onset of characteristic clinical features like continuous fever and skin manifestations.
5. **Organ Localization**: The bacilli eventually localize in multiple organs, producing specific regional lesions:
   *   **Intestinal lymphoid tissue**: Produces typhoid intestinal lesions.
   *   **Mesenteric lymph nodes**: Leads to haemorrhagic lymphadenitis.
   *   **Liver**: Causes foci of parenchymal necrosis known as **typhoid nodules**.
   *   **Gall bladder**: Produces typhoid cholecystitis.
   *   **[[Spleen]]**: Results in splenic reactive hyperplasia.

### Morphologic Features

#### 1. Intestinal Lesions
The intestinal manifestations are the classic hallmark of the disease, primarily affecting the **terminal ileum**, though lesions may also extend into the jejunum and colon.

*   **Gross Pathology**:
    *   **Peyer's patches** become enlarged and develop **oval typhoid ulcers**.
    *   *Key Feature*: The long axis of these ulcers runs **along the length of the bowel** (longitudinal), which contrasts with tuberculous ulcers that are transverse.
    *   The base of the ulcer appears black due to the presence of sloughed mucosa.
    *   The margins are slightly raised secondary to inflammatory oedema and cellular proliferation.
    *   **Healing**: There is never significant fibrosis; hence, fibrous stenosis or strictures seldom occur in healed typhoid lesions.
*   **Microscopic Pathology**:
    *   Marked hyperaemia and oedema.
    *   Cellular proliferation predominantly consists of **phagocytic histiocytes** (macrophages), [[lymphocytes]], and plasma cells.
    *   **Typhoid cells**: Macrophages aggregate to form these cells, which exhibit a prominent and characteristic **erythrophagocytosis** (engulfment of red blood cells).
    *   *Diagnostic Clue*: Despite being an acute inflammation, **[[Leukocyte Classification#Neutrophils|neutrophils]] are invariably absent** in the cellular infiltrate.

#### 2. Extra-intestinal Lesions
*   **[[Lymph Nodes]]**: Regional draining lymph nodes are invariably enlarged and show reactive hyperplasia.
*   **Liver**: Exhibits focal hepatocytic necrosis with the replacement of parenchyma by characteristic macrophage aggregates called **typhoid nodules**.

### Clinical Features
*   Continuous rise in temperature (step-ladder pattern).
*   Appearance of **rose spots** on the skin.

### Laboratory Diagnosis

#### 1. Haematological Findings
*   The peripheral blood reflects the tissue histology: there is **leucopenia** with **[[neutropenia]]** and a **relative lymphocytosis**.
*   Rarely, [[Drug Induced Thrombocytopenia|thrombocytopenia]] may also be observed.

#### 2. Microbiological and Serological Tests
The timing of sample collection is critical for the accurate diagnosis of Salmonella infection.

| Week of Fever | Recommended Diagnostic Test | Clinical Significance |
| :--- | :--- | :--- |
| **First Week** | **[[Methods for detection of bacteraemia\|Blood culture]]** | Isolates *[[Gram Negative Bacilli infections#Salmonella species\|Salmonella species]]* during the active bacteraemia phase. |
| **Second Week** | **Widal test** & **Stool culture** | Widal test (a serological test demonstrating agglutinating antibodies against O and H antigens) becomes positive. Peak titres are seen by the end of the third week. |
| **Third Week** | **Urine culture** & **Stool culture** | Organisms are shed in excreta as the disease localizes in the gall bladder and lymphoid tissues. |

> **Mnemonic for Diagnostic Timeline:** **BASU**
> **B**lood culture (Week 1)
> **A**gglutination test / Widal (Week 2 onwards)
> **S**tool culture (Week 2-3)
> **U**rine culture (Week 2-3)

> **Mnemonic for Typhoid Ulcer Orientation:** 
> **T**yphoid ulcers **T**rack the **T**ract (Longitudinal/parallel to the long axis of the bowel).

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
