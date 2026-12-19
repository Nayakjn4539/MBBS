---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 511
---

# Yersiniosis

Yersiniosis is a self-limiting gastrointestinal illness that may occasionally present with serious complications, primarily caused by the bacteria Yersinia enterocolitica and, less commonly, Yersinia pseudotuberculosis. These organisms belong to the tribe Yersinieae within the family Enterobacteriaceae. 

#### Morphology and Biochemical Characteristics
*   **Gram Stain:** They are [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] (short, oval coccobacilli) that exhibit characteristic bipolar staining (resembling a safety pin) when stained with methylene blue.
*   **Motility:** Exhibits **differential motility**. They are motile at 22°C–25°C but are **non-motile** at 37°C.
*   **Capsule:** They are non-capsulated.
*   **Biochemical Reactions:** 
    *   [[Catalase]] positive and oxidase negative.
    *   Urease positive.
    *   Voges-Proskauer test (VP) positive.
    *   Ornithine decarboxylase positive.
    *   Non-lactose fermenters (NLF).

#### Epidemiology and Transmission
*   **Reservoirs:** Zoonotic in nature; domestic animals, particularly swine (pigs), serve as the primary reservoir.
*   **Transmission:** 
    *   **Fecal-oral route:** Ingestion of contaminated food (e.g., raw or undercooked meat, especially pork), unpasteurized milk, or contaminated water.
    *   **Blood transfusion:** *Y. enterocolitica* can multiply at 4°C (refrigeration temperature). Thus, it is a known agent of transfusion-transmitted infections if blood products are contaminated.
*   **Demographics:** Occurs more frequently in children and is commonly reported in cooler climates like Scandinavia, Northern Europe, and North America.

#### Virulence Factors
The pathogenesis of Yersiniosis is driven by several key [[Bacillus Anthracis#Virulence Factors|virulence factors]] shared among or specific to *Yersinia* species:

| Category | Virulence Factors |
| :--- | :--- |
| **Common to all Yersiniae** | Lipopolysaccharide (LPS), pigmentation, siderophore, and a low calcium response plasmid. |
| ***Y. enterocolitica* & *Y. pseudotuberculosis*** | Inv protein, Ail protein, and Yersinia adhesin A (YadA) (facilitates adhesion and invasion). |
| ***Y. enterocolitica*-specific** | Myf antigen, Heat stable toxin (ST toxin). |
| ***Y. pseudotuberculosis*-specific** | Super antigen mitogen (binds to T cells non-specifically causing massive cytokine release). |

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Yersinia enterocolitica from ingestion of contaminated pork to the invasion of Peyer's patches and subsequent development of pseudoappendicitis.

#### Pathogenesis and Clinical Features
Upon ingestion, the bacilli invade the [[macrophages]] of the intestinal lymphoid tissue (Peyer's patches) and cause ulcerative lesions in the terminal ileum. 

**Clinical Manifestations:**
1.  **Self-limited gastroenteritis:** Characterized by fever, abdominal pain, and diarrhea (which may or may not contain blood).
2.  **Mesenteric Lymphadenitis:** Inflammation of the mesenteric lymph nodes.
3.  **Pseudoappendicitis:** When the infection is accompanied by right lower quadrant tenderness and [[leukocytosis]], the clinical presentation is indistinguishable from acute appendicitis.
4.  **Exudative Pharyngitis:** A less common clinical presentation.
5.  **Septicemia:** Typically occurs in immunocompromised patients.
6.  **Post-infectious Sequelae:** Patients may later develop reactive polyarthritis and [[erythema nodosum]].

**Mnemonic for *Y. enterocolitica* features: YERSINIA**
*   **Y**oung children most frequently affected
*   **E**nterocolitis
*   **R**ight lower quadrant pain (pseudoappendicitis)
*   **S**wine reservoir (pork)
*   **I**ce / Cold enrichment favors growth (4°C)
*   **N**on-lactose fermenter
*   **I**nv protein (virulence factor)
*   **A**rthritis (reactive) as a sequela

#### Laboratory Diagnosis
*   **Specimen Collection:** Feces, excised mesenteric lymph node, or blood.
*   **Cold Enrichment:** Because *Yersinia* grows well at lower temperatures, incubating the specimen in phosphate-buffered saline at 4°C for 1 to 3 weeks dramatically increases the yield of isolation.
*   **Culture Media:**
    *   MacConkey agar: Shows pale, non-lactose fermenting colonies.
    *   Deoxycholate citrate agar (DCA).
    *   **Selective Medium:** Cefsulodin-irgasan-novobiocin agar (CIN agar). When incubated at 25°C and 37°C, it produces typical dark red **"bull's eye" appearing colonies** in 24 hours.
*   **Serology:** Serologic tests for anti-*Yersinia* antibodies can assist in establishing a diagnosis if cultures are negative.

#### Treatment
*   **Uncomplicated Cases:** Usually self-limiting and resolve in 1 to 3 weeks without the need for specific antimicrobial therapy.
*   **Systemic or Severe Disease:** Requires antibiotic therapy. The drugs of choice are [[Fluroquinolones|fluoroquinolones]] (like [[ciprofloxacin]]) or trimethoprim-sulfamethoxazole (TMP-SMX). [[Aminoglycosides]] can also be utilized.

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
