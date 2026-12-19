---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 224
---

# CDC guidelines for AIDS

### CDC Classification System for HIV/AIDS

The Centers for Disease Control and Prevention (CDC) devised a revised classification system in 1993 to stage [[Human Immunodeficiency Virus]] ([[HIV  AIDS|HIV]]) infections. This system is crucial for tracking the HIV epidemic, guiding clinical management, and determining the prognosis of the patient. 

The CDC classification system categorizes HIV infection into nine distinct stages based on two primary parameters:
1.  **CD4 T cell count**: A quantitative measure of the patient's immune status.
2.  **Clinical conditions**: The presence or absence of specific symptomatic diseases associated with the infection.

According to the CDC guidelines, a patient has officially progressed to end-stage [[Acquired Immunodeficiency Syndrome]] ([[AIDS]]) when:
*   The CD4 T cell count falls strictly below **200 cells/μL**.
*   **OR** the patient develops one or more **AIDS-defining illnesses**, regardless of the CD4 T cell count.

> [!warning] Diagram Alert
> flowchart showing the progression from asymptomatic HIV infection to AIDS, highlighting the continuous drop in CD4 T cell count and the corresponding onset of specific opportunistic infections

---

### AIDS-Defining Illnesses

The transition from asymptomatic HIV infection to AIDS is not sudden but occurs as a continuum of clinical states. As the immune system weakens, patients suffer from multiple recurrent bouts of infections and specific cancers. These [[AIDS#Opportunistic Infections|opportunistic infections]] and [[Xeroderma Pigmentosum#Malignancies|malignancies]] are collectively recognized as AIDS-defining illnesses.

#### Table 1: Major Opportunistic Infections in AIDS
| Pathogen Category | Specific Organism | Classic Clinical Manifestation |
| :--- | :--- | :--- |
| **Fungal** | Pneumocystis jiroveci | Pneumocystis pneumonia (most common opportunistic lung infection) |
| | [[Candida albicans]] | Esophageal candidiasis (spreads from oral thrush) |
| | [[Cryptococcus neoformans]] | [[Cryptococcal meningitis]] |
| | [[Histoplasma capsulatum]] | Disseminated histoplasmosis |
| **Viral** | [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] ([[Cytomegalovirus\|CMV]]) | CMV retinitis (leading to blindness), CMV colitis, [[Rabies\|encephalitis]] |
| | [[Herpes simplex virus]] ([[HSV Infection\|HSV]]) | Chronic, extensive, and recurrent mucocutaneous ulcers |
| | JC virus | [[Progressive multifocal leukoencephalopathy]] (PML) |
| **Bacterial** | [[Mycobacterium tuberculosis]] | [[Tuberculosis#Pulmonary Tuberculosis\|Pulmonary tuberculosis]] or [[Tuberculosis#Extrapulmonary Tuberculosis\|extrapulmonary tuberculosis]] |
| | Mycobacterium avium complex (MAC) | Disseminated MAC disease |
| **Protozoal** | [[Toxoplasma gondii]] | [[Toxoplasmosis]] of the [[central nervous system]] |
| | Cryptosporidium parvum | Chronic intestinal cryptosporidiosis (severe watery diarrhea) |

#### Table 2: AIDS-Defining Malignancies and Systemic Conditions
| Category | Specific Condition | Associated Pathogen / Mechanism |
| :--- | :--- | :--- |
| **Malignancies** | [[Kaposi sarcoma]] | Human herpesvirus 8 (HHV-8) |
| | [[Primary CNS lymphoma]] | [[Epstein-Barr virus]] ([[Epstein-Barr Virus\|EBV]]) |
| | Body cavity lymphoma | HHV-8 |
| | Cervical carcinoma (invasive) | [[Human Papilloma Virus\|Human papillomavirus]] (HPV) |
| **Neurological** | HIV encephalopathy | Direct damage by HIV in microglia, leading to severe dementia |
| **Systemic** | Wasting syndrome | Induced by [[Cytokines\|cytokines]] (e.g., tumor necrosis factor) from infected [[macrophages]] |

---

### Pathogenesis and CD4+ Depletion in AIDS

The diagnostic threshold of a CD4 T cell count < 200 cells/μL correlates directly with the collapse of the host's immune competence. This progressive immunodeficiency is driven by several interacting factors:

*   **Direct Viral Toxicity:** Replication and release of mature virions result in direct cytolysis and death of CD4+ T cells.
*   **Progenitor Cell Destruction:** HIV infects T-cell precursors in the lymphoid organs and bone marrow, gradually destroying the host's capacity to generate new [[lymphocytes]].
*   **Viral Tropism Shift:** As the disease progresses, there is often a transition from CCR5-tropic virus variants to more rapidly multiplying, highly cytocidal CXCR4-tropic virus variants.
*   **Immune Evasion:** Rapid mutation by the error-prone [[reverse transcriptase]] enzyme leads to the accumulation of viral mutants that can escape recognition by existing humoral antibodies and cytotoxic T lymphocytes.

---

### Mnemonic for Major AIDS-Defining Illnesses

To easily recall the most prominent **AIDS-defining conditions**, use the mnemonic **"CHIMP TCK"** (Chimp Tick):

*   **C** - Cryptococcus neoformans / Cytomegalovirus
*   **H** - Histoplasma capsulatum / Herpes simplex virus
*   **I** - Invasive cervical carcinoma
*   **M** - Mycobacterium tuberculosis / Mycobacterium avium complex
*   **P** - Pneumocystis jiroveci / Progressive multifocal leukoencephalopathy
*   **T** - Toxoplasma gondii
*   **C** - Candida albicans (esophageal)
*   **K** - Kaposi sarcoma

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
