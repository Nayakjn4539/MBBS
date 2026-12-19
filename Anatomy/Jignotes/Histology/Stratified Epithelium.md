---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 50
---
# Stratified Epithelium

Stratified epithelium is a multilayered epithelial tissue consisting of two or more layers of cells. Unlike [[simple epithelium]], only the deepest basal cell layer rests directly on the basal lamina (part of the [[basement membrane]]). 

*   **Regeneration:** The basal cells act as stem cells. They undergo constant mitotic division, migrating upward to replace older, damaged cells at the superficial surface.
*   **Classification:** It is classified primarily by the shape of the cells in its most superficial (apical) layer.

---

### Classification of Stratified Epithelia

> [!warning] Diagram Alert
> Classification flowchart of stratified epithelium types based on superficial cell shape

#### 1. [[Stratified Squamous Epithelium]]
This is the most common multilayered epithelium. It features multiple layers where the deepest cells are cuboidal or columnar, while the cells progressively flatten out as they migrate toward the surface, becoming thin and flat (squamous cells). 

It is further divided into three subtypes based on the presence of keratin and the state of superficial nuclei:

**A. Keratinized Stratified Squamous Epithelium**
*   **Features:** The superficial cells synthesize keratohyalin granules which convert into keratin filaments. The outermost layers consist of dead, scale-like cells lacking nuclei and cellular organelles. This dead cell layer is known as the stratum corneum.
*   **Functions:** Provides strong protection against mechanical injury, acts as a barrier against pathogenic microorganisms, and prevents water loss.
*   **Locations:** [[Epidermis]] of the skin (both thick and thin skin).

**B. Nonkeratinized Stratified Squamous Epithelium**
*   **Features:** Lacks a stratum corneum. The cells in the most superficial layers remain alive, retain their nuclei, and do not become extensively keratinized. The surface is constantly kept moist by glandular secretions.
*   **Functions:** Protects underlying structures in areas subject to mechanical friction but requiring moisture.
*   **Locations:** 
    *   [[Oral cavity]]
    *   [[Oropharynx]] and [[laryngopharynx]]
    *   Esophagus
    *   [[Vagina]]
    *   Palatine tonsils
    *   Vocal folds
    *   [[Cornea]]

> **Mnemonic for Non-Keratinized Stratified Squamous Epithelium Locations:**
> **V**ocal **C**ords **C**an **O**ften **E**xpress **V**ery **L**oud **T**ones
> **V**ocal folds, **C**ornea, **C**onjunctiva, **O**ral cavity, **E**sophagus, **V**agina, **L**aryngopharynx, **T**onsils.

**C. Parakeratinized Stratified Squamous Epithelium**
*   **Features:** Represents an intermediate state. The superficial cells are highly keratinized but surprisingly retain their nuclei within the stratum corneum.
*   **Locations:** Masticatory mucosa found on the [[hard palate]] and [[gingiva]] (gums).

#### 2. [[Stratified Cuboidal Epithelium]]
*   **Features:** Typically consists of only two or three layers of cells. The superficial layer consists of distinct cuboidal cells.
*   **Functions:** Acts as a structural barrier and provides a passage for glandular secretions.
*   **Locations:** Lining the larger excretory ducts of [[sweat glands]], [[salivary glands]], and [[sebaceous glands]].

#### 3. [[Stratified Columnar Epithelium]]
*   **Features:** A relatively rare, usually two-layered thick epithelium. The basal cells are cuboidal and rest on the basal lamina, while the superficial layer consists of tall columnar cells.
*   **Functions:** Provides a robust passage for secretions and serves as an impermeable barrier.
*   **Locations:** Found lining some of the largest ducts of salivary glands, the fornix of conjunctiva, and the cavernous urethra in males.

#### 4. [[Transitional Epithelium]] (also known as Urothelium)
*   **Features:** Highly specialized to accommodate stretch and toxicity of urine. Its appearance changes based on the degree of distension:
    *   **Relaxed state (empty organ):** The epithelium appears 5–6 cell layers thick. The surface cells are large, dome-shaped cells (often termed umbrella cells).
    *   **Stretched state (distended organ):** The epithelium thins out to 2–3 cell layers, and the superficial cells flatten considerably.
*   **Unique Cellular Characteristics:** 
    *   The apical surfaces of the superficial cells contain thick intramembranous plaques (composed of intramembranous glycoproteins) that stain deeply eosinophilic. 
    *   Some superficial cells may undergo mitosis without cytokinesis, resulting in binucleated cells.
*   **Functions:** Provides a highly distensible barrier that protects underlying tissues from the hypertonic and acidic/toxic nature of urine. Tight junctions and plaques prevent urinary seepage.
*   **Locations:** Exclusive to the urinary tract: Renal pelvis, minor calyces, major calyces, [[ureter]], [[urinary bladder]], and parts of the [[urethra]].

> [!warning] Diagram Alert
> Cross-section comparing relaxed vs. stretched states of transitional epithelium showing umbrella cells and flattening

---

### Summary Table of Stratified Epithelia

| Epithelium Type | Superficial Cell Shape | Key Characteristics | Typical Locations |
| :--- | :--- | :--- | :--- |
| **Keratinized Stratified Squamous Epithelium** | Flat, dead | Lacks nuclei on surface; contains stratum corneum. | Epidermis of skin |
| **Nonkeratinized Stratified Squamous Epithelium** | Flat, alive | Nucleated surface cells; surface remains moist. | Esophagus, vagina, cornea, oral cavity |
| **Stratified Cuboidal Epithelium** | Cube-shaped | Usually 2-3 layers thick. | Ducts of sweat glands, salivary glands |
| **Stratified Columnar Epithelium** | Column-shaped | Basal cells cuboidal, apical cells columnar; relatively rare. | Cavernous urethra, large salivary ducts |
| **Transitional Epithelium / Urothelium** | Dome-shaped (relaxed) / Flat (stretched) | Contains umbrella cells, intramembranous plaques, capable of immense distension. | Urinary bladder, ureter, renal pelvis |

---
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
