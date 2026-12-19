---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 545
---

# Staphylococcal Pneumonia

### Etiology and Microbiological Characteristics
**Staphylococcal pneumonia** is a severe infection of the pulmonary parenchyma primarily caused by [[Staphylococcus aureus]]. 

*   **Morphology:** Gram-positive cocci that typically arrange in irregular, grape-like clusters.
*   **Culture:** Grows on enriched media like blood agar, forming characteristic golden-yellow, beta-hemolytic colonies. It can also be selectively isolated on Mannitol salt agar, where it ferments [[mannitol]] and turns the medium yellow.
*   **Biochemical Properties:** It is a facultative anaerobe. It yields a positive [[Biochemical Tests for bacterial Identification#Catalase Test|catalase test]] (differentiating it from streptococci) and a positive coagulase test (differentiating it from coagulase-negative staphylococci like Staphylococcus epidermidis).

### Epidemiology and Risk Factors
Staphylococcus aureus can cause both community-acquired pneumonia and [[nosocomial infections]]. Key risk factors and epidemiological settings include:

*   **Post-Viral Infection:** Staphylococcal pneumonia is a classic, severe complication of a preceding upper or middle respiratory viral infection, most notably following an [[influenza virus]] infection.
*   **Healthcare Settings:** It is the most common etiologic agent for Hospital-Acquired Pneumonia (HAP) and Ventilator-Associated Pneumonia (VAP).
*   **Cystic Fibrosis:** It is the most frequent cause of pneumonia in pediatric patients suffering from [[cystic fibrosis]].
*   **Immunocompromise & Debilitation:** Increased risk in the elderly, patients with chronic lung disease, those on prolonged antibiotic therapy, or those with impaired host defenses.
*   **Community Outbreaks:** Community-Acquired MRSA (CA-MRSA) usually infects younger, otherwise healthy individuals and can cause a rapidly progressing, necrotizing community pneumonia. 

### Pathogenesis and Virulence Factors
The clinical outcome of the infection is determined by the specific [[Bacillus Anthracis#Virulence Factors|virulence factors]] of the infecting strain:

*   **Panton-Valentine leukocidin (PVL):** A powerful, pore-forming toxin that selectively lyses polymorphonuclear neutrophils (PMNs). It is predominantly produced by CA-MRSA strains and is the main driver of severe necrotizing pneumonia.
*   **Cytolytic Exotoxins (Hemolysins):** Alpha, beta, gamma, and delta toxins attack mammalian cell membranes, causing osmotic lysis and massive tissue damage.
*   **Protein A:** Found in the bacterial cell wall, it binds to the Fc moiety of [[IgG]] (IgG), exerting a potent anti-opsonic and antiphagocytic effect.
*   **Enzymes:** Coagulase forms localized clots that restrict access of host immune cells, while hyaluronidase aids in the dissemination of bacteria through tissues.

### Clinical Features and Complications
Staphylococcal pneumonia presents acutely and can be highly destructive to the lung architecture. 

*   **Classic Symptoms:** High fever, shaking chills, productive cough with purulent or bloody sputum, and severe [[Respiratory distress syndrome|respiratory distress]].
*   **Tissue Necrosis:** Characteristically causes a necrotizing pneumonia with the formation of lung abscesses.
*   **Pneumatocele Formation:** In neonates and young children, it is the most common cause of a pneumatocele (thin-walled, shaggy cavities in the lungs).
*   **Pleural Complications:** High risk of developing empyema and [[pneumothorax]].
*   **Dissemination:** Can progress to bacteremia or [[Sepsis|septicemia]], leading to metastatic infections like [[septic arthritis]], [[Infective Endocarditis|endocarditis]], or osteomyelitis.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of S. aureus from viral upper respiratory infection to secondary staphylococcal necrotizing pneumonia and subsequent pneumatocele formation

### Laboratory Diagnosis
Immediate and accurate diagnostic testing is critical given the rapid progression of the disease.

1.  **Specimen Collection:** Samples may include sputum, tracheal aspirate, bronchoalveolar lavage (BAL), or [[pleural fluid]]. Blood cultures should also be obtained due to the high risk of bacteremia.
2.  **Direct Microscopy:** A Gram stain of high-quality sputum will reveal abundant polymorphonuclear leukocytes (pus cells) alongside Gram-positive cocci arranged in grape-like clusters.
3.  **Culture:** 
    *   Inoculation on blood agar under aerobic conditions yields large, opaque, golden-yellow colonies with a surrounding zone of beta-hemolysis.
    *   Selective culture on Mannitol salt agar produces yellow colonies, confirming mannitol fermentation.
4.  **Biochemical Identification:**
    *   Catalase test: Positive.
    *   Coagulase test (tube or slide method): Positive.
5.  **Antimicrobial Susceptibility Testing:** Crucial for identifying Methicillin-Resistant Staphylococcus aureus (MRSA) strains via Kirby-Bauer disk diffusion method (using a cefoxitin disk) or molecular tests detecting the *mecA* gene.

### Treatment and Management
Empiric therapy must be started immediately, but definitive treatment depends on the antibiotic susceptibility profile.

| Susceptibility Profile | Recommended Antimicrobial Therapy |
| :--- | :--- |
| **Methicillin-Susceptible S. aureus (MSSA)** | **First-line:** Beta-lactamase resistant penicillins (e.g., Nafcillin, Oxacillin). <br> **Alternatives:** First-generation cephalosporins (e.g., Cefazolin) or Amoxicillin/clavulanate. |
| **Methicillin-Resistant S. aureus (MRSA)** (Hospital-Acquired or Severe Community-Acquired) | **First-line:** [[Vancomycin]] or [[Linezolid]]. <br> **Alternatives:** [[Teicoplanin]] or Quinupristin-dalfopristin. |
| **Mild/Moderate CA-MRSA** | Oral options include Trimethoprim/sulfamethoxazole or [[Doxycycline]]. |

*Note: Antibiotics such as regular [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] are largely ineffective because nearly all S. aureus isolates produce beta-lactamase.*

### Mnemonics
To remember the key biochemical features of *S. aureus*: **"S. AUREUS"**
**S** - Staphylococcus (clusters)
**A** - Alpha toxin (and other hemolysins)
**U** - Usual flora of nares/skin
**R** - Respiratory pathogen (especially post-influenza)
**E** - [[Clostridium Perfringens#Enterotoxin|Enterotoxin]] (also produces TSST-1 and PVL)
**U** - Urease positive
**S** - Solid yellow colonies on Mannitol salt agar (Coagulase and Catalase positive)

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
