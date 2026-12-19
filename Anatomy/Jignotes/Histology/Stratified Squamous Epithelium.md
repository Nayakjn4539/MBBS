---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 51
---

# Stratified Squamous Epithelium

### General Characteristics of Stratified Squamous Epithelium

Stratified squamous epithelium is a robust, multi-layered tissue designed primarily to withstand mechanical stress and abrasion. 

*   **Structure & Cellular Arrangement:** 
    *   It consists of several layers of cells, making it a [[stratified epithelium]].
    *   Only the deepest layer of cells, known as the basal cell layer, rests on the basal lamina (basement membrane). 
    *   **Basal Cells:** These cells are typically cuboidal or columnar with large, rounded, or oval nuclei. They function as stem cells, dividing mitotically to continuously generate new cells that migrate toward the surface.
    *   **Superficial Cells:** As cells migrate superficially, they gradually decrease in size and become increasingly flattened (squamous cells). 
*   **Classification:** Based on the presence or absence of a dead, keratin-filled top layer, it is subdivided into two main types: **Keratinized** and **Non-keratinized**.

> [!warning] Diagram Alert
> Cross-section comparing the layers of keratinized versus non-keratinized stratified squamous epithelium, highlighting the presence or absence of nuclei in the superficial flattened cells

---

### 1. Keratinized Stratified Squamous Epithelium

This specialized epithelium is adapted to withstand severe mechanical stress, drying, and significant abrasion.

*   **Key Histological Features:**
    *   The most superficial cells are completely dead and lack nuclei (anucleate cells). 
    *   The cytoplasm of these surface cells is entirely filled with dense keratin filaments.
    *   These dead, scale-like cells form a tough, water-resistant top layer known as the stratum corneum.
    *   Cells immediately below the stratum corneum often contain deeply staining keratohyalin granules.
*   **Locations:**
    *   Forms the [[epidermis]] of the [[skin]] (both thick skin and thin skin).
    *   Specific mucocutaneous junctions (e.g., lips, distal anal canal).
*   **Primary Functions:**
    *   Protects deeper structures against mechanical injuries and friction.
    *   Prevents water loss (desiccation) due to the presence of extracellular lipids.
    *   Acts as a highly effective barrier against microbial infection.

---

### 2. Non-Keratinized Stratified Squamous Epithelium

This epithelium provides protection against abrasion but is located in areas that are continuously kept moist by glandular secretions.

*   **Key Histological Features:**
    *   Lacks a stratum corneum.
    *   The cells in the uppermost superficial layer remain alive and retain their flattened nuclei.
    *   While they may contain some keratin, they do not completely fill with it and do not undergo the dry, hardening process seen in the epidermis.
*   **Locations:** Always lines a moist mucosa.
    *   **V**agina
    *   **E**sophagus
    *   **C**ornea
    *   **O**ral cavity
    *   **P**harynx ([[Oropharynx]] and [[Laryngopharynx]])
    *   **T**onsils (e.g., [[Palatine tonsil]])
    *   **V**ocal folds (true vocal cords)

> **Mnemonic for Locations of Non-Keratinized Stratified Squamous Epithelium:**
> **V**ery **E**nergetic **C**ats **O**ften **P**lay **T**ogether **V**ocally.
> *(**V**agina, **E**sophagus, **C**ornea, **O**ral cavity, **P**harynx, **T**onsil, **V**ocal folds)*

*   **Primary Functions:**
    *   Provides a protective barrier against pathogenic organisms and physical abrasion while preserving moisture.

---

### 3. Parakeratinized Epithelium (Transitional Variant)

*   **Key Histological Features:** This is an intermediate form where the superficial cells are highly keratinized and form a stratum corneum, but importantly, they *retain their nuclei*.
*   **Locations:** Found in areas of the oral cavity subjected to severe chewing friction, known as the masticatory mucosa (e.g., the [[hard palate]] and the [[gingiva]]).

---

### Comparison of Stratified Squamous Epithelia

| Feature | Keratinized Stratified Squamous Epithelium | Non-Keratinized Stratified Squamous Epithelium |
| :--- | :--- | :--- |
| **Superficial Cells** | Dead, completely flattened squames | Live, flattened cells |
| **Nuclei in Top Layer** | Absent (anucleate cells) | Present |
| **Stratum Corneum** | Present (thick layer of dead cells) | Absent |
| **Moisture** | Dry (exposed to air) | Always moist (mucosa) |
| **Key Locations** | Epidermis of skin | Esophagus, [[Vagina]], [[Cornea]], [[Oral cavity]] |
| **Primary Role** | Withstand severe abrasion and prevent desiccation | Withstand moderate abrasion in moist environments |

---

### Applied Clinical Anatomy

*   **[[Squamous Cell Carcinoma]]:** A malignant tumor arising from the squamous cells of the skin, respiratory tract, or gut. In the skin, it typically arises in sun-exposed areas (UV light damage) in older individuals.
*   **[[Metaplasia]]:** Chronic irritation can cause one type of epithelium to transition into stratified squamous epithelium. For example, chronic acid reflux can alter the esophageal lining (though usually columnar metaplasia occurs here, the reverse happens in the respiratory tract where smoking converts ciliated pseudostratified columnar epithelium to stratified squamous).
*   **Vitamin A Deficiency:** Inadequate Vitamin A can lead to abnormal, pathological keratinization of epithelial surfaces that are normally non-keratinized, leading to dryness and susceptibility to infection.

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
