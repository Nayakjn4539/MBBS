---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 542
---

# Coccidioidomycosis

### Etiology and Transmission
**Coccidioidomycosis** is a fungal infectious disease that primarily affects the lung and is caused by the dimorphic fungus known as **Coccidioides immitis**. 
*   **Morphology of the organism:** It typically appears as spherical spores or a cyst containing endospores in host tissues.
*   **Mode of Transmission:** The infection is typically acquired via the inhalation of spores from the environment. Additionally, human infection can be acquired through close contact with infected dogs.

> [!warning] Diagram Alert
> Microscopic appearance of a lung granuloma with Coccidioides immitis showing characteristic thick-walled cysts containing endospores

### Pathogenesis and Pulmonary Lesions
The primary site of infection for Coccidioidomycosis is the respiratory tract. The host tissue mounts a specific immune response leading to characteristic morphological changes:
*   **Granulomatous Inflammation:** The organism triggers a strong granulomatous response, resulting in the formation of a peripheral parenchymal granuloma in the lung. 
*   **Abscess Formation:** Alongside granulomas, the infection can also lead to the formation of [[abscesses]].
*   **Type of Necrosis:** The center of the granulomatous lesions typically undergoes **caseous necrosis**. This specific type of cell death features a "cheese-like" appearance and is pathologically a combination of both coagulative necrosis and liquefactive necrosis.

### Microscopic Features
Microscopic evaluation of lung biopsies or cytological specimens reveals distinct characteristics:

| Feature | Description |
| :--- | :--- |
| **Inflammatory Infiltrate** | Granulomas composed of macrophages, epithelioid cells, and giant cells. |
| **Tissue Necrosis** | Central caseous necrosis within the granulomatous nodules. |
| **Fungal Morphology** | Pathognomonic presence of a large organism cyst (spherule) containing multiple endospores. |

### Extrapulmonary Dissemination
While the infection originates in the lungs, it has a tendency for systemic distribution in severe or immunocompromised cases. 
*   **Central Nervous System:** It can spread to the meninges, causing a severe and potentially fatal **fungal meningitis** (Cryptococcus, Candida, Mucor, and Aspergillus are other fungi implicated in this category). 
*   **Systemic Lesions:** Disseminated Coccidioidomycosis can present with granulomas and abscesses in various other systemic organs throughout the body.

### Mnemonic
To easily recall the core pathological features of Coccidioidomycosis, remember the acronym **C-O-C-C-I**:
*   **C**aseous necrosis (combination of coagulative + liquefactive necrosis)
*   **O**rganism cyst containing endospores
*   **C**anine contact (can be acquired by close contact with infected dogs)
*   **C**NS involvement (spreads to meninges causing fungal meningitis)
*   **I**mmitis (*Coccidioides immitis* is the dimorphic causative agent)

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
