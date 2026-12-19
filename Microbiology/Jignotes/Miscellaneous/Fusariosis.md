---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 620
---

# Fusariosis

### Overview of Fusariosis

Fusariosis is an opportunistic fungal infection caused by Fusarium species. These organisms are ubiquitous filamentous fungi that primarily act as soil saprophytes and plant saprophytes worldwide. While they rarely cause infections in healthy individuals, they act as significant opportunistic pathogens in individuals with compromised immunity.

### Pathogenesis and Clinical Manifestations

The clinical presentation of Fusariosis strictly depends on the immune status of the host. The fungus is known to be highly angioinvasive in susceptible individuals. 

| Host Immune Status | Typical Clinical Manifestations |
| :--- | :--- |
| **Immunocompetent Individuals** | • **[[Keratitis]]**: Frequently seen in individuals who wear [[contact lenses]].<br>• **[[Onychomycosis]]**: Localized fungal infection of the nail bed.<br>• **[[Mycetoma\|Eumycetoma]]**: Localized chronic subcutaneous infection presenting with white granules (a form of Madura foot). |
| **Immunocompromised Patients** (e.g., severe [[Neutropenia]], Hematologic malignancies) | • **Pulmonary infection**: Often severe and angioinvasive.<br>• **Sinus infection**: Invasive fungal sinusitis.<br>• **Disseminated fusariosis**: Widespread systemic infection characterized by frequent, widespread Skin lesions. |

### Laboratory Diagnosis

Accurate diagnosis relies on the isolation of the fungus in culture and the identification of its characteristic microscopic morphology.

*   **Culture Characteristics:**
    *   **Medium:** Grows rapidly on Sabouraud Dextrose Agar (SDA) at 25°C.
    *   **Macroscopic Morphology:** The colonies appear as woolly to cottony, flat, and spreading. 
    *   **Pigmentation:** The colonies typically exhibit a **white to pink** coloration.
*   **Microscopic Features (Lactophenol Cotton Blue mount):**
    *   **Hyphae:** Characterized by hyaline septate hyphae.
    *   **Microconidia:** Typically round or oval in shape.
    *   **Macroconidia:** Large, multicellular, and distinctively **sickle-shaped**.
    *   **Chlamydospores:** Thick-walled resting spores may also be present.

> [!warning] Diagram Alert
> Microscopic morphology of Fusarium species showing hyaline septate hyphae, round microconidia, and the characteristic sickle shaped large macroconidia

### Mnemonic for Fusariosis

To remember the key clinical and microbiological features of *Fusarium*, use the mnemonic **SICKLE** (referencing its classic macroconidia shape):

*   **S** - **Sickle-shaped macroconidia** (diagnostic microscopic feature)
*   **I** - **Immunocompromised patients** (at high risk for disseminated disease)
*   **C** - **Contact lens wearers** (at risk for keratitis)
*   **K** - **Keratitis** (classic presentation in healthy hosts)
*   **L** - **Lesions** on the skin (frequent finding in disseminated disease)
*   **E** - **Eumycetoma** (causes white grain mycetoma)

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
