---
status: pending
tags: []
subject: Dermatology
topic: Deep Fungal Infections
up: 137
---

# Aspergillosis

### Etiology and Pathogenesis

*   **Definition**: Aspergillosis is a deep fungal infection caused by various species of the ubiquitous mold genus *[[Aspergillus]]*.
*   **Pathogens**:
    *   *[[Aspergillus fumigatus]]*: The most common cause of disseminated aspergillosis with cutaneous involvement.
    *   *[[Aspergillus flavus]]*: A common cause of [[fungal sinusitis]] and skin lesions; it is the most frequent species associated with primary cutaneous aspergillosis. It rarely causes fungus balls in the lungs.
    *   *[[Aspergillus niger]]*: A rare cause of disseminated infection with skin lesions.

### Clinical Presentations

#### 1. Secondary (Disseminated) Cutaneous Aspergillosis
*   Results from cutaneous embolization originating from a systemic focus, most commonly a pulmonary focus.
*   While pulmonary involvement is almost always present in invasive disease, skin lesions occur in only about 10% of these patients.
*   Lesions are characterized by cutaneous necrosis due to the highly vasculotropic nature of the fungus (invades blood vessels, causing local tissue infarction).

#### 2. Primary Cutaneous Aspergillosis
*   A rare disease that primarily occurs in immunosuppressed patients.
*   **Classic location**: Often arises at the site of intravenous cannulas (IV cannulas).
*   **Morphology**: Presents as hemorrhagic bullae and necrotic ulcers.
*   **Prognosis**: Requires aggressive treatment as the fungus can easily disseminate from the primary skin lesion to systemic sites.

#### 3. Burn Wound Colonization vs. Infection
*   *Aspergillus* frequently colonizes the burn eschar of third-degree burns.
*   Colonization must be carefully differentiated from true invasive disease (see Diagnosis section below).

#### 4. Onychomycosis
*   Various *Aspergillus* species can act as true etiologic agents for [[onychomycosis]] (fungal nail infection).
*   Often seen as thickened, friable, and dystrophic nails. 
*   Can also present as the white superficial type of onychomycosis, displaying small superficial white patches on the nail plate.

### Diagnosis and Histopathology

> [!warning] Diagram Alert
> Histopathological slide showing septate hyphae with 45-degree acute angle branching invading a blood vessel to demonstrate vasculotropism

*   **Skin Biopsy**: Essential for establishing the diagnosis, especially when other studies fail (e.g., Methods for detection of bacteraemia is a notoriously insensitive method of diagnosis for this infection).
    *   *In Burn Patients*: Deep incisional biopsies are mandatory to determine if the fungus has invaded viable tissue beneath the burn eschar. Evidence of viable tissue invasion indicates a high risk for systemic dissemination and necessitates systemic antifungal therapy rather than just debridement.
*   **Microscopy/Histological Features**:
    *   The organisms appear as slender, septate hyphae with thin, delicate walls and bubbly cytoplasm.
    *   The hyphae display characteristic **45-degree branching**.
    *   Differentiated from *Fusarium* by the *lack* of vesicular swellings along the hyphae, although both are vasculotropic and cause necrosis.
*   **Culture**: Grows on media that do *not* contain cycloheximide, taking 24 hours or longer to grow.

> **Mnemonic for Aspergillus Histology:** 
> **"A-S-P-E-R"**
> **A**cute angle (**45-degree branching**)
> **S**eptate
> **P**ulmonary primary focus (usually)
> **E**mbolization to skin
> **R**equires media without cycloheximide

### Treatment and Management

| Disease State / Focus | Treatment Strategy | Pharmacological / Procedural Options |
| :--- | :--- | :--- |
| **[[Aspergillosis\|Invasive Aspergillosis]]** | First-line systemic antifungal therapy | **[[Voriconazole]]** is the treatment of choice. *Note: monitor for visual disturbances, photosensitivity, skin cancer, and skin eruptions.* |
| **Refractory / Life-threatening Systemic Infections** | Alternative or combination systemic antifungals | [[Amphotericin\|Liposomal amphotericin B]], [[posaconazole]], [[itraconazole]]. <br><br> [[Echinocandins]] (e.g., [[caspofungin]], [[micafungin]]) have a broad spectrum against invasive *Aspergillus* and can be used in combination regimens. |
| **Burn Eschar Colonization (No tissue invasion)** | Local wound care | Surgical debridement alone is often sufficient. |
| **Burn Wound Infection (With tissue invasion)** | Systemic therapy | Immediate initiation of systemic antifungal therapy. |
| **Onychomycosis** | Oral antifungal therapy | Nail infections may respond well to oral itraconazole. |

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
