---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 120
---

# Streptococcus Agalactiae

### Classification and Morphology
Streptococcus agalactiae, commonly known as Group B Streptococcus (GBS), is an important bacterial pathogen primarily affecting neonates and immunocompromised adults.
*   **Gram Staining**: It appears as Gram-positive cocci arranged in short chains or pairs.
*   **Classification**: Belongs to Lancefield group B based on the specific cell wall carbohydrate antigen.
*   **Hemolysis**: Produces a narrow zone of beta-hemolysis on blood agar.
*   **Structure**: It is a capsulated organism with nine recognized capsular serotypes (Ia, Ib, II, III, IV, V, VI, VII, VIII). Serotype III is the most common cause of neonatal meningitis.

> [!warning] Diagram Alert
> Microscopic appearance of Streptococcus agalactiae showing Gram-positive cocci in short chains

### Habitat and Transmission
*   **Normal Flora**: It is a commensal residing in the female genital tract (vagina) and the lower gastrointestinal tract of healthy humans.
*   **Transmission**: 
    *   **Vertical transmission**: Infection is typically acquired by the neonate through the infected birth canal during delivery.
    *   **Endogenous infection**: Can cause disease in adults when the anatomical barrier is breached or immunity is low.

### Virulence Factors
*   **Capsular Polysaccharide**: The principal virulence factor that inhibits [[Phagocytosis|phagocytosis]] by host immune cells.
*   **CAMP Factor**: A peptide that acts synergistically with the beta-lysin of *[[Staphylococcus aureus]]* to produce enhanced hemolysis.

### Clinical Manifestations

#### Neonatal Infections
Streptococcus agalactiae is the most common cause of neonatal meningitis and [[neonatal sepsis]]. 
*   **Early-onset disease**: Occurs within the first week of life (usually within 24-48 hours). It is acquired intrapartum and presents as [[pneumonia]], [[Sepsis|septicemia]], and meningitis.
*   **Late-onset disease**: Occurs between 1 week to 3 months of age. It is acquired postnatally (from the mother or environment) and primarily presents as purulent meningitis and bacteremia.

#### Adult Infections
Infections in adults usually occur in pregnant women, the elderly, or immunocompromised patients (e.g., diabetics).
*   **Pregnancy-related**: [[Puerperal sepsis]], chorioamnionitis, and [[Treatment of Urinary Tract Infections|urinary tract infections]].
*   **Non-pregnancy related**: [[Cellulitis]], soft tissue infections (e.g., infected diabetic skin ulcers), pneumonia, and [[infective endocarditis]].

### Laboratory Diagnosis

| Test Category | Features / Findings |
| :--- | :--- |
| **Specimens** | [[Cerebrospinal fluid]] ([[Organization Of Nervous System\|CSF]]), blood, vaginal swab, rectal swab, pus, or sputum depending on the clinical presentation. |
| **Direct Microscopy** | [[Staining techniques - Gram staining#Gram Staining\|Gram staining]] of CSF or pus reveals Gram-positive cocci in short chains alongside polymorphonuclear leukocytes (pus cells). |
| **Culture** | Specimens are cultured on blood agar and incubated at 37°C. They produce relatively large colonies surrounded by a narrow zone of beta-hemolysis. |
| **Antigen Detection** | Latex agglutination test can detect capsular antigens directly in CSF or urine. |

#### Key Biochemical Tests for Identification
To differentiate *Streptococcus agalactiae* from other beta-hemolytic streptococci (like *[[Streptococcus pyogenes]]*):
*   **[[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]**: Negative.
*   **Bacitracin sensitivity**: Resistant (unlike *S. pyogenes* which is sensitive).
*   **[[CAMP test and Reverse CAMP test#CAMP Test|CAMP test]]**: Positive. When *S. agalactiae* is streaked perpendicular to a streak of *Staphylococcus aureus* on blood agar, an enhanced "arrowhead" or "butterfly" zone of hemolysis appears at the junction of the two streaks.
*   **Hippurate hydrolysis test**: Positive.

> [!warning] Diagram Alert
> CAMP test on blood agar demonstrating the characteristic arrowhead zone of enhanced hemolysis where S. agalactiae and S. aureus streaks intersect

### Treatment and Prophylaxis

*   **Treatment**: 
    *   [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] is the drug of choice.
    *   For invasive diseases like neonatal meningitis, a combination of Penicillin and an aminoglycoside (like [[Gentamicin]]) is often used for synergistic effect.
    *   In penicillin-allergic patients, [[Erythromycin]] or Cephalosporins (like Cefotaxime) are alternative choices.
*   **Prophylaxis**: 
    *   **Antenatal screening**: High vaginal and rectal swabs are collected at 35–37 weeks of gestation to screen for GBS colonization.
    *   **Intrapartum Antibiotic Prophylaxis (IAP)**: Intravenous Penicillin or [[Ampicillin]] is administered to colonized mothers during labor to prevent vertical transmission to the newborn.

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
