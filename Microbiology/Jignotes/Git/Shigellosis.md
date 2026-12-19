---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 509
---

# Shigellosis

### Classification and Microbiology of Shigella
[[Shigella]] species are gram-negative, non-motile, non-sporing, and non-capsulated bacilli belonging to the family Enterobacteriaceae. They are exclusively parasites of the human intestine and other primates, acting as the causative agents of bacillary dysentery (shigellosis). 

**Species Classification**
The genus is divided into four major species based on biochemical and antigenic properties:
*   **Group A:** *Shigella dysenteriae* (Mannitol non-fermenter)
*   **Group B:** *Shigella flexneri* (Mannitol fermenter) - Most common cause of endemic dysentery in tropical countries like India.
*   **Group C:** *Shigella boydii* (Mannitol fermenter)
*   **Group D:** *Shigella sonnei* (Mannitol fermenter, Late lactose and sucrose fermenter)

*Mnemonic to remember the Shigella species:* 
**D**irty **F**lies **B**ring **S**higella (***D**ysenteriae*, ***F**lexneri*, ***B**oydii*, ***S**onnei*)

**Biochemical Properties**
| Test | Result | Exceptions / Notes |
| :--- | :--- | :--- |
| **Catalase** | Positive | *Shigella dysenteriae type 1* is catalase negative |
| **Oxidase** | Negative | Standard for Enterobacteriaceae |
| **Lactose Fermentation** | Negative | *Shigella sonnei* is a late lactose fermenter |
| **Urease** | Negative | Differentiates from *Yersinia* |
| **Citrate** | Negative | |
| **H2S Production** | Negative | Differentiates from *Salmonella* |
| **Methyl Red (MR)** | Positive | |
| **Voges-Proskauer (VP)** | Negative | |

### Pathogenesis and Virulence Factors
Shigellosis has a remarkably low infective dose; ingestion of fewer than 100 bacilli is sufficient to cause clinical disease. The pathogenesis occurs in distinct stages:

1.  **Mucosal Invasion:** The bacteria invade and destroy the mucosa of the large intestine (colon). Infection rarely penetrates to deeper layers of the intestine, meaning bacteremia is very uncommon.
2.  **Bacteria-Mediated Endocytosis (BME):** Shigella invades the colonic epithelium by expressing plasmid-encoded virulence genes that form a type III secretion system. Injection of effector proteins results in bacterial engulfment.
3.  **Intracellular Spread:** The bacteria polymerize host [[actin]] at one pole, creating an "actin tail" that propels the bacterium through the cytoplasm and directly into adjacent epithelial cells, allowing them to evade immune detection.

> [!warning] Diagram Alert
> schematic drawing showing shigella invading a colonic epithelial cell, escaping the phagosome, and using an actin tail for cell-to-cell spread

**Toxins**
*   **Shiga toxin (VT1):** Produced primarily by *Shigella dysenteriae type 1*. It is an exotoxin with both enterotoxic (induces fluid accumulation) and neurotoxic/cytotoxic properties (damages endothelial cells). 
    *   *Structure:* Contains an **A subunit** (inhibits protein synthesis by acting on the 60S ribosome) and a **B subunit** (binds to host cell receptors).
*   **Shigella enterotoxin (ShET1 and ShET2):** Produced by *Shigella flexneri*, causing local mucosal inflammation and fluid secretion.

### Clinical Features
The incubation period is generally 1 to 7 days. Clinical manifestations range from mild diarrhea to severe, life-threatening dysentery.
*   **Classic Bacillary Dysentery:** Characterized by frequent passage of "currant jelly" stools (stools containing frank blood and mucus).
*   **Associated Symptoms:** Painful abdominal cramping, high fever, nausea, vomiting, and tenesmus.
*   **Complications:**
    *   **[[Hemolytic Uremic Syndrome]] (HUS):** A severe complication secondary to the endothelial damage caused by Shiga toxin.
    *   Toxic megacolon
    *   Polyneuritis and meningism (due to neurotoxic effects of Shiga toxin).

### Laboratory Diagnosis
Accurate diagnosis depends on isolating the bacillus from the patient's feces. 

*   **Specimen Collection:** 
    *   Fresh stool containing mucus flakes or blood.
    *   A direct swab of a colonic ulcer obtained via sigmoidoscopy is highly ideal.
    *   Rectal swabs can be used for carrier detection.
*   **Direct Microscopy:**
    *   Saline/wet mount preparation of feces reveals large numbers of pus cells (polymorphonuclear leukocytes), [[Red Cells|erythrocytes]], and [[macrophages]].
*   **Culture:** Fecal specimens should be inoculated simultaneously into enrichment broths and selective media.
    *   **Enrichment Broths:** Selenite F broth, Tetrathionate broth, or Gram-negative broth.
    *   **Selective Media:** 
        *   *MacConkey agar:* Yields small, circular, translucent, pale, non-lactose fermenting (NLF) colonies.
        *   *Deoxycholate citrate agar (DCA)* and *Hektoen enteric agar* are highly selective and effectively suppress normal fecal flora.
*   **Identification & Typing:**
    *   Suspected colonies are subjected to standard biochemical testing.
    *   Confirmation is done by slide agglutination test using polyvalent and monovalent antisera.
    *   Bacteriophage typing and colicin typing (especially for *S. sonnei*) are used for epidemiological tracking.

### Treatment and Management
Uncomplicated shigellosis is often self-limiting, but due to high transmissibility, antibiotic therapy is routinely recommended to shorten the duration of illness and eradicate the pathogen from the feces.

| Therapy Type | Interventions |
| :--- | :--- |
| **Primary Antimicrobial** | **[[Ciprofloxacin]]** (Drug of Choice) |
| **Alternative Antimicrobials** | **[[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]]**, **[[Azithromycin]]** |
| **Supportive Care** | Aggressive fluid and electrolyte replacement |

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
