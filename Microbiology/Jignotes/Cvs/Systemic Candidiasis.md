---
status: pending
tags: []
subject: Microbiology
topic: Cvs
up: 502
---

# Systemic Candidiasis

Systemic candidiasis is a severe, life-threatening opportunistic fungal infection predominantly caused by [[Candida albicans]] and other Candida species. It typically occurs when the normal competing bacterial flora are eliminated or the host immune system is significantly compromised, allowing the yeast to overgrow, disseminate, and enter the bloodstream.

#### Risk Factors
Systemic invasion typically requires a breach in normal host defenses. To easily remember the major risk factors, use the mnemonic **CANDIDA**:
*   **C**atheters: Long intravenous catheters provide a direct portal of entry into the bloodstream.
*   **A**ntibiotics: Prolonged therapy with broad-spectrum antibiotics eliminates competing normal bacterial flora.
*   **N**eutropenia: Especially secondary to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] in cancer patients.
*   **D**ebilitated state: Severe underlying illness or prolonged hospitalization.
*   **I**mmunosuppressants: Patients treated with systemic corticosteroids or immunomodulators.
*   **D**evices: Presence of artificial implants or lines. 
*   **A**IDS / Altered Immunity: Severe immunodeficiency greatly increases susceptibility to opportunistic mycoses.

#### Cardiovascular Manifestations
In the context of the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]], systemic infection by *Candida* primarily presents as:

1. **Candidemia (Bloodstream Infection)**
   * *Candida* species are a leading cause of [[nosocomial infections]] (hospital-acquired) and blood stream infections.
   * It is most frequently linked to infected intravenous catheters providing direct vascular access for the pathogen.
   
2. **[[Infective Endocarditis]]**
   * Candida species can directly infect abnormal or damaged heart valves.
   * Fungal endocarditis often presents with large vegetations and is a notorious complication in patients with prolonged IV catheterization, prosthetic valves, or a history of intravenous drug abuse.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Systemic Candidiasis from intravenous catheter colonization to biofilm formation, leading to candidemia and subsequent hematogenous seeding of cardiac valves and internal organs

#### Extracardiac Systemic Involvement
Following entry into the bloodstream, hematogenous spread can seed multiple deep internal organs. Disseminated disease frequently involves the:
*   [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]]
*   Kidneys
*   Liver
*   [[Spleen]]

---

### Laboratory Diagnosis

| Diagnostic Method | Findings / Interpretation |
| :--- | :--- |
| **[[Bacillus Anthracis#Specimen Collection\|Specimen Collection]]** | Dependent on the site of involvement; commonly includes [[blood]], sterile body fluids, or tissue biopsies. |
| **[[Direct Microscopy]]** | Gram stain reveals gram-positive oval budding yeast cells (4-6 Âµm in size) typically associated with pseudohyphae. Note: *C. glabrata* is an exception and does not produce pseudohyphae. |
| **Culture** | Organisms readily grow on Sabouraud dextrose agar (SDA) and blood agar incubated at 37Â°C. Colonies appear creamy white, smooth, and pasty with a characteristic yeasty odor. |
| **Germ Tube Test** | Positive for *C. albicans* and *C. dubliniensis*, differentiating them from other species. |
| **Immunodiagnosis** | Blood assays can detect Beta-D-Glucan (a reliable marker for invasive mycosis), cell wall mannan antigen, or fungal metabolites such as arabinitol. |

---

### Treatment and Management

The choice of antifungal drugs relies on the severity of the infection, the specific species isolated, and the patient's immune status. Management of endocarditis or catheter-related infections also strictly requires source control (e.g., removal of the infected catheter or surgical valve replacement).

*   **First-line therapies for severe/systemic disease:**
    *   **[[Amphotericin B]]**: Highly effective and may be used by itself or in combination with **[[flucytosine]]** for deep systemic disease and endocarditis.
    *   **[[Echinocandins]]**: Agents such as **[[caspofungin]]**, **[[micafungin]]**, and **[[anidulafungin]]** target fungal cell wall synthesis and are highly active against most *Candida*, including azole-resistant strains.
*   **Alternative therapies:**
    *   **[[Azoles]]**: Intravenous or oral **[[fluconazole]]**, **[[itraconazole]]**, or **[[ketoconazole]]** may be indicated depending on the stage and site of the disease. 
    *   *Crucial Exception*: Species like *C. glabrata* and *C. krusei* exhibit intrinsic resistance to azoles and are refractory to fluconazole treatment.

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
