---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 229
---

# Types of spores

### Types of Fungal Spores

Fungi reproduce by forming different types of spores, which are critical for their dispersion, survival, and taxonomic classification. Spores are broadly divided into two major categories based on their mechanism of reproduction: sexual spores and asexual spores. 

> [!warning] Diagram Alert
> flowchart showing the classification of fungal spores into sexual and asexual types with their sub-classifications

### 1. Sexual Spores
Sexual spores are formed through meiosis (nuclear fusion) and are primarily used by mycologists to classify fungi into specific phyla. Fungi that exhibit a recognized sexual state are referred to as teleomorphs. 

| Type of Sexual Spore | Fungal Phylum | Example Organisms |
| :--- | :--- | :--- |
| **Zygospores** | Zygomycota | Zygomycetes (e.g., Rhizopus, [[Mucormycosis\|Mucor]]) |
| **Ascospores** | Ascomycota | [[Aspergillus]] |
| **Basidiospores** | Basidiomycota | Cryptococcus |

*Note:* Fungi that lack a known or observed sexual stage are traditionally classified under the phylum Deuteromycota, commonly referred to as Fungi imperfecti.

### 2. Asexual Spores
Asexual spores are formed by mitosis. They are the most common reproductive structures encountered in clinical specimens and diagnostic laboratory cultures. These spores are further categorized into vegetative spores and aerial spores. 

**Mnemonic for Asexual Spores:**
**A**ll **B**oys **C**an **C**reate **S**ome **M**agnificent **M**ycelia!
*   **A** = Arthrospore
*   **B** = Blastospore
*   **C** = Chlamydospore
*   **C** = Conidiospore (or Conidia)
*   **S** = Sporangiospore
*   **M** = Microconidia
*   **M** = Macroconidia

#### A. Vegetative Spores
These spores arise directly from the structural elements of the vegetative mycelium.

1.  **Arthrospore**: Formed by the fragmentation or disarticulation of septate hyphae into individual, thick-walled cells. 
    *   *Examples*: Coccidioides, Trichosporon.
2.  **Blastospore**: Formed by a simple budding process from a parent yeast cell. 
    *   *Example*: [[Candida Albicans|Candida]] species.
3.  **Chlamydospore**: Thick-walled, highly resistant resting spores formed by the rounding and enlargement of a segment within the hyphae. They help the fungus survive in unfavorable environmental conditions.
    *   *Example*: Candida albicans.

> [!warning] Diagram Alert
> line drawing comparing the morphology of an arthrospore, a blastospore, and a chlamydospore

#### B. Aerial Spores
These spores are borne on specialized aerial structures that project above the surface of the culture medium or host tissue.

1.  **Conidiospore (or Conidia)**: Free, asexual spores that are not enclosed in a sac. They are borne externally on the tips or sides of specialized hyphae known as conidiophores.
    *   *Example*: Aspergillus.
2.  **Sporangiospore**: Spores enclosed within a sac-like structure called a sporangium, which is supported by a stalk known as a sporangiophore. When mature, the sac ruptures to release the spores.
    *   *Example*: Zygomycetes.
3.  **Microconidia**: Small, single-celled, and usually round or pyriform asexual spores. 
    *   *Example*: Dermatophytes (e.g., [[Trichophyton]]).
4.  **Macroconidia**: Large, multi-septate (multicellular) asexual spores that can be spindle-shaped, club-shaped, or pencil-shaped. 
    *   *Example*: Dermatophytes (e.g., [[Microsporum]], [[Epidermophyton]]).

| Type of Asexual Spore | Origin / Structure | Classic Example |
| :--- | :--- | :--- |
| **Arthrospore** | Fragmentation of hyphae | Coccidioides, Trichosporon |
| **Blastospore** | Budding from a parent cell | Candida |
| **Chlamydospore** | Thick-walled resting segment within hyphae | Candida albicans |
| **Conidiospore** | External on conidiophores | Aspergillus |
| **Sporangiospore** | Enclosed in a sporangium sac | Zygomycetes |
| **Microconidia** | Small, single-celled structure | Dermatophytes |
| **Macroconidia** | Large, multi-septate structure | Dermatophytes |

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
