---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 614
---

# Acanthamoeba keratitis

### Etiology and Morphology
*   **Causative Agent:** Acanthamoeba species (most commonly Acanthamoeba castellanii, Acanthamoeba polyphaga, Acanthamoeba culbertsoni, and Acanthamoeba astronyxis).
*   **Classification:** Free-living amoeba.

| Feature | Trophozoite | Cyst |
| :--- | :--- | :--- |
| **Size** | 15–25 µm | 12–20 µm |
| **Shape/Appearance** | Irregular, bears distinct spine-like or thorn-like pseudopodia known as **acanthopodia**. | Double-walled structure: possesses an outer wrinkled ectocyst and an inner polygonal endocyst. |
| **Nucleus** | Single nucleus with a large central karyosome and no peripheral chromatin. | Single nucleus. |
| **Specimen Presence** | Found in infected tissue and corneal scrapings. | Found in infected tissue, corneal scrapings, and contact lens fluid. |

> [!warning] Diagram Alert
> schematic drawing showing the acanthamoeba trophozoite with spine-like acanthopodia and the double-walled cyst with a wrinkled ectocyst

### Epidemiology and Risk Factors
*   **Habitat:** Ubiquitous in the environment; isolated from soil, fresh water, and brackish waters. 
*   **Transmission:** Direct inoculation of the amoeba into the eye from contaminated water or soil.
*   **Major Risk Factors:**
    *   **Contact lens wearers:** Accounts for the vast majority of cases (75–93%). The infection is strongly associated with poor contact lens hygiene, such as washing lenses with tap water or using homemade saline solutions.
    *   **Corneal trauma:** Minor corneal abrasions combined with exposure to contaminated water (e.g., swimming with lenses on) or soil.

### Clinical Features
Acanthamoeba keratitis presents as a severe, vision-threatening, indolent ocular infection.
*   **Symptoms:** Severe, disproportionate ocular pain, photophobia, excessive tearing, and blurred vision.
*   **Clinical Signs:**
    *   Characteristic **corneal ring infiltrate** (a ring-shaped stromal opacity in the cornea).
    *   Progressive corneal ulceration and stromal keratitis.
    *   If untreated, it can rapidly progress to corneal perforation, severe visual impairment, or [[blindness]].

> [!warning] Diagram Alert
> clinical photograph of a patient's eye showing a characteristic corneal ring infiltrate typical of acanthamoeba keratitis

### Laboratory Diagnosis
*   **Specimen Collection:** Corneal scrapings (from the base and edges of the ulcer), infected [[contact lenses]], and contact lens fluid.
*   **Direct Microscopy:**
    *   **Wet mount examination:** A saline or iodine mount of corneal scrapings can demonstrate both cysts and motile trophozoites with acanthopodia. Phase contrast microscopy provides better visualization.
    *   **Calcofluor white stain:** A highly sensitive chemofluorescent dye that binds to the chitin and cellulose in the amoebic cyst wall, making the cysts fluoresce bright apple-green under a [[fluorescent microscope]].
    *   **Permanent Stains:** Giemsa stain, Trichrome stain, and Hematoxylin and eosin stain (H&E) can be used to observe internal morphology, such as the prominent nucleolus and cytoplasmic vacuoles.
*   **Culture:**
    *   Specimens are inoculated onto **Non-nutrient agar** seeded with a lawn of bacteria (usually [[Escherichia coli]] or Enterobacter aerogenes).
    *   The amoebae feed on the bacteria, creating visible clearing tracks in the bacterial lawn known as the **trail sign**.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is highly sensitive and specific for detecting Acanthamoeba DNA in ocular specimens.

### Treatment and Management
Management of Acanthamoeba keratitis is notoriously difficult and prolonged because the amoebic cysts are highly resilient to standard antimicrobial agents.
*   **Topical Antiamoebic Therapy:**
    *   **Biguanides:** Topical polyhexamethylene biguanide (PHMB) or chlorhexidine (0.02%).
    *   **Diamidines:** Topical propamidine isethionate (0.1%) or hexamidine.
    *   **Azoles:** Topical [[miconazole]], [[itraconazole]], or [[clotrimazole]].
*   **Surgical Management:** A therapeutic penetrating keratoplasty (corneal transplantation) may be required in severe cases with extensive scarring or impending corneal perforation to restore vision.

**Mnemonic for Acanthamoeba Keratitis Treatment: "PHC" (Primary Health Care for the eye)**
*   **P** - Propamidine isethionate / Polyhexamethylene biguanide (PHMB)
*   **H** - Hexamidine
*   **C** - Chlorhexidine / Clotrimazole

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
