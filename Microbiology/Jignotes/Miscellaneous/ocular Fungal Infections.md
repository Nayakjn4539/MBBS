---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 618
---

### Ocular Fungal Infections

Ocular fungal infections (also known as ophthalmic mycoses) represent a group of severe, potentially sight-threatening conditions primarily affecting the [[cornea]], anterior chamber, or orbit. These infections are predominantly caused by opportunistic fungi that invade ocular tissues following [[Corneal Diseases#Corneal Trauma|corneal trauma]], the use of contaminated [[contact lenses]], or secondary to systemic [[immunosuppression]].

#### 1. Fungal Keratitis (Mycotic Keratitis)
Fungal keratitis is a severe inflammation of the cornea. It is most commonly associated with vegetative trauma (e.g., scratching the eye with a tree branch) or poor contact lens hygiene.

*   **Fusarium species:** These are ubiquitous soil saprophytes and plant pathogens. In immunocompetent individuals, they are a leading cause of [[keratitis]] in contact lens wearers.
*   **Aspergillus species:** Fungi like *Aspergillus flavus* are more commonly implicated in ocular infections and sinus infections compared to *Aspergillus fumigatus*. 
*   **Candida species:** Usually normal flora, but can overgrow to cause keratoconjunctivitis. 
*   **Microsporidia:** Previously classified as protozoa but now grouped with fungi, these are spore-forming obligate intracellular parasites. They cause keratoconjunctivitis primarily as an opportunistic infection in HIV-infected patients.

#### 2. Fungal Endophthalmitis
Endophthalmitis is a deep, severe infection of the intraocular fluids (vitreous and aqueous humor). 
*   **[[Candida albicans]] and Candida glabrata:** These yeasts can cause endophthalmitis and keratoconjunctivitis as part of disseminated candidiasis or nosocomial candidiasis resulting from hematogenous spread.

#### 3. Rhinocerebral Mucormycosis (Orbital Involvement)
Rhinocerebral mucormycosis is a fulminant, angioinvasive infection caused by Zygomycetes / Mucormycetes (such as Rhizopus, [[Mucormycosis|Mucor]], and Absidia).
*   **Risk Factors:** Highly associated with [[diabetic ketoacidosis]] (DKA), end-stage renal disease, and [[neutropenia]]. The acidic environment in DKA causes the release of free iron, which promotes fungal growth.
*   **Clinical Presentation:** The infection typically starts with facial pain and eye pain, and rapidly progresses to [[orbital cellulitis]], [[proptosis]] (bulging of the eye), and vision loss. 

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for ocular fungal infections, from specimen collection (corneal scraping/vitreous aspirate) to direct microscopy (KOH/Calcofluor) and culture on SDA

### Laboratory Diagnosis
Accurate and rapid diagnosis is critical to prevent permanent vision loss.

*   **Specimen Collection:** Corneal scrapings (taken from the base and edges of the ulcer) or vitreous aspirate (for endophthalmitis). Swabs are generally inadequate.
*   **Direct Microscopy:**
    *   **[[KOH Mount|Potassium hydroxide mount]] (10% KOH):** Digests host cellular material (keratin) to clearly reveal fungal hyphae or yeast cells. 
    *   **Calcofluor white stain:** A highly sensitive stain that binds to chitin and [[cellulose]] in the fungal cell wall, fluorescing brilliant green or blue under a [[fluorescent microscope]].
    *   **Gram stain:** Useful to differentiate yeasts like *Candida* (which appear as gram-positive budding yeast cells with pseudohyphae) from true hyphae.
*   **Culture:** Specimens are inoculated onto Sabouraud dextrose agar (SDA) without cycloheximide (as cycloheximide can inhibit some opportunistic fungi) and incubated at 25°C and 37°C for up to 4 weeks.
    *   *Fusarium* produces woolly to cottony, flat, spreading white to pink colonies. Microscopy shows sickle-shaped macroconidia.
    *   *Aspergillus* produces powdery colonies; *A. flavus* produces yellow-green colonies with a radiating vesicle.

### Treatment and Management

The choice of antifungal therapy depends on the etiologic agent and the anatomical depth of the infection. 

| Fungal Agent | Infection Type | Primary Treatment Modalities |
| :--- | :--- | :--- |
| **Fusarium species** | Keratitis, Endophthalmitis | Highly resistant to many drugs. [[Amphotericin\|Liposomal amphotericin B]], [[voriconazole]], or [[posaconazole]] are recommended. |
| **Candida species** | Keratoconjunctivitis, Endophthalmitis | Topical azole antifungals (e.g., [[clotrimazole]]) for superficial lesions; systemic [[fluconazole]] or [[amphotericin B]] for deep/disseminated infections. |
| **Mucormycetes** | Rhinocerebral mucormycosis | Amphotericin B deoxycholate coupled with aggressive surgical debridement of necrotic tissue. Management of underlying diabetic ketoacidosis is crucial. |
| **Microsporidia** | Keratoconjunctivitis | Topical agents such as [[itraconazole]], [[metronidazole]], and propamidine. Antiretroviral therapy (ART) to reconstitute the immune system in HIV+ patients. |

> **Mnemonic for Fungi Causing Ocular Infections:**
> **C**ats **A**re **F**ast **M**ousers
> *   **C** = *Candida* (Endophthalmitis)
> *   **A** = *[[Aspergillus]]* (Keratitis/Endophthalmitis)
> *   **F** = *Fusarium* (Keratitis in contact lens users)
> *   **M** = *Mucorales* (Rhinocerebral mucormycosis/Orbital cellulitis)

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
