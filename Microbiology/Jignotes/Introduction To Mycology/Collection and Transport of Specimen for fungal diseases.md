---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 230
---

# Collection and Transport of Specimen for fungal diseases

### Specimen Collection for Fungal Diseases

The success of diagnosing fungal infections heavily relies on proper [[Bacillus Anthracis#Specimen Collection|specimen collection]] and prompt transport to the mycology laboratory. Poor technique can lead to contamination by normal bacterial flora or environmental saprophytic fungi, leading to misdiagnosis. 

#### General Principles of Collection
* Collect the specimen before the administration of any antifungal agents.
* Use strict **aseptic techniques** to avoid environmental contamination.
* Collect an adequate volume of the sample; sterile swabs are generally discouraged as they yield small amounts of material and dry out quickly.
* Properly label the sterile containers and transport them rapidly to the laboratory.

#### Collection by Infection Type

| Fungal Infection Category | Target Pathogens | Typical Clinical Specimens |
| :--- | :--- | :--- |
| **Superficial Mycoses & Cutaneous Mycoses** | Dermatophytes, *[[Malassezia Furfur\|Malassezia]]*, *Candida species* | Skin scrapings, hair plucks, nail clippings |
| **[[Subcutaneous Mycoses]]** | Agents of [[Mycetoma]], [[Sporotrichosis]], [[Chromoblastomycosis]] | Pus aspirates, tissue biopsies, fungal granules (grains) |
| **Systemic Mycoses** | *[[Histoplasma capsulatum]]*, *[[Blastomycosis\|Blastomyces dermatitidis]]*, *Coccidioides immitis* | Sputum, [[blood]], bone marrow aspirate, bronchoalveolar lavage (BAL) |
| **Opportunistic Mycoses** | *[[Candida albicans]]*, *[[Cryptococcus neoformans]]*, *[[Aspergillus fumigatus]]*, *Rhizopus* | [[Cerebrospinal fluid]] (CSF), blood, urine, tissue biopsies |

#### Specific Collection Techniques

**1. Skin, Hair, and Nail Specimens**
* **Skin:** Clean the affected area with **70% alcohol** to remove surface bacterial contaminants. Using a blunt sterile scalpel, collect skin scrapings from the **active advancing margin** of the lesion, where the fungal load is concentrated.
* **Hair:** Do not cut the hair. Use sterile forceps to obtain **hair plucks** that include the hair root and hair follicle. Select broken, lusterless, or scaly hairs.
* **Nail:** Clean the nail with 70% alcohol. Discard the outermost portion of the nail. Collect subungual debris and nail clippings from the discolored or dystrophic areas close to the nail bed.

**2. Exudates, Pus, and Granules**
* For subcutaneous lesions (e.g., Mycetoma), clean the sinus tract opening with antiseptics.
* Apply pressure to the periphery of the sinus to extrude **pus** or **sulfur granules** (grains), which can be collected on a sterile gauze or via a sterile loop.
* Deep tissue biopsies or fine-needle pus aspirates from the base of the lesion are highly preferred over superficial swabs.

**3. Respiratory Specimens**
* Collect early morning, deeply coughed **sputum** in a sterile, wide-mouthed container.
* For severe or systemic pulmonary infections, a bronchoalveolar lavage (BAL) or lung biopsy may be performed.

**4. Sterile Body Fluids (Blood, CSF, Urine)**
* **Blood**: Inoculate directly into specific blood culture bottles (e.g., biphasic media like Castaneda's method or automated systems). Useful for disseminated [[candidiasis]] or [[histoplasmosis]].
* **Cerebrospinal fluid (CSF)**: Collect via [[lumbar puncture]] under strict asepsis. A minimum of 3–5 mL is ideal, particularly for a suspected *Cryptococcus neoformans* infection.
* **Urine**: Collect an early morning, midstream clean-catch urine sample.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise collection of skin, hair, and nail specimens for dermatophyte diagnosis

### Transport of Fungal Specimens

#### Transport Guidelines
* **Skin, Hair, and Nail Specimens:** Transport in a **folded black paper** envelope.
  * *Why Black Paper?* It keeps the specimen dry (preventing the overgrowth of contaminating bacteria), and the dark background makes the whitish skin scales and nail fragments easily visible. Do not transport in sealed plastic tubes, as trapped moisture promotes bacterial overgrowth.
* **Tissue biopsies and Fluid specimens:** Transport in sterile, leak-proof containers. To prevent drying of tissue fragments, a few drops of sterile normal saline can be added. Do *not* use formalin for culture specimens as it kills the fungi.
* **Swabs:** If used, place immediately in transport media (e.g., Stuart's transport medium) to prevent desiccation.

#### Storage and Temperature Conditions
If immediate transport or processing is delayed, temperature control is critical:
* **Room Temperature (25°C) to 37°C:** Blood cultures, skin scrapings, hair plucks, nail clippings, and **Cerebrospinal fluid** (CSF). CSF should *never* be refrigerated because cold temperatures can destroy temperature-sensitive organisms.
* **Refrigeration (4°C):** Sputum, urine, and pus can be refrigerated if a delay is expected. This inhibits the rapid overgrowth of contaminating normal flora and environmental bacteria.

#### Mnemonic for Transport Priorities
*To remember what to refrigerate vs. keep at room temperature:*
**"Keep Blood and Brain Warm, Chill the Waste"**
* **Warm** (RT/37°C): Blood, Organization Of Nervous System (Brain), and Keratinized tissues (Skin/Hair/Nails).
* **Chill** (4°C): Urine, Sputum, Feces (Waste).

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
