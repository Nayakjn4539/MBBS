---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 131
---

# Phaeohyphomycosis

Phaeohyphomycosis is a heterogeneous group of deep mycotic infections caused by dematiaceous fungi (dark, melanin-producing molds). The condition is defined by its characteristic morphological presentation in tissue: the presence of pigmented hyphae, yeastlike cells, or a combination of both.

#### Etiology and Pathogenesis
*   **Pathogens:** 
    *   *Exophiala jeanselmei*: The most common cause of subcutaneous disease in temperate climates.
    *   *Bipolaris spicifera*: The most common cause of disseminated disease.
    *   *Scedosporium prolificans*: Highly prevalent in certain geographic regions.
    *   *Alternaria*: Often causes superficial alternariosis.
*   **Virulence Factor:** The presence of [[melanin]] within the fungal cell wall is a major virulence factor that protects the organism from host defense mechanisms. 

*Mnemonic:* To remember the common pathogens causing phaeohyphomycosis, think of the **BEAS**tly black molds: 
**B** - *Bipolaris spicifera*
**E** - *Exophiala jeanselmei*
**A** - *Alternaria*
**S** - *Scedosporium prolificans*

#### Clinical Presentations
The clinical manifestations are varied and strongly depend on the host's immune status and the route of inoculation.

**1. Superficial Infection**
*   Typically affects the immunocompetent host.
*   Examples include tinea nigra and superficial alternariosis.

**2. Subcutaneous Disease (Phaeomycotic Cyst)**
*   Develops via direct primary inoculation from minor trauma (e.g., splinter or thorn puncture).
*   Presents as an indolent, slow-growing abscess or subcutaneous nodule.

**3. Systemic and Disseminated Disease**
*   Predominantly affects immunocompromised patients, particularly solid-organ transplant recipients.
*   Infection can disseminate from a primary skin lesion or originate from catheter sepsis.
*   **Cutaneous Lesions:** Manifest as dry, black, leathery eschars featuring a scalloped, erythematous, and edematous border.
*   **Systemic Findings:** Widespread visceral involvement can occur. [[Infective Endocarditis|Endocarditis]] is notable and is mostly reported on porcine valves.
*   **Prognosis:** Carries a high mortality rate approximating 80%.
*   Peripheral [[Pulmonary Eosinophilia|eosinophilia]] is observed in about 10% of disseminated cases.

**4. Primary Central Nervous System (CNS) Disease**
*   Paradoxically, primary cerebral phaeohyphomycosis frequently occurs in the immunocompetent host (over 50% of these patients have no known underlying [[Acquired Immunodeficiency Syndrome|immunodeficiency]]).
*   Mortality remains exceedingly high regardless of baseline immune status.

> [!warning] Diagram Alert
> Flowchart illustrating the clinical progression and manifestations of Phaeohyphomycosis based on host immune status, from superficial localized cysts to disseminated and CNS involvement

#### Histopathology and Diagnosis
Accurate diagnosis requires clinical correlation alongside careful histopathologic interpretation.

*   **Morphology:** Fungi appear as thick, refractile walls with prominent bubbly [[cytoplasm]]. This contrasts heavily with the thin, delicate walls seen in *[[Aspergillus]]* or *Fusarium* infections.
*   **Pigmentation:** Hyphae typically appear brown in tissue, though melanin pigmentation may only be focal. If the organism appears hyaline (colorless), the surrounding context must be carefully evaluated. 
*   **Special Stains:** The Fontana-Masson stain highlights melanin. *Diagnostic Pitfall:* Zygomycetes and dermatophytes can also stain positive with Fontana-Masson, so morphology must dictate the diagnosis.
*   **Distinctive Clues:** Certain organisms like *Bipolaris* produce round, dilated structures resembling spores in tissue. A mix of these round structures alongside hyphae is a key histopathologic clue.

#### Differential Diagnosis: Phaeohyphomycosis vs. Chromoblastomycosis
Both conditions are caused by dematiaceous fungi, but they represent distinctly different tissue reactions and morphological states.

| Feature | Phaeohyphomycosis | [[Chromoblastomycosis]] |
| :--- | :--- | :--- |
| **Tissue Morphology** | Hyphae, yeastlike cells, or both | Round, sclerotic bodies (Medlar bodies / "copper pennies") |
| **Tissue Reaction** | Encapsulated abscess or diffuse infiltration | Pseudoepitheliomatous hyperplasia, intraepidermal microabscesses |
| **Clinical Lesion** | Subcutaneous cyst, black eschar, or disseminated disease | Warty, cauliflower-like hypertrophic plaque |

#### Treatment and Management
Management strategies are dictated by the depth of infection and the patient's immune function.

*   **Superficial Disease:** Readily treated with topical antifungal agents and superficial surgical debridement.
*   **Phaeomycotic Cysts:** Complete surgical excision is the treatment of choice and is often curative.
*   **Invasive and Disseminated Disease:** 
    *   Requires a combination of surgical excision (debulking) and prolonged systemic antifungal therapy.
    *   [[Itraconazole]] represents the gold standard (minimum dose of 400 mg/day for at least 6 months).
    *   Combination therapies, such as [[voriconazole]] plus [[terbinafine]] or itraconazole plus terbinafine, show efficacy in refractory cases.
*   **CNS Disease:** Treated aggressively with [[posaconazole]] or a combination of [[amphotericin B]], [[flucytosine]], and itraconazole, coupled with complete excision of primary brain lesions when surgically feasible.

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
