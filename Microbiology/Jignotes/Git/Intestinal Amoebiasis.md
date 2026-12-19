---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 517
---

# Intestinal Amoebiasis

### Etiological Agent
Intestinal amoebiasis is primarily caused by the pathogenic protozoan parasite **[[Entamoeba histolytica]]**. It is important to note that *Entamoeba histolytica* is morphologically indistinguishable from non-pathogenic commensals like *Entamoeba dispar* and *Entamoeba moshkovskii*, making clinical and laboratory differentiation crucial.

### Morphology of *Entamoeba histolytica*
The parasite exists in three distinct morphological stages:
1. **Trophozoite**: The invasive and feeding form. It exhibits characteristic finger-like pseudopodia for motility. Cytoplasm is granular, and a key diagnostic feature is the presence of ingested **red blood cells** (erythrophagocytosis).
2. **Precyst**: An intermediate, non-motile stage.
3. **Cyst**: The mature **quadrinucleated cyst** is the infective form. It possesses a tough cyst wall allowing it to survive harsh environmental conditions (like chlorination and gastric acidity). It contains **chromatoid bodies** and a **glycogen vacuole**.

> [!warning] Diagram Alert
> Line drawing showing the morphological differences between the trophozoite, precyst, and quadrinucleated cyst of Entamoeba histolytica

### Transmission and Life Cycle
*   **Host:** Man is the only host (completes its life cycle in a single host).
*   **Infective Form:** Mature **quadrinucleated cyst**.
*   **Mode of Transmission:** Ingestion of food or water contaminated with feces containing the cysts (feco-oral route).

**Life Cycle Stages:**
*   **Ingestion & Excystation:** Cysts are ingested and pass through the stomach safely. In the **small intestine**, excystation occurs, releasing trophozoites.
*   **Colonization & Invasion:** Trophozoites migrate to the **large intestine** (colon), where they multiply by binary fission. They colonize the mucosa and secrete enzymes that degrade tissue.
*   **Encystation:** As lesions heal or trophozoites move down the bowel, they transform back into cysts, which are excreted in the feces to continue the cycle. *(Note: Cysts are never formed in host tissues, only in the gut lumen).*

> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Entamoeba histolytica, tracing the path from ingestion of the cyst to excystation, colonization of the colon, and excretion in feces

### Virulence Factors and Pathogenesis
The pathogenesis of *Entamoeba histolytica* involves attachment, cytolysis, and tissue necrosis, classically leading to the formation of a **flask-shaped ulcer** in the intestinal mucosa.

**Mnemonic for Virulence Factors: "CAP"**
*   **C** - **Cysteine proteases**: Enzymes that degrade host extracellular matrix and tissues, enabling deeper invasion.
*   **A** - **Amoebapore**: Pore-forming peptides that insert into host cell membranes, causing cell lysis and death.
*   **P** - **Protein lectin** (specifically **Gal/NAG lectin**): A surface protein (galactose and N-acetylgalactosamine-inhibitable lectin) that serves as the principal virulence factor for adhering to host target cells.

### Clinical Manifestations
Up to 90% of infected individuals remain asymptomatic carriers. In the remaining 10%, the parasite causes a spectrum of intestinal diseases:

| Clinical Syndrome | Key Features |
| :--- | :--- |
| **Asymptomatic Carrier State** | Patient sheds cysts in feces but shows no symptoms. Major source of transmission. |
| **Amoebic dysentery** | Acute inflammation characterized by abdominal pain, severe cramps, and frequent passage of mucoid, bloody stool. |
| **Non-dysenteric amoebic colitis** | Chronic or mild bowel disturbances with alternating diarrhea and constipation. |
| **Amoeboma** (Amoebic granuloma) | A diffuse, pseudotumor-like mass of granulomatous tissue, typically found in the rectosigmoid region. Presents as a palpable abdominal mass. |
| **Fulminant colitis** | Severe, life-threatening form presenting with >20 motions/day, fever, extreme colicky pain, necrosis, and hypotension. |

*Complication Note:* Trophozoites can erode blood vessels and undergo hematogenous spread via the portal vein, most commonly leading to an **[[amoebic liver abscess]]**.

### Laboratory Diagnosis
Accurate diagnosis is required to differentiate *Entamoeba histolytica* from other non-pathogenic amoebae and bacterial causes of dysentery.

*   **Macroscopic Examination:** Feces often present as a mucoid, bloody stool.
*   **Microscopic Examination:**
    *   **Saline/Iodine Wet Mount:** Detects motile trophozoites and cysts. The presence of trophozoites with ingested RBCs is definitive for *E. histolytica*.
    *   **Permanent Stains:** **Trichrome stain** or **Iron-hematoxylin stain** highlights internal nuclear details to confirm identification.
    *   **Stool Findings:** Presence of **Charcot Leyden crystals** (breakdown products of eosinophils) and occasional pus cells.
*   **Antigen Detection:** Detection of **copro-antigen** via **[[Enzyme-linked immunosorbent assay]]** (ELISA) or **Immunochromatographic test** (ICT) is highly sensitive (>95%) and specific.
*   **Antibody Detection:** Serology (ELISA, IHA) is very useful, especially if extraintestinal spread is suspected, though it may remain positive from past infections.
*   **Molecular Diagnosis:** **[[Molecular Diagnostics|Polymerase chain reaction]]** (PCR) is the gold standard for distinguishing *Entamoeba histolytica* from *Entamoeba dispar*.
*   **Culture Methods:** Polyxenic and axenic cultures (e.g., Robinson's medium, Boeck and Drbohlav's medium) are available but rarely used for routine diagnostics.

### Treatment
Treatment requires a two-pronged approach to eliminate the invasive trophozoites in the tissues and the cysts residing in the gut lumen. 

**Mnemonic for Luminal Amoebicides: "DIP"** (To *dip* into the lumen to clear cysts)
*   **D** - **Antiamoebic Drugs**
*   **I** - **Iodoquinol**
*   **P** - **[[Paromomycin]]**

| Drug Category | Mechanism & Use | Examples |
| :--- | :--- | :--- |
| **Tissue Amoebicides** | Nitroimidazole compounds that form cytotoxic products damaging parasitic DNA. Drug of choice for active dysentery and extraintestinal amoebiasis. | **[[Metronidazole]]**, **[[Tinidazole]]**, **[[Ornidazole]]** |
| **Luminal Amoebicides** | Act strictly within the bowel lumen to eradicate cysts. Required after tissue amoebicides to prevent relapse and carrier state. | **Paromomycin**, **Diloxanide furoate**, **Iodoquinol** |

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
