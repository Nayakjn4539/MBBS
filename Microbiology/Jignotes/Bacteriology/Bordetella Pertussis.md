---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 157
---

# Bordetella Pertussis

### Morphology and General Properties
*   **Agent**: Bordetella pertussis is a highly fastidious, obligate human parasite.
*   **Gram Staining**: Small, ovoid, Gram-negative coccobacilli (1–1.5 µm × 0.3 µm). 
*   **Arrangement**: Frequently arranged singly or in pairs, characteristically described as a **thumb print appearance** on smears.
*   **Motility & Spores**: Non-motile and non-sporing.
*   **Capsule**: Capsulated initially but tends to lose the capsule on repeated subcultures.
*   **Staining peculiarities**: Bipolar metachromatic granules may be observed upon staining with toluidine blue.

### Culture Characteristics
Strictly aerobic and highly fastidious. Requires special media to neutralize inhibitory substances. 
*   **Bordet-Gengou agar**: A glycerol-potato-blood agar. Colonies appear after 48-72 hours and are classically described as resembling **mercury drops** or **bisected pearls**.
*   **Regan-Lowe medium**: A charcoal blood agar, highly recommended for isolation.
*   **Lacey's DFP medium**: Incorporates diamidine, fluoride, and penicillin to make the medium more selective. 

### Biochemical Reactions
*   **Inactive Profile**: Biochemically inactive; does not ferment sugars.
*   **Negative Tests**: [[Biochemical Tests for bacterial Identification#Indole Test|Indole test]], [[Biochemical Tests for bacterial Identification#Urease Test|Urease test]], [[Biochemical Tests for bacterial Identification#Citrate Utilization Test|Citrate utilization test]], and Nitrate reduction test are all negative.
*   **Positive Tests**: [[Biochemical Tests for bacterial Identification#Oxidase Test|Oxidase test]] positive and usually [[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]] positive.

### Virulence Factors
The pathogenesis of Bordetella pertussis relies heavily on its secreted toxins and surface adhesion proteins.
*Mnemonic to remember major virulence factors:* **PATH**
*   **P** - **Pertussis toxin (PT)**: An A-B exotoxin. It causes lymphocytosis, histamine sensitization, and activation of insulin production (resulting in hypoglycemia). Functions by increasing intracellular cAMP.
*   **A** - **Adenylyl cyclase toxin**: Decreases host chemotaxis and phagocytosis, aiding in immune evasion. 
*   **T** - **Tracheal cytotoxin**: Kills and damages the ciliated respiratory epithelial cells, leading to characteristic coughing fits.
*   **H** - **Filamentous hemagglutinin (FHA)** & **Pertactin**: Surface proteins that strongly facilitate the attachment of the bacteria to the ciliated epithelial cells of the upper respiratory tract.

### Pathogenesis and Clinical Features
Bordetella pertussis is the causative agent of **whooping cough** (Pertussis). It is transmitted strictly via respiratory droplets and attaches directly to the ciliated epithelium of the respiratory tract. 

The clinical course is divided into three distinct stages (incubation period: 1–2 weeks):
1.  **Catarrhal stage (1–2 weeks)**: Presents with nonspecific URI symptoms (fever, runny nose, malaise). *This is the most highly infectious stage* and the stage where blood/nasopharyngeal cultures show the highest yield.
2.  **Paroxysmal stage (2–4 weeks)**: Characterized by severe, exhausting coughing spells that end in a high-pitched inspiratory sound (the "whoop"). Accompanied by vomiting, cyanosis, and marked leukocytosis (predominantly lymphocytes). 
3.  **Convalescent stage (Weeks to months)**: Gradual reduction in the frequency and severity of coughing spells. 

**Complications:**
*   Subconjunctival hemorrhage, hernias, pneumothorax, and rib fractures (due to severe coughing pressure).
*   Secondary bacterial pneumonia (most common cause of mortality).
*   Neurological complications: Encephalopathy and seizures.

### Laboratory Diagnosis

> [!warning] Diagram Alert
> diagnostic algorithm or flowchart for the laboratory detection of Bordetella pertussis from clinical specimens

#### Specimen Collection
*   **Ideal Specimen**: Nasopharyngeal secretions or Nasopharyngeal swab.
*   **Collection Methods**: 
    *   **Postnasal swab**: Uses a flexible Dacron or calcium alginate swab. *Note: Cotton swabs are strictly contraindicated as they contain fatty acids that inhibit the growth of the bacilli.*
    *   **Cough plate method**: A Bordet-Gengou culture plate is held 10–15 cm in front of the patient’s mouth during a bout of coughing.
*   **Transport**: Process immediately or transport in Amies medium (charcoal-based transport medium).

#### Identification Methods
| Method | Description |
| :--- | :--- |
| **Direct Microscopy** | Direct immunofluorescence (DIF) test using fluorescein-labelled monoclonal antibodies directly on nasopharyngeal secretions. |
| **Culture** | Inoculation onto Bordet-Gengou agar or Regan-Lowe medium. Slow growth (3-7 days). Identified by typical mercury drops morphology and slide agglutination. |
| **Molecular Diagnosis** | **[[Molecular Diagnostics\|Polymerase chain reaction]] (PCR)** is the gold standard replacing culture due to high sensitivity. Targets the *IS481* gene and the PT promoter region. |
| **Serology** | [[Enzyme-linked immunosorbent assay]] (ELISA) to detect IgA or IgG antibodies against Pertussis toxin and FHA. Useful for epidemiological purposes. |

### Treatment and Prevention

#### Treatment
*   **Drug of Choice**: Macrolides such as **[[Erythromycin]]** or **[[Azithromycin]]** are the first-line therapy (eradicates the organism and limits spread, though it may not alter the clinical course if started in the paroxysmal stage).
*   **Alternative**: Trimethoprim-sulfamethoxazole (Cotrimoxazole) for patients intolerant to macrolides.
*   **Supportive Care**: Oxygen therapy, suctioning of respiratory secretions, and nutritional support.

#### Prevention
Active immunization is the primary mode of prevention, administered in combination with diphtheria toxoid and tetanus toxoid (DPT).
*   **Whole cell pertussis vaccine (wP)**: Uses formalin-killed *Bordetella pertussis*. Effective but associated with higher adverse effects (fever, local pain, rare neurological issues).
*   **[[Bordetella Pertussis|Acellular pertussis vaccine]] (aP)**: Contains purified components (typically Pertussis toxin, Filamentous hemagglutinin, and Pertactin). It has equal efficacy but significantly fewer side effects and is now widely preferred as the **DTaP vaccine**.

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
