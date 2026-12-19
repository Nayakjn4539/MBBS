---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 273
---

# Staphylococcal Infections

### Classification and Overview

Staphylococci are pyogenic, nonmotile, Gram-positive bacteria that classically divide in multiple planes to form irregular, grape-like clusters. They were first described by Rosenbach in 1884, who identified two pigmented colony types: the yellow *[[Staphylococcus aureus]]* and the white *Staphylococcus albus* (which was later renamed *Staphylococcus epidermidis*). 

There are more than 30 known pathogenic staphylococcal species, which are broadly divided into two major groups based on their ability to produce the enzyme coagulase:
1. **Coagulase-Positive**: *Staphylococcus aureus*, the most virulent pathogen in this family, commonly colonizes the nasal passages, but is also found on the skin, in the oral cavity, and in the gastrointestinal tract.
2. **Coagulase-Negative Staphylococci (CoNS)**: Includes *Staphylococcus epidermidis* and *Staphylococcus saprophyticus*, which are important pathogens primarily associated with [[AIDS#Opportunistic Infections|opportunistic infections]] and foreign implants.

> [!warning] Diagram Alert
> microscopic appearance of Gram-positive cocci arranged in characteristic grape-like clusters

### Pathogenesis and Virulence Factors of *S. aureus*

*Staphylococcus aureus* possesses a multitude of sophisticated [[Bacillus Anthracis#Virulence Factors|virulence factors]] that facilitate host invasion, immune evasion, and direct tissue destruction. 

**1. Adherence and Immune Evasion (Surface Proteins)**
*   **Clumping Factor**: A surface receptor that specifically binds to host [[fibrinogen]].
*   **Endothelial Binding Proteins**: Includes receptors for host fibronectin and vitronectin, allowing the bacteria to adhere tightly to [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
*   **Polysaccharide Capsule**: Facilitates bacterial attachment to artificial materials (e.g., prosthetic valves and catheters) and confers resistance to host cell [[Phagocytosis|phagocytosis]].
*   **Surface Protein A**: Binds specifically to the Fc portion of [[immunoglobulins]] (IgG), effectively camouflaging the bacteria and allowing it to escape antibody-mediated killing.

**2. Secreted Toxins (Membrane-Damaging/Hemolytic Toxins)**
*   **α-toxin**: Intercalates into the plasma membrane of host cells to form pores, leading to the leakage of toxic levels of calcium into the cells.
*   **β-toxin**: Functions as a sphingomyelinase that disrupts cell membranes.
*   **δ-toxin**: Acts as a detergent-like peptide.
*   **γ-toxin**: Specifically lyses red blood cells.
*   **Leukocidin**: Specifically targets and lyses host phagocytes (neutrophils and macrophages).

### Clinical Manifestations by Species

Different species of staphylococci have distinct clinical presentations and target patient populations.

| Species | Characteristics | Associated Clinical Diseases |
| :--- | :--- | :--- |
| ***Staphylococcus aureus*** | Coagulase-positive, highly virulent, yellow pigmented colonies. | Skin lesions (boils, carbuncles, impetigo, scalded-skin syndrome), [[abscesses]], sepsis, osteomyelitis, [[pneumonia]], [[infective endocarditis]], [[food poisoning]], and [[toxic shock syndrome]]. |
| ***Staphylococcus epidermidis*** | Coagulase-negative, normal skin commensal, white pigmented colonies. | Opportunistic infections associated with foreign bodies (e.g., catheterized patients, intravenous drug users, and prosthetic valve endocarditis). |
| ***Staphylococcus saprophyticus*** | Coagulase-negative. | A highly common cause of [[Treatment of Urinary Tract Infections\|urinary tract infections]] (UTIs) in young women. |

#### Specific Presentations of *S. aureus* Infection
*   **Infective Endocarditis**: *S. aureus* is a high-virulence organism that can infect entirely normal heart valves. It is the most common cause of endocarditis in intravenous (IV) drug abusers, typically localizing to the tricuspid valve and creating large, destructive vegetations ([acute endocarditis]).
*   **Septicaemia**: Occurs in patients with lowered resistance or severe underlying local staphylococcal infections. It manifests with severe shaking chills and fever, frequently leading to metastatic abscesses in various organs. 
*   **Bacterial Meningitis**: Staphylococci are an important cause of meningitis following surgical procedures on the [[central nervous system]].
*   **Respiratory Infections**: Can cause severe forms of lobar pneumonia, bronchopneumonia, and lung abscesses characterized by tissue destruction and necrosis.

> **Mnemonic to remember major *S. aureus* diseases: SOFT PAIES**
> *   **S**calded-skin syndrome
> *   **O**steomyelitis
> *   **F**ood poisoning
> *   **T**oxic shock syndrome
> *   **P**neumonia
> *   **A**bscesses
> *   **I**nfective endocarditis
> *   **E**pidermis (Skin lesions like boils, impetigo, carbuncles)
> *   **S**epsis

### Morphology and Histopathology

*Staphylococcus aureus* elicits a classic pyogenic inflammation marked by heavy neutrophilic infiltrates and a strong tendency for local tissue destruction. 

*   **Gross/Macroscopic**: Typically presents as a localized collection of pus (an abscess) with accompanying necrosis.
*   **Microscopic**: Histopathology usually demonstrates deep-seated suppuration (dense localized collections of dead and dying neutrophils, necrotic debris, and bacteria) that tends to expand laterally, often forming multiple sinuses in the adjacent skin and soft tissues.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of S. aureus including the mechanisms of its surface adherence proteins, immune evasion via Protein A, and subsequent tissue destruction leading to clinical presentations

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
