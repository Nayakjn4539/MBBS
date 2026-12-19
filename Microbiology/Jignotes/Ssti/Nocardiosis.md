---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 577
---
# Nocardiosis

### Etiological Agent and General Properties

Nocardiosis is primarily caused by species of the genus *Nocardia*, prominently including Nocardia asteroides and Nocardia brasiliensis. 

**Key Characteristics:**
*   **Morphology:** Gram-positive branching filamentous bacilli (width 0.5–1 µm). They form a mycelial network of branching filaments but are true bacteria.
*   **Staining:** Partially acid-fast bacilli (demonstrated using a modified acid-fast stain with 1% sulfuric acid as the decolorizer, known as the Kinyoun method).
*   **Oxygen Requirement:** Obligate aerobes.
*   **Habitat:** Environmental saprophytes found ubiquitously in soil, water, and sewage.

> [!warning] Diagram Alert
> Microscopic appearance of Nocardia showing Gram-positive, branching, filamentous bacilli and partially acid-fast red filaments against a blue background

### Epidemiology and Risk Factors

*   **Mode of Transmission:** Strictly exogenous. It is not transmitted from person to person.
    *   **Transcutaneous inoculation:** Leads to cutaneous and subcutaneous manifestations (e.g., Actinomycetoma).
    *   **Inhalation:** Leads to pulmonary nocardiosis.
*   **Host Immunity:** Highly dependent on [[Cell Mediated Immunity]]. Therefore, it predominantly acts as an opportunistic pathogen.
*   **High-Risk Populations:** Individuals with lowered immunity, such as those with [[HIV  AIDS|HIV/AIDS]], [[organ transplantation]], [[tuberculosis]], hematological malignancies, or patients undergoing long-term corticosteroid therapy. Healthy individuals can occasionally acquire cutaneous forms via trauma.

### Pathogenesis

*Nocardia* species can survive within [[Leukocyte Classification#Neutrophils|neutrophils]] through several evasion mechanisms:
1.  **Neutralization of oxidants** produced by the host.
2.  **Prevention of phagosome-lysosome fusion**.
3.  **Prevention of phagosome acidification**.

The characteristic tissue response is an abscess featuring extensive neutrophil infiltration and prominent [[Tissue Necrosis|necrosis]], surrounded by granulation tissue. 

### Clinical Manifestations

#### 1. Cutaneous and Subcutaneous Nocardiosis (SSTI Focus)
Resulting from direct traumatic implantation of the bacteria into the skin. It can affect immunocompetent hosts. 
*   **Superficial Infections:** Manifests as [[cellulitis]], localized skin abscesses, or nodular lymphangitis (which mimics sporotrichoid lesions).
*   **Actinomycetoma (Mycetoma):** A chronic granulomatous condition primarily affecting the subcutaneous tissues of the feet and hands. 
    *   **Clinical Triad:** Subcutaneous nodular swelling, multiple discharging sinuses, and discharge containing granules.
    *   **Granules:** Typically soft, lobulated, and white to yellow in color.
    *   **Complications:** High tendency to spread to adjacent bones, creating osteolytic lesions.

#### 2. Pulmonary Nocardiosis
*   Usually presents as a subacute lobar pneumonia with thick, purulent sputum.
*   Can spread directly to adjacent tissues, causing [[pericarditis]], mediastinitis, tracheitis, and empyema.
*   Associated with progressive cavitation in the lungs.

#### 3. Extrapulmonary (Disseminated) Nocardiosis
*   Dissemination occurs via the bloodstream in about half of the pulmonary cases.
*   **Brain:** The most common secondary site, presenting as single or multiple subacute, multiloculated brain abscesses (usually supratentorial). Meningitis is rare.
*   **Other sites:** Spread can also involve the kidneys, bones, muscle, and skin.

### Laboratory Diagnosis

#### Specimen Collection
*   Discharge containing granules (collected via sterile gauze or expressing sinuses).
*   Sputum, bronchoalveolar lavage, tissue biopsies, or [[cerebrospinal fluid]] (CSF).

#### Direct Microscopy
*   **Gram Stain (Brown-Brenn modification):** Reveals irregularly stained, beaded Gram-positive branching bacilli.
*   **Modified Acid-Fast Stain (Kinyoun Method):** Organisms appear as red, branching, filamentous bacilli, confirming their partially acid-fast nature.
*   **Granule Examination:** Crushed granules observed under a microscope show microcolonies composed of branching filaments. Histopathology (H&E stain) demonstrates a multilobulated structure with a sun-ray appearance.

#### Culture
*   **Media:** Readily grow on brain heart infusion agar and Sabouraud dextrose agar (SDA) without antibiotics.
*   **Appearance:** Incubation at 37°C for 2 days to 2 weeks yields creamy, wrinkled colonies. They often produce orange or pink carotenoid-like pigments and have a firm adherence to the agar. They may display aerial growth resembling a "cotton wool ball".
*   **Paraffin Bait Technique:** Specifically isolates *Nocardia* from mixed samples since it can utilize paraffin as a sole carbon source.

### Treatment and Management

*   **Primary Antimicrobial Therapy:** The drug of choice is [[Cotrimoxazole]] (Trimethoprim-sulfamethoxazole) or high-dose [[sulfonamides]].
*   **Alternative Therapies:** If the strain is resistant, [[amikacin]], [[imipenem]], ceftriaxone, or [[minocycline]] may be used based on susceptibility testing.
*   **Duration of Therapy:** 
    *   2 months for uncomplicated cellulitis and lymphocutaneous syndrome.
    *   6–12 months for pulmonary nocardiosis, extrapulmonary nocardiosis, and actinomycetoma to prevent relapse.
*   **Surgical Management:** Aspiration, surgical drainage, or excision of [[abscesses]] and extensive necrotic tissue is often essential to limit the spread of infection.

### Differential Comparison: Nocardia vs. Actinomyces

| Feature | Nocardia species | Actinomyces species |
| :--- | :--- | :--- |
| **Acid-Fastness** | Partially acid-fast | Non-acid-fast |
| **Oxygen Requirement**| Obligate aerobe | Obligate anaerobe |
| **Habitat** | Soil saprophyte | Normal human flora (oral, GI) |
| **Source of Infection**| Exogenous | Endogenous |
| **Granules** | Soft, white-yellow | Hard, non-emulsifiable sulfur granules |
| **Drug of Choice** | Cotrimoxazole | [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]] |

---
**Mnemonic to Remember Nocardia:**
**NOCARDIA**
**N**aturally found in soil
**O**bligate aerobe
**C**otrimoxazole (Treatment of choice)
**A**cid-fast (Partially)
**R**espiratory / **R**ay-fungus appearance (Actinomycetoma)
**D**isseminates to the brain
**I**mmunocompromised individuals primarily affected
**A**bscess formation (Brain, Lungs, Skin)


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
