---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 541
---

# Blastomycosis

### Blastomycosis of the Lung

**Aetiology**
*   **Blastomycosis** is an uncommon condition primarily affecting the pulmonary system.
*   **Causative Organism:** It is caused by *[[Blastomycosis|Blastomyces dermatitidis]]*, which is categorized as a medically important dimorphic fungus.

**Pathogenesis and Transmission**
*   **Source of Infection:** The organism resides in the environment, specifically in the ground and soil.
*   **Route of Entry:** Humans acquire the infection via the inhalation of fungal spores from the ground into the respiratory tract. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Blastomycosis from environmental soil habitation to human spore inhalation and subsequent systemic dissemination

**Pathological Features**
Following the inhalation of spores, the [[Anantomical development of lungs|lungs]] are the primary target organ, but the disease can disseminate systemically. The characteristic pathological presentations include:

1.  **Ghon's complex-like lesion**: The primary pulmonary focus can closely resemble the Ghon's complex typically seen in [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]]. 
2.  **Pneumonic consolidation**: The infection can lead to extensive inflammation and exudate in the lungs, presenting as a localized or diffuse pneumonic consolidation.
3.  **Cutaneous dissemination**: *Blastomyces dermatitidis* frequently disseminates from the lungs to the skin, resulting in the formation of multiple skin nodules.

**Summary of Key Features**

| Feature | Description |
| :--- | :--- |
| **Causative Agent** | *Blastomyces dermatitidis* (a dimorphic fungus) |
| **Transmission Mode** | Inhalation of spores from the ground |
| **Pulmonary Pathology** | Ghon's complex-like lesion, pneumonic consolidation |
| **Extrapulmonary Spread** | Multiple skin nodules |

**Mnemonic for Blastomycosis**
Remember the **"3 Bs of Blastomycosis"**:
*   **B**ug: *Blastomyces dermatitidis*
*   **B**reath: Acquired by inhaling spores from the ground.
*   **B**ody Bumps: Causes multiple skin nodules upon dissemination, alongside lung consolidation.

*Note: Additional details regarding the microscopic appearance (such as broad-based budding yeast forms), molecular diagnosis, and pharmacological management are not represented in the provided sources and should be independently verified.*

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
