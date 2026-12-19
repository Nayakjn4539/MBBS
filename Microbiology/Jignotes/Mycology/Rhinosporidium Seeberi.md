---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 243
---

# Rhinosporidium Seeberi

### Etiology and Epidemiology
*   Rhinosporidium seeberi is the causative agent of [[rhinosporidiosis]].
*   It is classified as a lower aquatic fungus, although its taxonomic status remains controversial, and it is also believed by some to be a hydrophilic protist.
*   The main source of infection is stagnant water.
*   Transmission occurs via the inhalation of fungal spores while taking a bath in contaminated ponds and rivers.
*   The disease is highly endemic in tropical countries, most notably in Sri Lanka and India.
*   Within India, it is predominantly found in Tamil Nadu, Kerala, Odisha, and Andhra Pradesh.

### Clinical Manifestations
*   Rhinosporidiosis presents as a chronic granulomatous disease.
*   The condition is clinically characterized by the formation of large, friable polyps.
*   **Primary Site:** The nose is the most common site for these lesions.
*   **Extranasal Sites:** Occasionally, the polyps can also involve the conjunctiva, ears, [[larynx]], bronchus, and genitalia.

### Laboratory Diagnosis
*   **Histopathology:** Diagnosis relies heavily on the histopathology of the excised polyps. 
*   **Microscopic Hallmark:** Tissue sections demonstrate large spherules (acting as large sporangia) that measure up to 350 µm in size.
*   These spherules contain numerous endospores, with each endospore measuring 6-9 µm in size.
*   **Staining:** While routine stains can be used, the organism is stained much better with the mucicarmine stain.
*   **Culture:** Rhinosporidium seeberi has not been cultivated yet on any artificial culture media.

> [!warning] Diagram Alert
> cross section of a nasal polyp showing large thick-walled spherules or sporangia filled with tiny round endospores surrounded by granulomatous inflammation

### Treatment 
*   **Surgical:** Radical surgery combined with cauterization is the mainstay of treatment.
*   **Medical:** [[Dapsone]] has been found to be an effective pharmacological therapy.
*   **Prognosis:** Recurrence of the disease is a common complication even after appropriate management.

### Summary Table: Key Characteristics of Rhinosporidiosis

| Feature | Description |
| :--- | :--- |
| **Causative Agent** | Rhinosporidium seeberi |
| **Habitat / Source** | Stagnant water (ponds and rivers) |
| **Endemic Regions** | India and Sri Lanka |
| **Key Clinical Finding** | Large, friable polyps (mainly in the nose) |
| **Pathognomonic Feature** | Large spherules filled with endospores |
| **Stain of Choice** | Mucicarmine stain |
| **Cultivation** | Not possible (uncultivable) |
| **Primary Treatment** | Radical surgery with cauterization and Dapsone |

### Mnemonic for Rhinosporidiosis: **P O N D S**
*   **P**olyps (characterized by large, friable fleshy masses)
*   **O**phthalmic and Nasal involvement (conjunctiva and nose are common sites)
*   **N**on-cultivable organism
*   **D**apsone is the medical treatment of choice
*   **S**pherules with endospores / **S**tagnant water exposure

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
