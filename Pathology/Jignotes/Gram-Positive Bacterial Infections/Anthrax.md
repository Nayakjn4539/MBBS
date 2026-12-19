---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 278
---

# Anthrax

**Anthrax** is a severe, life-threatening zoonotic infection caused by *[[Bacillus anthracis]]*, a large, spore-forming, facultative aerobic Gram-positive bacillus. It is primarily a disease of herbivores (cattle, sheep), and humans become incidentally infected through contact with contaminated animals, their products (hides, wool), or soil. Due to the high stability of its spores, it is also a well-recognized agent for bioterrorism.

#### Etiology and Pathogenesis
The virulence of *Bacillus anthracis* is determined by two major plasmid-encoded factors:
1. **Polyglutamyl capsule**: An antiphagocytic capsule that prevents the engulfment and destruction of the bacteria by host [[macrophages]].
2. **Anthrax toxin**: A classic A-B type exotoxin composed of three distinct synergistic proteins:
   * **Protective antigen (PA)**: The 'B' subunit that binds to specific host cell receptors and creates a pore in the [[Receptor-mediated endocytosis|endosome]] to facilitate the entry of the 'A' subunits.
   * **Edema factor (EF)**: An 'A' subunit which acts as an adenylate cyclase, drastically increasing intracellular [[cyclic AMP]] (cAMP). This leads to massive fluid efflux and profound tissue edema.
   * **Lethal factor (LF)**: An 'A' subunit that acts as a zinc-dependent protease. It cleaves host mitogen-activated protein kinase kinases (MAPKKs), thereby blocking essential cell survival signaling pathways and inducing [[cell death]] and [[tissue necrosis]].

*Mnemonic for Anthrax Toxin Components:* **PEL** -> **P**rotective antigen, **E**dema factor, **L**ethal factor.

> [!warning] Diagram Alert
> Pathogenesis of Bacillus anthracis toxin showing the binding of Protective Antigen to the host cell receptor and the subsequent intracellular entry and actions of Edema Factor and Lethal Factor

#### Clinical Syndromes
Depending on the portal of entry of the [[Spores#Bacterial Spores|bacterial spores]], anthrax presents in three distinct clinical forms:

| Clinical Form | Route of Transmission | Key Pathological Features | Prognosis |
| :--- | :--- | :--- | :--- |
| **Cutaneous anthrax** | Direct contact of spores with abraded skin (most common, 95% of cases). | Begins as a painless, itchy papule $\rightarrow$ develops into a blister/vesicle containing serosanguinous fluid $\rightarrow$ bursts to form a black, necrotic **eschar** (often termed a **malignant pustule**). Accompanied by massive local edema and regional lymphadenopathy. | Excellent if treated; localized, though bacteremia can rarely occur if untreated. |
| **Inhalational anthrax** (Wool-sorter’s disease) | Inhalation of aerosolized spores (from animal hides/wool or bioterrorism). | Spores are phagocytosed by alveolar macrophages and transported to mediastinal lymph nodes. Causes massive **hemorrhagic lymphadenitis**, severe mediastinal hemorrhage, and interstitial pneumonia. | Highly fatal; often progresses rapidly to [[septic shock]] and [[Respiratory distress syndrome\|respiratory distress]]. |
| **Gastrointestinal anthrax** | Ingestion of undercooked, contaminated meat. | Extensive mucosal edema, lymphocytic infiltrate, and severe [[Tissue Necrosis\|necrosis]] of the gastrointestinal tract. Manifests as neck swelling, bloody emesis, and severe bloody diarrhea. | High mortality rate due to severe systemic toxicity and sepsis. |

#### Morphology and Histopathology
The generalized host tissue response to *Bacillus anthracis* infection is defined by prominent **necrosis** and **exudative inflammation**. 

* **Gross Appearance**: Involved tissues (especially the skin and lungs) show extensive hemorrhagic, edematous, and necrotic lesions. In inhalational anthrax, the mediastinum is characteristically widened by severe hemorrhage and [[edema]].
* **Microscopic Features**: 
  * Tissues show intense vascular congestion, interstitial edema, and an exudate rich in [[Leukocyte Classification#Neutrophils|neutrophils]] and macrophages. 
  * Characteristically, the organisms are observed as large, **boxcar-shaped** extracellular bacteria arranged in long chains within the alveolar capillaries, venules, and [[lymph nodes]]. 
  * In the skin, there is prominent necrosis and lymphocytic infiltration, but classic purulent suppuration is distinctly absent.
* **Special Stains**: The bacilli can be beautifully highlighted using the **Brown and Brenn stain** or standard **Gram stain**.

#### Laboratory Diagnosis
* **Smear Examination**: Direct smears from the blister fluid, sputum, or blood reveal large, gram-positive, rod-shaped, spore-forming bacilli. The endospores appear as unstained, clear defects or "holes" within the bacterial cells.
* **Culture**: On sheep blood agar, *Bacillus anthracis* grows characteristically as non-hemolytic, flat colonies with irregular, fringed edges—classically described as a **Medusa head appearance**.

> [!warning] Diagram Alert
> Microscopic view of boxcar-shaped Bacillus anthracis in chains on a Gram stain, alongside a macroscopic view of the classic Medusa head colony morphology on a culture plate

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
