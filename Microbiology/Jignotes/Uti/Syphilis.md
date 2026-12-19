---
status: pending
tags: []
subject: Microbiology
topic: Uti
up: 597
Date: 2026-09-12
Time: 10:55
video link:
---
# Syphilis

### Etiology and Agent Characteristics

- **Pathogen**: Caused by [[Treponema pallidum]], a thin, flexible, spirally coiled spirochete.
- **Microbiology**: It is an extremely fastidious and fragile organism that cannot be cultured in cell-free systems and is highly sensitive to disinfectants, heat, and drying.
- **Visualization**: Due to its thinness, it cannot be observed by conventional light microscopy. It requires dark ground microscopy or immunofluorescent techniques for visualization.
- **Cell Wall**: Uniquely, it lacks typical lipopolysaccharide (LPS) or endotoxin in the outer leaflet of its outer membrane. It relies heavily on antigenic variation of its surface proteins for immune evasion.

### Transmission

- **Sexual Contact**: The primary mode of transmission, typically through micro-abrasions in the skin or mucous membranes during intercourse.
- **Transplacental**: Transmission from an infected mother to her fetus across the placenta.
- **Bloodborne**: Through shared needles or contaminated blood products.

### Pathogenesis and Clinical Stages

_Mnemonic to remember the clinical progression:_ **P**lease **S**ave **L**ittle **T**immy
(**P**rimary, **S**econdary, **L**atent, **T**ertiary)

#### 1. Primary Syphilis

- **Incubation**: Averages about 3 weeks, but ranges from 2 to 10 weeks.
- **Clinical Presentation**: The hallmark lesion is the chancre, which presents as a firm, raised, red, and characteristically **painless ulcer**.
- **Location**: Commonly found at the site of inoculation, such as the penis, labia, or [[vagina]].
- **Progression**: The chancre heals spontaneously even without treatment, but the spirochetes continue to spread systemically via the lymphatics and bloodstream.

#### 2. Secondary Syphilis

- **Onset**: Develops several weeks (up to 10–24 weeks) after the primary stage.
- **Skin and Mucosal Lesions**:
  - A widespread, red maculopapular rash that characteristically involves the palms and soles.
  - Condylomata lata: Pale, moist, flat papules that appear in warm, moist intertriginous areas (e.g., the anogenital region, armpits, and mouth).
- **Infectivity**: Both primary and secondary lesions teem with Treponema pallidum and are extremely infectious.
- **Systemic Symptoms**: May be accompanied by multiorgan involvement leading to hepatitis, meningitis, nephritis, or chorioretinitis. Lesions heal spontaneously, moving the disease into latency.

#### 3. Latent Syphilis

- **Clinical Picture**: An asymptomatic period characterized by the absence of clinical signs, though the organism remains present in a latent state.
- **Duration**: Can persist for many years, ranging from 3 to 30 years.

#### 4. Tertiary Syphilis

- **Onset**: Occurs in approximately 40% of untreated individuals after a prolonged latent period.
- **Clinical Manifestations**:
  - **Nervous System**: Progressive degeneration leading to [[neurosyphilis]].
  - **Cardiovascular System**: Vascular lesions, most notably ascending aortic aneurysms.
  - **Gummas**: Destructive, localized granulomatous lesions that can cause extensive tissue damage in the liver, skin, bones, and cartilage.

#### 5. Congenital Syphilis

- Occurs when a mother with active syphilis passes the infection to her developing fetus.
- It can result in stillbirth, profound neurological and structural abnormalities, and systemic disease in the newborn.

### Laboratory Diagnosis

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for syphilis, starting from initial screening with non-treponemal tests to confirmation with specific treponemal tests

#### Direct Microscopic Visualization

- **Specimen**: Exudates scraped from active lesions like primary chancres or condylomata lata.
- **Technique**: Standard light microscopy cannot be used. Diagnosis requires dark ground microscopy (DGM) or phase contrast microscopy to visualize the slender, flexible, spirally coiled bacilli exhibiting characteristic motility.
- **Immunofluorescence**: Direct immunofluorescence staining using fluorescent-tagged antibodies can also confirm the pathogen directly in clinical samples.

#### Serological Tests

_Because the organism cannot be cultured routinely, serology is the mainstay of syphilis diagnosis. A two-stage testing process is recommended._

| Test Category                        | Examples                                                                                                            | Target and Principle                                                                                                            | Clinical Utility and Limitations                                                                                                                                                                                                                                                                                                                                                   |
| :----------------------------------- | :------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Non-treponemal Tests** (Screening) | [[Syphilis\|VDRL]] (Venereal Disease Research Laboratory), RPR (Rapid Plasma Reagin), USR, TRUST | Detects anticardiolipin antibodies (reaginic antibodies) produced in response to host lipid damage caused by the infection. | **Utility:** Excellent for initial screening and monitoring treatment response (titers fall with successful therapy).<br>**Limitations:** Prone to biological false positive reactions (e.g., from pregnancy, viral infections, autoimmune diseases). Can also present a false-negative prozone phenomenon if antibody titers are excessively high in the secondary stage. |
| **Treponemal Tests** (Confirmatory)  | FTA-ABS (Fluorescent Treponemal Antibody Absorption), TPHA, TPPA, EIA                                        | Detects specific antibodies directed explicitly against Treponema pallidum antigens.                                        | **Utility:** High specificity (up to 100%) makes them ideal for confirming positive non-treponemal screening tests.<br>**Limitations:** Once positive, they generally remain positive for life and cannot be used to monitor the success of treatment or distinguish active from past treated infections.                                                                          |

### Treatment

- The absolute drug of choice for all stages of syphilis is [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]] (specifically Penicillin G).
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
