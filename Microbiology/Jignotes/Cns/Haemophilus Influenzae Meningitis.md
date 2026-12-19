---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 464
---

# Haemophilus Influenzae Meningitis

### Morphology and General Characteristics
*   [[Haemophilus influenzae]] is a non-motile, non-sporing, and pleomorphic organism.
*   On staining, it presents as Gram-negative coccobacilli, which can range from small rounded forms to long, slender filaments.
*   It is a facultative anaerobe that is both catalase-positive and oxidase-positive.

### Virulence Factors
Haemophilus influenzae utilizes several structures and secreted enzymes to establish infection and evade host defenses:
*   **Capsular polysaccharide**: The most critical virulence factor, which exerts an antiphagocytic effect and protects the bacteria from clearance. The capsule of the most invasive strain, Type b (Hib), is composed of Polyribosylribitol phosphate (PRP).
*   **IgA1 protease**: An enzyme that specifically cleaves secretory IgA on mucosal surfaces, facilitating the initial colonization of the upper respiratory tract.
*   **Pili (Fimbriae)**: Hair-like appendages that mediate the attachment of the bacteria to host epithelial cells.
*   **Outer membrane proteins (OMP)**: Proteins that contribute to host cell adhesion and invasion.
*   **Endotoxin**: A lipooligosaccharide component of the cell wall that induces a severe host inflammatory response and tissue damage.

### Pathogenesis and Epidemiology
*   The organism is an obligate human parasite and a normal resident of the [[Upper respiratory tract]] flora.
*   Transmission occurs primarily via inhalation of infected Respiratory droplets.
*   Following colonization of the respiratory mucosa, the virulent capsulated strains can penetrate the epithelial barrier, enter the bloodstream, and disseminate systemically.
*   From the bloodstream, the bacteria can cross the blood-brain barrier to seed the meninges, causing acute Pyogenic meningitis.
*   Prior to the introduction of effective vaccines, Haemophilus influenzae type b was the leading cause of bacterial meningitis in infants and young children aged 2 months to 2 years.

### Clinical Presentation and Complications
*   The clinical course of [[Acute Bacterial Meningitis|Bacterial meningitis]] caused by this organism can be gradual in onset or extremely fulminant (sudden and severe).
*   Symptoms typically include high fever, intense headache, neck rigidity, vomiting, and altered mental status.
*   The mortality rate in untreated patients is approximately 90%.
*   With prompt and appropriate antibiotic therapy, mortality is reduced to about 5%.
*   Survivors frequently suffer from permanent neurologic sequelae, most notably partial hearing loss or [[Sensorineural Deafness|Deafness]], as well as delayed language development.

### Laboratory Diagnosis

#### Specimen Collection and Handling
*   Appropriate clinical specimens include [[Cerebrospinal fluid]] (CSF) and blood.
*   Because the organism is highly sensitive to low temperatures, CSF specimens must be processed immediately and should *never* be refrigerated.

#### Cerebrospinal Fluid Analysis
| Parameter | Findings in Pyogenic Meningitis |
| :--- | :--- |
| **Cell Count** | Markedly elevated, predominantly Polymorphonuclear leukocytes (Neutrophils) |
| **CSF Protein** | Elevated |
| **CSF Glucose** | Decreased |
| **CSF Pressure** | Highly elevated |

#### Direct Detection and Culture
*   **Microscopy**: A Gram stain of the centrifuged CSF sediment typically reveals pleomorphic Gram-negative coccobacilli.
*   **Antigen Detection**: The Type b capsular antigen (PRP) can be rapidly detected directly in CSF, serum, or urine using a Latex agglutination test or Countercurrent immunoelectrophoresis.
*   **Culture Requirements**: The organism is highly fastidious and fails to grow on standard nutrient agar, blood agar, or MacConkey agar. It requires enriched media like Chocolate agar, which provides the necessary intra-erythrocytic growth factors: [[Coagulation Cascade)|Factor X]] (hemin) and Factor V (NAD+).
*   **Satellitism**: On ordinary blood agar, *H. influenzae* will only grow if cross-streaked with [[Staphylococcus aureus]]. The staphylococci lyse the red blood cells, releasing both V and X factors, allowing *H. influenzae* to grow in pinpoint colonies strictly adjacent to the staphylococcal streak line.

> [!warning] Diagram Alert
> Satellitism phenomenon showing small colonies of Haemophilus influenzae growing adjacent to a streak line of Staphylococcus aureus on a blood agar plate

> **Mnemonic for Growth Requirements:**
> To remember the factors needed for *Haemophilus influenzae*, think of the roman numeral **XV** (15). It strictly requires both Factor **X** (hemin) and Factor **V** (NAD+) to grow.

### Treatment
*   Bacterial meningitis is a medical emergency that requires the immediate institution of antimicrobial therapy.
*   The drugs of choice for treating invasive *H. influenzae* meningitis are third-generation cephalosporins, specifically Cefotaxime or [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]].
*   Many strains produce beta-lactamase, making them resistant to ampicillin.

### Prophylaxis and Prevention
*   **Vaccination**: The incidence of disease has drastically declined due to the routine immunization of infants with the Hib conjugate vaccine. The vaccine consists of the Type b capsular polysaccharide (PRP) covalently conjugated to a carrier protein, such as Diphtheria toxoid, which converts it into a T-cell dependent antigen and elicits a robust immune response even in young infants.
*   **Chemoprophylaxis**: Oral [[Rifampin]] is administered to close family contacts and exposed healthcare workers to eliminate nasopharyngeal carriage of the organism.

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
