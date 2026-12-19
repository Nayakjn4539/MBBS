---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 490
---

# Brucellosis

Brucellosis, also known as undulant fever, Malta fever, or Mediterranean fever, is a highly contagious, systemic zoonotic disease caused by species of the genus *[[Brucella]]*. It primarily affects domestic and feral animals, with humans acting as accidental hosts.

### Morphology and Characteristics of *Brucella*
*   **Gram Stain:** Small, gram-negative coccobacilli or short rods.
*   **Motility & Spores:** Non-motile, non-sporing, and unencapsulated.
*   **Respiration:** Strict aerobes (some species are capnophilic, requiring 5–10% $CO_2$).
*   **Lifestyle:** Facultative intracellular parasites capable of surviving and multiplying within host phagocytes and [[macrophages]].
*   **Virulence Factor:** Lipopolysaccharide (LPS) is the major virulence factor and cell wall antigen.

### Medically Important Species and Reservoirs

| Species | Natural Reservoir | Clinical Notes |
| :--- | :--- | :--- |
| *Brucella melitensis* | Sheep and goats | Most common globally and in India; causes the most severe human disease. |
| *Brucella abortus* | Cattle and buffaloes | Requires 5–10% $CO_2$ for initial growth. |
| *Brucella suis* | Pigs and hares | Causes severe systemic disease. |
| *Brucella canis* | Dogs | Occasional human infections. |

*Mnemonic for reservoirs: **M**y **S**heep **A**te **C**ows, **S**o **P**igs **C**an't **D**ance* (*Melitensis*-Sheep, *Abortus*-Cattle, *Suis*-Pigs, *Canis*-Dogs).

### Modes of Transmission
Humans acquire brucellosis through three primary routes:
1.  **Ingestion (Most Common):** Consumption of raw, unpasteurized milk, cheese, or other dairy products from infected animals.
2.  **Direct Contact:** Penetration of organisms through cuts, abrasions, or mucous membranes while handling infected animal tissues (occupational hazard for butchers, dairy farmers, and veterinarians).
3.  **Inhalation:** Inhalation of infectious aerosols (e.g., in abattoirs, shearing pens, or laboratories). Person-to-person transmission is extremely rare.

> [!warning] Diagram Alert
> Flowchart illustrating the transmission routes of Brucella from animal reservoirs (sheep, cattle, pigs) to human hosts via ingestion, direct contact, and inhalation.

### Pathogenesis
1.  **Entry and Dissemination:** *Brucella* enters the host and is transported via the lymphatic system to the regional [[lymph nodes]].
2.  **Intracellular Survival:** The bacteria are ingested by phagocytes but resist intracellular killing by inhibiting phagolysosome fusion.
3.  **Bacteremia and Systemic Spread:** They multiply inside the macrophages and spill over into the bloodstream, causing prolonged bacteremia.
4.  **Localization:** The organisms seed organs of the reticuloendothelial system, particularly the liver, [[spleen]], kidneys, bone marrow, and other lymph nodes, leading to granulomatous lesions and tissue damage.
5.  **Host Immune Response:** [[Cell Mediated Immunity]] (CMI) is key to controlling the infection. Activation of T-helper 1 cells produces interferon-gamma, which activates macrophages to kill the intracellular bacteria.

### Clinical Manifestations
The incubation period is highly variable, ranging from 5 days to several months. The presentation can be acute, subacute, or chronic.

*   **Classic Symptoms:** Insidious or abrupt onset of non-specific, flu-like symptoms.
    *   **Undulant fever:** A characteristic fever pattern that repeatedly rises and falls (undulates) if left untreated.
    *   Malaise, anorexia, headache, and severe back pains.
*   **Classic Triad of Brucellosis:**
    1.  [[Fever]] (often with profuse night sweats)
    2.  Arthralgia / [[Arthritis]]
    3.  Hepatosplenomegaly
*   **Cardiovascular and Systemic Involvement:** As a systemic infection, brucellosis can affect virtually any organ system. Cardiovascular complications, such as [[Infective Endocarditis|endocarditis]], can occur and represent a severe, potentially fatal manifestation. It may also involve the gastrointestinal, skeletal, and neurologic systems.

### Laboratory Diagnosis

#### 1. Culture (Definitive Diagnosis)
*   **Methods for detection of bacteraemia:** The most definitive method for diagnosing acute brucellosis. Multiple samples should be drawn during the pyrexial phase.
    *   **Castaneda's biphasic medium:** A special blood culture bottle containing both a solid agar slant and liquid broth. It eliminates the need for frequent subculturing, reducing the risk of contamination and laboratory-acquired infections.
    *   Cultures must be incubated aerobically at 37°C with 5–10% $CO_2$ for up to 4 to 8 weeks before being declared negative.
*   **Bone marrow culture:** Gives a higher yield than blood culture and often remains positive even after antibiotics are started.

#### 2. Serology (Antibody Detection)
Serological tests are the most widely used diagnostic tools due to the difficulty and danger of culturing the organism.
*   **Standard agglutination test (SAT):** A tube agglutination test detecting both IgM and IgG antibodies. A titer of $\ge$ 1:160 (and rising) indicates active infection.
*   **2-Mercaptoethanol test:** 2-Mercaptoethanol destroys IgM antibodies. This test specifically detects IgG, helping differentiate chronic infection from an acute one.
*   **Rose Bengal card test:** A rapid slide agglutination screening test.
*   **[[Enzyme-Linked Immunosorbent Assay|ELISA]]:** Highly sensitive and specific for detecting individual IgM and IgG [[immunoglobulins]].

#### 3. Molecular Methods
*   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Used for rapid and sensitive amplification of *Brucella* DNA from clinical specimens.

### Treatment
Because *Brucella* species are intracellular parasites, they are shielded from many antimicrobial agents. Prolonged combination therapy (generally for 6 weeks) is strictly required to eradicate the organism, prevent relapse, and reduce complications.

*   **First-Line Regimen:** [[Doxycycline]] combined with [[Rifampin]].
*   **Alternative Regimen:** Doxycycline combined with an aminoglycoside like [[Streptomycin]] or [[Gentamicin]].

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
