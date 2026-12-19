---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 558
---

# Pseudomonas infections

### General Characteristics of [[Pseudomonas aeruginosa]]
*   **Morphology**: [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]], slender, and occasionally capsulated. They are actively motile due to a single polar flagellum.
*   **Respiration**: Obligate aerobe or facultative anaerobe. It is a non-fermenter that utilizes sugars oxidatively.
*   **Biochemical profile**: Highly oxidase positive and catalase positive.
*   **Pigment production**: Known for producing diffusible pigments such as **pyocyanin** (blue-green, exclusively produced by *P. aeruginosa*) and **pyoverdin** or **fluorescein** (yellow-green).
*   **Odor**: Characteristic sweet, fruity, or grape-like odor (sometimes described as alcohol-like).

> [!warning] Diagram Alert
> Illustration of a Pseudomonas aeruginosa bacterium highlighting its polar flagellum, alginate capsule, and the secretion of blue-green pyocyanin pigment into the surrounding environment.

### Pathogenesis and Virulence Factors in the Respiratory System
The pathogenesis of Pseudomonas aeruginosa in the respiratory tract is complex and relies on multiple virulence factors that promote colonization, tissue injury, and immune evasion:
*   **Alginate capsule and Biofilm formation**: Mucoid strains of *P. aeruginosa* produce a thick polysaccharide capsule made of **alginate**. This alginate layer facilitates the formation of a dense biofilm, which allows the bacteria to adhere tightly to the purulent mucus in the airways of patients with [[cystic fibrosis]]. The biofilm also confers resistance to [[Phagocytosis|phagocytosis]] and blocks the entry of antibiotics.
*   **Adhesion**: Mediated by pili (fimbriae) which allow initial attachment to the respiratory epithelium.
*   **Exotoxin A**: A potent tissue-damaging toxin that inhibits eukaryotic protein synthesis.
*   **Enzymes**: Secretion of elastases, proteases, and [[phospholipases]] leads to localized destruction of lung tissue, mediating further invasion and hemorrhage. 

**Mnemonic to remember *P. aeruginosa* features: PSEUDO**
**P** - [[Pneumonia]] (especially in cystic fibrosis and ventilated patients)
**S** - [[Hospital Infection Control|Sepsis]]
**E** - Exotoxin A
**U** - UTIs
**D** - [[Drug resistance]] (multi-drug)
**O** - Oxidase positive / Obligate aerobe

### Clinical Manifestations: Respiratory Tract Infections
Pseudomonas aeruginosa is a formidable opportunistic pathogen and a leading cause of [[nosocomial infections]] (hospital-acquired). 
1.  **Ventilator-associated pneumonia (VAP)**: Commonly develops in intensive care unit (ICU) patients who have been intubated or maintained on mechanical ventilators for prolonged periods (more than a few days). 
2.  **Infections in Cystic Fibrosis (CF)**: It is the predominant pathogen in patients with CF. Structural abnormalities of the airways cause mucus stasis, providing an ideal environment for colonization. Mucoid strains overproduce alginate, leading to chronic, recalcitrant respiratory tract infections and progressive, often fatal lung damage.
3.  **Nosocomial pneumonia**: Occurs frequently in hospitalized individuals with underlying conditions such as chronic obstructive pulmonary disease (COPD), [[Heart failure|congestive heart failure]], or profound immunosuppression (e.g., [[neutropenia]] in cancer patients).
4.  **Chronic [[bronchiectasis]]** and **chronic panbronchiolitis**: Associated with persistent colonization and recurrent acute exacerbations of respiratory decline.

### Laboratory Diagnosis
*   **Specimen Collection**: Appropriate respiratory samples include sputum, bronchoalveolar lavage fluid, or endotracheal aspirate.
*   **Direct Microscopy**: Gram staining reveals numerous polymorphonuclear leukocytes (pus cells) and slender Gram-negative bacilli.
*   **Culture**:
    *   **Blood agar**: Produces large, flat, grayish, moist colonies that are typically **beta-hemolytic**.
    *   **MacConkey agar**: Grows easily, producing pale, **lactose non-fermenting colonies**.
    *   **Nutrient agar**: Forms large, opaque, irregular colonies with a characteristic metallic sheen (iridescence) and diffuses a blue-green pigment into the medium. 
*   **Biochemical Identification**: 
    *   Positive for [[Biochemical Tests for bacterial Identification#Catalase Test|catalase test]] and oxidase test (often positive within 30 seconds).
    *   Hugh-Leifson Oxidative-Fermentative (OF) test shows an **oxidative pattern**, confirming it is a non-fermenter.
    *   [[Biochemical Tests for bacterial Identification#Indole Test|Indole test]], Methyl red test (MR), and Voges-Proskauer test (VP) are all negative. 
    *   Triple sugar iron agar (TSI) shows an alkaline slant and alkaline butt (K/K reaction) with no gas or H2S production.

| Culture Medium | Growth Appearance | Diagnostic Feature |
| :--- | :--- | :--- |
| Nutrient Agar | Large, irregular, opaque colonies with metallic sheen | Production of blue-green (pyocyanin) or yellow-green (pyoverdin) pigments; sweet fruity odor |
| MacConkey Agar | Pale colonies | Lactose non-fermenter |
| Blood Agar | Gray, moist colonies | Beta-hemolysis |

### Treatment and Management
*   **Antibiotic Resistance**: *P. aeruginosa* is intrinsically resistant to a wide variety of antimicrobial agents and rapidly develops multi-drug resistance in hospital settings. Resistance mechanisms include efflux pumps, biofilm formation, and the production of various beta-lactamases.
*   **Empiric Therapy**: Because of high resistance rates and the severe nature of the infection, combination therapy using two bactericidal agents with different mechanisms of action is generally required (e.g., an antipseudomonal beta-lactam combined with an aminoglycoside).
*   **Targeted Antibiotics**: Based on formal antimicrobial susceptibility testing, treatment options may include:
    *   **Antipseudomonal penicillins**: [[Piperacillin]], [[ticarcillin]].
    *   **Cephalosporins**: Ceftazidime (3rd generation), cefepime (4th generation).
    *   **Carbapenems**: [[Imipenem]], [[meropenem]].
    *   **[[Aminoglycosides]]**: [[Amikacin]], [[tobramycin]], [[gentamicin]].
    *   **[[Fluroquinolones|Fluoroquinolones]]**: [[Ciprofloxacin]], [[levofloxacin]].
    *   **Polymyxins**: [[Polymyxin B]], [[colistin]] (often reserved as drugs of last resort for highly resistant strains).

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
