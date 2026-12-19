---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Parasitology
up: 256
---
# Types of parasites

### Definition of Parasite
A parasite is a living organism that lives in or upon another organism (the host) and derives nutrients directly from it without providing any benefit in return. In Medical Parasitology, the primary focus is on protozoa and helminths (animal parasites).

> [!warning] Diagram Alert
> flowchart showing the classification of parasites based on habitat and dependency on the host

### Classification Based on Habitat (Location in Host)
*   **Ectoparasite**:
    *   Inhabits the surface of the body of the host without penetrating into the tissues.
    *   Many act as important vectors for transmitting pathogenic microbes.
    *   The condition caused by these surface-dwelling parasites is specifically termed an **infestation**.
    *   *Examples*: [[Fleas]], [[ticks]], [[lice]].
*   **Endoparasite**:
    *   Lives within the body or internal tissues of the host.
    *   The condition caused by these internal parasites is termed an **[[Hospital Infection Control|infection]]**.
    *   *Examples*: *Leishmania species*, *Plasmodium species*.

### Classification Based on Dependency and Nature of Relationship
*   **Obligate parasite**:
    *   A parasite that cannot exist or complete its life cycle without a host. It is entirely dependent on the host for survival.
    *   *Examples*: *[[Toxoplasma gondii]]*, *Plasmodium species*.
*   **Facultative parasite**:
    *   An organism that can live an independent, free-living existence but can also exist as a parasite when the opportunity arises.
    *   *Examples*: *[[Naegleria fowleri]]*, *Acanthamoeba species*.
*   **Accidental parasite**:
    *   A parasite that attacks an unusual or unintended host instead of its natural target. 
    *   *Example*: *[[Echinococcus granulosus]]* infecting humans (man acts as a dead-end intermediate host).
*   **Aberrant parasite** (or **Wandering parasite**):
    *   A parasite that wanders to an unusual site or organ within the host where it cannot continue its normal development or complete its life cycle.
    *   *Example*: *Toxocara canis* migrating to the human eye.

### Summary of Parasite Types

| Type of Parasite | Key Characteristic | Common Examples |
| :--- | :--- | :--- |
| **Ectoparasite** | Lives on the body surface (causes infestation) | Fleas, ticks |
| **Endoparasite** | Lives inside the body (causes infection) | *[[Leishmaniasis\|Leishmania]]*, *[[Plasmodium]]* |
| **Obligate parasite** | Strictly requires a host to survive | *Toxoplasma gondii*, *Plasmodium* |
| **Facultative parasite** | Can be free-living or parasitic | *Naegleria fowleri*, *[[Acanthamoeba]]* |
| **Accidental parasite** | Infects an unusual/unintended host | *Echinococcus granulosus* in humans |
| **Aberrant parasite** | Wanders to an unusual site within the host | *Toxocara canis* in the human eye |

**Mnemonic to remember parasite types based on dependency:**
**OFAA** (Think: "Parasites are **O**ften **F**ound **A**round **A**nimals")
*   **O**bligate
*   **F**acultative
*   **A**ccidental
*   **A**berrant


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
