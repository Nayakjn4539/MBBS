---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 148
---

# Shigella

### Morphology & General Characteristics
Members of the genus Shigella are exclusively parasites of the human intestine and other primates. 
*   **Gram Stain:** Short [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]] (measuring 1-3 µm x 0.5 µm).
*   **Motility & Spores:** Non-motile, non-sporing, and non-capsulated.
*   **Oxygen Requirement:** Aerobes and facultative anaerobes.
*   **Biochemical Reactions:**
    *   **Catalase:** Positive (Exception: *S. dysenteriae* type 1 is [[catalase]] negative).
    *   **Oxidase:** Negative.
    *   **Triple Sugar Iron (TSI) Agar:** K/A (Alkaline slant / Acid butt), no gas, no hydrogen sulfide (H2S). 
    *   **Urease & Citrate:** Negative.

**Mnemonic for Shigella Characteristics:**
**S**higella lacks **S**pores, **S**warming, **S**wimming (motility), and **S**ulfur (H2S).

### Classification
Shigella species are divided into four subgroups (A, B, C, and D) based on biochemical properties (specifically [[mannitol]] fermentation) and serological specificity.

| Subgroup | Species | Serotypes | Mannitol Fermentation | Special Features |
| :--- | :--- | :--- | :--- | :--- |
| **Group A** | *S. dysenteriae* | 15 | Negative | Most severe disease; Type 1 produces Shiga toxin and is catalase negative. |
| **Group B** | *S. flexneri* | 6 | Positive | Most common cause of endemic shigellosis in developing countries. |
| **Group C** | *S. boydii* | 19 | Positive | Least frequently isolated. |
| **Group D** | *S. sonnei* | 1 | Positive | Late lactose fermenter; forms pink colonies on MacConkey agar on prolonged incubation. |

### Pathogenesis & Virulence Factors
*   **Infective Dose:** The infectious dose is extremely low (fewer than 100 bacilli) because Shigella can easily survive the acidic environment of the stomach.
*   **Transmission:** Occurs via the feco-oral route (ingestion of contaminated food, water, or via fingers/fomites).

**Mechanism of Invasion:**
1.  **Entry:** The bacilli invade the intestinal mucosa by entering through M cells located in the Peyer's patches.
2.  **Intracellular Multiplication & Spread:** Organisms utilize a type III secretion system (encoded by a virulence plasmid) to inject effector proteins into host cells, leading to bacterial engulfment.
3.  **Actin Rockets:** Once inside, they escape the phagosome and hijack host cell actin polymerization to propel themselves through the cytoplasm and directly into adjacent epithelial cells, avoiding the extracellular immune response.

> [!warning] Diagram Alert
> Flowchart or schematic showing Shigella invading an M cell, escaping the phagosome, and using actin tail polymerization to propel itself laterally into an adjacent intestinal epithelial cell.

**Toxins:**
*   **Shiga Toxin:** A potent exotoxin produced by *S. dysenteriae* type 1. It has enterotoxic, cytotoxic, and neurotoxic properties. The active subunit inhibits protein synthesis by inactivating the 60S ribosomal subunit. Systemic absorption of this toxin can lead to endothelial damage and [[Hemolytic Uremic Syndrome]].
*   **Verocytotoxin (VT):** Structurally identical to Shiga toxin; it is toxic to Vero cell lines and is also produced by enterohemorrhagic *Escherichia coli* (EHEC).

### Clinical Features
Shigella primarily invades and destroys the mucosa of the large intestine, leading to an intense inflammatory response but rarely progressing to bacteremia.
*   **Classic Presentation:** Bacillary dysentery, characterized by frequent, small-volume diarrhea mixed with blood and mucus ("currant jelly" stools), accompanied by painful abdominal cramping and tenesmus.
*   **Complications:** Severe dehydration, Hemolytic Uremic Syndrome (HUS) (especially in children/elderly), and reactive arthritis.

### Laboratory Diagnosis
**1. Specimen Collection**
*   Fresh stool sample containing mucus flakes or a direct swab of an ulcer taken during sigmoidoscopy.

**2. Direct Microscopy**
*   Saline/iodine wet mounts of feces reveal large numbers of pus cells (neutrophils), erythrocytes, and macrophages.

**3. Culture**
Fecal specimens are inoculated simultaneously into enrichment broths and selective media.
*   **Enrichment Broth:** Selenite F broth or Gram-negative broth.
*   **Selective & Differential Media:**
    *   **MacConkey agar:** Produces small, circular, translucent, non-lactose fermenting (colorless) colonies (Note: *S. sonnei* is a late lactose fermenter and may appear pink after 48 hours).
    *   **Deoxycholate citrate agar (DCA):** Yields translucent, colorless colonies.
    *   **Xylose lysine deoxycholate agar (XLD):** Produces red colonies *without* a black center (which differentiates it from *Salmonella*, which typically produces black-centered colonies).
    *   **Hektoen enteric agar:** Colonies appear green, with color fading toward the periphery.

**4. Slide Agglutination Test**
*   Suspicious colonies are confirmed by testing with polyvalent and monovalent group-specific antisera (Groups A, B, C, and D).

### Treatment
*   **Supportive Care:** Maintenance of fluid and electrolyte balance is the primary and most crucial therapy to prevent shock.
*   **Antimicrobial Therapy:** Antibiotics reduce the duration of the illness and the period of pathogen shedding. The drugs of choice include [[Ciprofloxacin]] and [[Azithromycin]]. Antibiotic susceptibility testing is highly recommended due to the widespread resistance to multiple drugs.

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
