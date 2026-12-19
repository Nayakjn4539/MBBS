---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 547
---

# Pneumonic Plague

### Etiology
*   **Causative Agent:** [[Yersinia pestis]].
*   **Morphology:** A small, pleomorphic, Gram-negative coccobacillus that is non-motile and encapsulated (in vivo).
*   **Characteristic Staining:** Exhibits distinct bipolar staining resulting in a classic safety pin appearance when stained with methylene blue, Wayson stain, or Giemsa stain.

### Epidemiology and Transmission
Pneumonic plague is the most virulent and highly infectious form of [[plague]]. Unlike bubonic plague, which relies on a flea vector, the pneumonic form can spread directly between humans.
*   **Primary Pneumonic Plague:** Acquired directly via inhalation of infective respiratory droplets (aerosols) from another human or animal suffering from the disease. 
*   **Secondary Pneumonic Plague:** Develops as a severe complication of bubonic plague or septicemic plague when the bacteria disseminate hematogenously from a bubo or the bloodstream into the pulmonary parenchyma.

### Pathogenesis
*   Following inhalation, Yersinia pestis bacilli are rapidly taken up by alveolar macrophages.
*   The organism possesses multiple [[Bacillus Anthracis#Virulence Factors|virulence factors]] to evade host defenses:
    *   **F1 antigen**: A proteinaceous polysaccharide capsule that exerts strong antiphagocytic effects.
    *   **Yop proteins**: Secreted directly into host cells via a type III secretion system to inhibit [[Phagocytosis|phagocytosis]] and block inflammatory signaling.
    *   **Pla protease**: A plasminogen activator that degrades complement and prevents blood clotting, facilitating rapid spread.
*   The unchecked multiplication of bacteria within the [[Anantomical development of lungs|lungs]] triggers massive [[tissue necrosis]] and acute inflammation, leading to a rapidly progressive hemorrhagic pneumonia.

### Clinical Features
The disease has an exceptionally rapid and fulminant course. 
*   **Incubation Period:** Extremely short, usually 2 to 3 days (can be as brief as a few hours).
*   **Signs and Symptoms:**
    *   Sudden onset of high [[fever]], severe chills, headache, and profound malaise.
    *   Rapidly developing respiratory symptoms: severe [[Common Respiratory symptoms#Dyspnea|dyspnea]], chest pain, and a highly productive cough.
    *   The sputum is initially watery but quickly becomes frankly bloody or rusty ([[Common Respiratory symptoms#Hemoptysis|hemoptysis]]) and purulent.
*   **Complications:** Progression to respiratory failure, [[Cyanosis in newborn|cyanosis]], and [[septic shock]].
*   **Prognosis:** Untreated pneumonic plague is virtually 100% fatal, often within 24 to 48 hours of symptom onset. 

### Laboratory Diagnosis

> [!warning] Diagram Alert
> Flowchart illustrating the sequential steps for the laboratory diagnosis of pneumonic plague from sample collection to pathogen confirmation

| Diagnostic Method | Details |
| :--- | :--- |
| **Specimen Collection** | Sputum, [[blood]], or bronchoalveolar lavage fluid. *Must be collected before initiating antibiotic therapy and handled under strict biosafety precautions.* |
| **Direct Microscopy** | - **Gram stain**: Shows pleomorphic Gram-negative coccobacilli alongside numerous polymorphonuclear leukocytes.<br>- **Special Stains**: Wayson stain or methylene blue stain prominently displays the safety pin appearance (bipolar staining). |
| **Antigen Detection** | Direct immunofluorescence (Direct-IF) assay uses fluorescently labeled [[monoclonal antibodies]] targeting the F-1 capsular antigen for rapid presumptive diagnosis. |
| **Culture** | - Grows on ordinary media like blood agar and chocolate agar. Colonies are non-hemolytic.<br>- MacConkey agar: Forms pale, non-lactose fermenting colonies.<br>- Selective media: CIN agar (Cefsulodin-Irgasan-Novobiocin).<br>- *Note: Optimum growth temperature is 27°C, but capsule formation occurs best at 37°C.* |
| **Molecular Diagnostics** | [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR) can rapidly detect specific virulence genes (e.g., genes for the F1 antigen or Pla protease). |
| **Serology** | Retrospective diagnosis can be made by detecting antibodies via [[Enzyme-Linked Immunosorbent Assay\|ELISA]] or passive hemagglutination test. |

### Treatment
Because of the potential for overwhelming [[Sepsis|septicemia]] and rapid death, empirical antibiotic therapy is a medical emergency and must be instituted immediately.

*   **First-line Agents:** [[Streptomycin]] is the traditional drug of choice. [[Gentamicin]] is a widely accepted and highly effective alternative.
*   **Alternative Agents:** [[Doxycycline]], tetracycline, or [[Fluroquinolones|fluoroquinolones]] (like [[ciprofloxacin]]).
*   **For Meningeal Involvement:** [[Chloramphenicol]] is preferred due to its excellent penetration into the [[cerebrospinal fluid]].
*   **Supportive Care:** Intensive care monitoring, mechanical ventilation for respiratory failure, and fluid resuscitation for septic shock.

*Mnemonic to remember first-line and alternative antibiotics for Pneumonic Plague:*
**S**udden **G**asping **D**emands **C**are
*   **S**treptomycin
*   **G**entamicin
*   **D**oxycycline
*   **C**iprofloxacin / **C**hloramphenicol 

### Prevention and Prophylaxis
*   **Patient Isolation:** Strict respiratory isolation (droplet precautions) is mandatory until the patient has received at least 48 hours of effective antibiotic therapy and demonstrates clinical improvement.
*   **Chemoprophylaxis:** All close contacts of a patient with pneumonic plague should receive prophylactic oral doxycycline, tetracycline, or ciprofloxacin for 7 days.
*   **Vaccination:** A formalin-killed vaccine (Haffkine's vaccine) exists but is only indicated for high-risk occupational personnel. Importantly, the vaccine may reduce the severity of bubonic plague but is **not** effective in preventing pneumonic plague.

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
