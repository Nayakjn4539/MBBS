---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 255
---

# Aspergillus terreus

### Overview of the Genus [[Aspergillus]]
Aspergillus species are ubiquitous filamentous molds commonly found in dust, soil, and decomposing organic matter. They act as opportunistic pathogens that rarely infect healthy hosts but can cause severe opportunistic mycoses in debilitated or immunocompromised individuals, such as those with [[neutropenia]], patients on [[Topical and Systemic Corticosteroids|corticosteroids]], or those receiving broad-spectrum antibacterial antibiotics. 

*(Note: Specific details regarding Aspergillus terreus are not present in the provided sources and should be independently verified. The sources primarily detail related species like [[Aspergillus fumigatus]], [[Aspergillus flavus]], and [[Aspergillus niger]]. The following notes integrate general Aspergillus data from the sources with external medical knowledge specific to Aspergillus terreus.)*

### Specific Features of Aspergillus terreus *(Not in sources)*
*   **Macroscopic Appearance:** Produces cinnamon-to-brown sandy colonies on culture media. 
*   **Microscopic Feature:** Uniquely produces aleurioconidia (accessory conidia) laterally on hyphae both *in vitro* and *in vivo*, which aids in rapid dissemination.
*   **Clinical Significance:** Known for causing refractory [[Aspergillosis|invasive aspergillosis]] with a higher propensity for hematogenous dissemination and a poorer prognosis compared to other species.
*   **Pharmacology Link:** It is the natural biological source of [[lovastatin]], a cholesterol-lowering drug.
*   **Treatment Resistance:** It is intrinsically resistant to [[Amphotericin B]], making rapid species identification critical for patient survival.

### General Morphology of Aspergillus Species
> [!warning] Diagram Alert
> microscopic appearance of Aspergillus showing septate hyphae with acute angle branching, conidiophore, vesicle, phialides, and conidia
*   **Hyphae:** Characterized by narrow, septate hyphae.
*   **Branching:** Exhibits characteristic V-shaped or acute angle dichotomous branching (branching at approximately 45-degree angles).
*   **Sporulation:** Reproduces via asexual spores called conidia.
*   **Fruiting Body Structure:** The conidiophore enlarges at the tip to form a vesicle, which is covered with flask-shaped phialides that bear long chains of conidia.

> **Mnemonic for Aspergillus morphology:**
> **A**spergillus has **A**cute **A**ngles and **A**erial conidia.

### Clinical Manifestations of Aspergillosis
Depending on the host's immune status, Aspergillus can cause a wide spectrum of localized and systemic diseases:

1.  **Pulmonary Aspergillosis** (Most common site):
    *   **Allergic bronchopulmonary aspergillosis (ABPA):** A hypersensitivity reaction often seen in patients with severe bronchial asthma or cystic fibrosis.
    *   **Aspergilloma (Fungal Ball):** A mass of hyphal tissue forming in pre-existing lung cavities (e.g., from prior [[tuberculosis]]).
    *   **Acute angio-invasive pulmonary aspergillosis:** Severe, often fatal invasive infection primarily in immunocompromised patients, with high potential for hematogenous dissemination.
2.  **Extrapulmonary Infections:**
    *   **Central Nervous System:** Cerebral aspergillosis manifesting as brain abscesses, hemorrhagic infarctions, or meningitis.
    *   **Cardiovascular:** [[Infective Endocarditis|Endocarditis]] (native or prosthetic valve) and [[pericarditis]].
    *   **ENT & Ocular:** Invasive sinusitis, maxillary fungal ball, [[otitis externa]], [[keratitis]], and endophthalmitis.
    *   **Skin & Nails:** Cutaneous aspergillosis (often at IV catheter sites in burn or neutropenic patients) and [[onychomycosis]].

### Laboratory Diagnosis

| Diagnostic Method | Findings / Characteristics |
| :--- | :--- |
| **[[Direct Microscopy]]** | Use of Potassium hydroxide preparation (KOH mount) or histopathological stains (e.g., Hematoxylin and Eosin stain, Gomori methenamine silver stain) reveals narrow, septate, acute-angle branching hyphae. |
| **Fungal Culture** | Grows readily as a mold on Sabouraud dextrose agar (SDA). Identification relies on macroscopic colony morphology and microscopic features using a Lactophenol cotton blue mount (LPCB mount). |
| **[[Streptococcus pyogenes#Antigen Detection\|Antigen Detection]]** | Enzyme-Linked Immunosorbent Assay (ELISA) detects Galactomannan antigen or Beta-D-Glucan in the patient's serum or urine, serving as an early marker for invasive disease. |

### Treatment
*   **Drug of Choice:** [[Voriconazole]] is the primary, most effective treatment for invasive aspergillosis. *(External Note: This is especially vital for Aspergillus terreus due to its absolute resistance to Amphotericin B).*
*   **Alternative Agents:** [[Amphotericin|Liposomal Amphotericin B]], [[Posaconazole]] (also highly indicated for prophylaxis), and [[Caspofungin]] (an Echinocandin active against Aspergillus species).
*   **Surgical Management:** Excision of fungal masses (e.g., aspergilloma) or debridement of necrotic tissue is often required to physically remove the bulk of the infection.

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
