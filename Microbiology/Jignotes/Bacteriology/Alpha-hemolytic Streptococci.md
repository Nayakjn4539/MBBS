---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 121
---
# Alpha-hemolytic Streptococci

### General Characteristics of Alpha-Hemolytic Streptococci

Alpha-hemolytic streptococci are a group of Gram-positive cocci characterized by their ability to produce partial hemolysis on blood agar.
*   **Hemolysis Pattern:** They cause a chemical change in the hemoglobin of red blood cells, resulting in a distinct green or greenish-grey zone around the colonies.
*   **Biochemical Basics:** Like all streptococci, they are catalase negative and oxidase negative, which differentiates them from staphylococci. 
*   **Major Pathogens:** The two most clinically significant groups in this category are Streptococcus pneumoniae (Pneumococcus) and the [[Alpha-hemolytic Streptococci#Viridans Streptococci|Viridans streptococci]] group.

---

### Streptococcus pneumoniae (Pneumococcus)

Streptococcus pneumoniae is a highly pathogenic organism and the leading cause of community-acquired pneumonia and adult bacterial meningitis. 

**Morphology and Staining**
*   **Gram Stain:** Gram-positive diplococci (occur in pairs).
*   **Shape:** Uniquely lanceolate shape or flame-shaped with broad ends in apposition.
*   **Structure:** Possesses a thick polysaccharide capsule enclosing each pair, which is its primary virulence factor. Non-motile and non-sporing.

**Cultural Characteristics**
*   **Requirements:** Fastidious; requires enriched media supplemented with blood and grows best in 5-10% CO2 (capnophilic).
*   **Colony Appearance:** On blood agar, colonies are initially small, dome-shaped, and $\alpha$-hemolytic. Upon prolonged incubation, central autolysis occurs, resulting in flat colonies with raised edges known as the draughtsman appearance or carrom coin appearance.

**Biochemical Identification**
*   **Optochin sensitivity test:** Sensitive (inhibited by low concentrations of optochin).
*   **Bile solubility test:** Positive. Addition of bile salts triggers the autolytic enzyme amidase, leading to the lysis of the bacteria.
*   **Inulin fermentation:** Positive (ferments inulin to produce acid).
*   **Quellung reaction (Capsular Swelling Test):** Positive. When treated with type-specific antisera, the capsule appears swollen and sharply delineated under the microscope.

**Virulence Factors**
*   **Capsular polysaccharide:** Strongly antiphagocytic; over 90 distinct serotypes exist.
*   **Pneumolysin:** A cytolytic exotoxin that damages mammalian cell membranes.
*   **IgA1 protease:** Cleaves secretory IgA, facilitating mucosal colonization.
*   **Autolysin:** Degrades its own peptidoglycan, releasing inflammatory intracellular toxins like pneumolysin.

**Clinical Manifestations**
*Mnemonic for S. pneumoniae diseases:* **MOPS**
*   **M**eningitis: Most common cause of adult bacterial meningitis.
*   **O**titis media: Common in young children.
*   **P**neumonia: Typical lobar pneumonia presenting with rusty-yellow sputum and shaking chills.
*   **S**inusitis / **S**epsis.

**Treatment and Prophylaxis**
*   **Treatment:** [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]] is the traditional drug of choice, but due to altered penicillin-binding proteins, resistance is common. Severe or invasive infections are treated with third-generation cephalosporins ([[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] or Cefotaxime) or [[Vancomycin]].
*   **Vaccines:** 
    1.  **Pneumococcal polysaccharide vaccine (PPSV23):** Used for at-risk adults, covers 23 serotypes.
    2.  **Pneumococcal conjugate vaccine (PCV13/15/40):** Capsular antigens conjugated to a carrier protein (CRM197 from *C. diphtheriae* mutant), highly effective for infants and children under 2 years.

---

### Viridans Streptococci

The Viridans streptococci are a large, heterogeneous group of commensal organisms primarily inhabiting the [[oral cavity]], [[upper respiratory tract]], and genitourinary tract. 

**Key Species**
*   Streptococcus mutans
*   Streptococcus sanguinis (formerly *S. sanguis*)
*   Streptococcus mitis
*   Streptococcus salivarius
*   Streptococcus anginosus

**Morphology and Identification**
*   **Gram Stain:** Oval or round Gram-positive cocci typically arranged in long chains.
*   **Capsule:** Generally absent.
*   **Optochin sensitivity test:** Resistant.
*   **Bile solubility test:** Negative (insoluble in bile).
*   **Inulin fermentation:** Negative.

**Clinical Manifestations**
Although they possess low intrinsic virulence, they are major opportunistic pathogens:
*   **Dental caries:** Primarily caused by *S. mutans*, which synthesizes dextrans from dietary sucrose, contributing to dental plaque and acid demineralization of tooth enamel.
*   **Subacute bacterial endocarditis (SABE):** Mostly caused by *S. sanguinis*. Transitory bacteremia (e.g., following dental extractions or aggressive brushing) allows the bacteria to colonize structurally abnormal or prosthetic heart valves.
*   **Late prosthetic valve endocarditis:** A common complication associated with *S. sanguinis*.

**Treatment**
*   Generally highly sensitive to Penicillin G and macrolides. Prophylactic antibiotics are indicated prior to dental procedures for patients with rheumatic, congenital, or sclerotic valvular heart disease to prevent SABE.

---

### Differentiating S. pneumoniae and Viridans Streptococci

| Feature | Streptococcus pneumoniae | Viridans streptococci |
| :--- | :--- | :--- |
| **Morphology** | Lanceolate diplococci | Oval/round cocci in long chains |
| **Capsule** | Present | Absent |
| **Colony on Blood Agar** | Draughtsman / Carrom coin appearance | Dome shaped, pinpoint |
| **Growth in Liquid Medium**| Uniform turbidity | Granular turbidity, powdery deposit |
| **Optochin Sensitivity** | Sensitive | Resistant |
| **Bile Solubility** | Soluble (Positive) | Insoluble (Negative) |
| **Inulin Fermentation** | Positive | Negative |
| **Quellung Reaction** | Positive | Negative |

> [!warning] Diagram Alert
> Differentiating algorithm for Alpha-hemolytic Streptococci highlighting Optochin sensitivity and Bile solubility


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
