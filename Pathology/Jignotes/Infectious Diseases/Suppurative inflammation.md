---
status: pending
tags: []
subject: Pathology
topic: Infectious Diseases
up: 257
---

# Suppurative inflammation

### DEFINITION
Suppurative inflammation (also known as purulent inflammation) is a pattern of acute tissue reaction characterized by the localized or diffuse accumulation of large amounts of pus or purulent exudate. This type of inflammation is driven by increased vascular permeability and massive leukocytic infiltration, predominantly consisting of [[Leukocyte Classification#Neutrophils|neutrophils]]. It is characteristically elicited by infections with pyogenic bacteria (pus-forming bacteria).

### ETIOLOGY
Suppurative inflammation is primarily caused by extracellular gram-positive cocci and gram-negative rods. 
The most common pyogenic bacteria include:
*   *[[Staphylococcus aureus]]*
*   *Streptococcus pneumoniae*
*   *Klebsiella pneumoniae*
*   *[[Streptococcus pyogenes]]*

> **Mnemonic:** To remember the common pus-forming organisms, think of **P**yogenic **S**ecretions **S**mell **K**inda **S**ickening (**P**neumococci, **S**taphylococci, **S**treptococci, **K**lebsiella, **S**almonella/Shigella - though the first four are the major pyogens).

### PATHOGENESIS
The development of a suppurative response follows a specific sequence of inflammatory events:
1.  **Bacterial Entry and Recognition:** Pyogenic bacteria invade the tissue and release potent chemoattractants and toxins.
2.  **Neutrophil Recruitment:** These chemoattractants provoke a vigorous vascular response, leading to the rapid accumulation and concentration of neutrophils at the site of infection.
3.  **Tissue Destruction:** The massive influx of dying and dead neutrophils releases large amounts of proteolytic enzymes (from lysosomes).
4.  **Liquefaction:** The proteolytic enzymes rapidly digest the offending microbes and the surrounding host parenchymal cells, resulting in liquefactive necrosis of the tissue.
5.  **Pus Formation:** The combination of liquefactive necrosis and the accumulating inflammatory cells results in the formation of pus.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of suppurative inflammation from bacterial entry and neutrophil recruitment to liquefactive necrosis and pus formation

### MORPHOLOGY OF PUS
Pus is a creamy, opaque, or yellow-white viscous fluid. 
Microscopically, it is composed of:
*   Liquefied necrotic cell debris and tissue fragments.
*   Masses of dead and living neutrophils.
*   Strands of [[Coagulation Cascade)|fibrin]] and occasionally extravasated red blood cells.
*   In chronic or old pus, [[macrophages]] (scavenger cells) and cholesterol crystals frequently appear.

### CLINICAL AND PATHOLOGICAL LESIONS
Suppurative inflammation can present in various morphological patterns depending on the anatomic location and the chronicity of the infection.

#### 1. Abscess
An abscess is a localized collection of purulent inflammatory exudate buried deeply within a tissue, an organ, or a confined space. 
*   **Microscopic Architecture:** It consists of a central necrotic core (composed of liquefactive necrosis and dead leukocytes) surrounded by a peripheral zone of preserved neutrophils. 
*   **Wall Formation:** Over time, the outer margins of the abscess develop vascular dilation, parenchymal proliferation, and fibroblastic proliferation, eventually forming a fibrous wall or capsule.

> [!warning] Diagram Alert
> Cross-section of an abscess showing the central necrotic core, the surrounding dense zone of neutrophils, and the outer fibrous wall

#### 2. Empyema
An empyema is the accumulation of pus within a naturally existing hollow organ or body cavity, such as the pleural cavity or gallbladder. 

#### 3. Pyaemic Abscesses
Pyaemic abscesses are multiple, small abscesses scattered throughout various organs (such as the cerebral cortex, myocardium, [[Anantomical development of lungs|lungs]], and renal cortex). They result from the hematogenous dissemination of micro-emboli fragmented from a septic thrombus. Microscopy reveals a central zone of necrosis packed with bacteria, a surrounding zone of suppuration, and an outer rim of acute inflammatory cells.

#### 4. Septic Infarcts
Septic infarcts occur when larger fragments of an infected thrombus lodge in an artery, causing a combination of ischemic necrosis, suppuration, and intense acute inflammation. A classic source is acute bacterial endocarditis throwing off septic emboli into the systemic circulation.

### TISSUE-SPECIFIC REACTIONS IN SUPPURATIVE INFLAMMATION

| Organism | Inflammatory Pattern & Tissue Impact | Clinical Outcome |
| :--- | :--- | :--- |
| *Streptococcus pneumoniae* | Evokes a suppurative exudate that usually spares the alveolar walls | Results in lobar pneumonia that can resolve completely without permanent scarring. |
| *Staphylococcus aureus* & *Klebsiella pneumoniae* | Triggers severe suppuration that actively destroys the alveolar walls | Forms localized [[abscesses]] that heal with permanent scar formation. |
| *Streptococcus pyogenes* | Causes purulent inflammation of the oropharyngeal mucosa | Presents as bacterial pharyngitis that generally resolves without structural sequelae. |

### FATE AND COMPLICATIONS
*   **Resolution and Scarring:** Small purulent lesions may be completely cleared by enzymatic digestion and [[Phagocytosis|phagocytosis]] by leukocytes. However, highly destructive lesions (like staphylococcal abscesses) inevitably heal by [[fibrosis]] and scar formation.
*   **Calcification:** If the necrotic cells and purulent cellular debris are not promptly destroyed and reabsorbed, the dead tissue acts as a nidus for the deposition of calcium salts, leading to dystrophic calcification.
*   **Rapid Organ Destruction:** In certain closed spaces, suppurative exudates cause immense pressure and enzymatic damage; for example, untreated acute bacterial inflammation of a joint can completely destroy the articular cartilage and joint space within a few days.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
