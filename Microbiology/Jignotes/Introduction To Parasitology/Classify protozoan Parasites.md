---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Parasitology
up: 258
---

# Classify protozoan Parasites

### Classification of Protozoan Parasites

Protozoa are unicellular, eukaryotic organisms that perform all physiological functions within a single cell. Medically important protozoan parasites can be classified in three major ways: based on their mode of locomotion, their primary habitat within the human body, and their modern molecular taxonomy. 

> [!warning] Diagram Alert
> flowchart showing the classification of protozoa based on locomotion, habitat, and molecular taxonomy

---

### 1. Classification Based on Mode of Locomotion
Traditionally, protozoa are categorized into four major groups based on their ultrastructure and organs of locomotion.

*Mnemonic to remember the four morphological groups:* **FACS** (**F**lagellates, **A**moebas, **C**iliates, **S**porozoa).

| Group | Organ of Locomotion | Description | Examples of Human Pathogens |
| :--- | :--- | :--- | :--- |
| **Amoebas** | Pseudopodia | Move by extending temporary cytoplasmic projections. They feed by engulfing particles. | *[[Entamoeba histolytica]]*, *[[Naegleria fowleri]]*, *[[Acanthamoeba]]* |
| **Flagellates** | [[Flagella]] | Move by rotating long, whip-like thread extensions. Some have an undulating membrane. | *[[Giardia lamblia]]*, *[[Trichomonas vaginalis]]*, *[[Leishmaniasis\|Leishmania]]*, *[[Trypanosoma Brucei\|Trypanosoma]]* |
| **Ciliates** | Cilia | Move by the synchronous beating of numerous short, hair-like projections. | *[[Balantidium coli]]* (the only ciliate to cause human disease) |
| **Sporozoa** | None (in adult form) | Generally non-motile adult forms. They possess a specialized apical complex for host cell invasion. | *[[Plasmodium]]*, *[[Toxoplasma gondii]]*, *Cryptosporidium parvum* |

---

### 2. Classification Based on Habitat (Site of Infection)
From a clinical standpoint, protozoan parasites are often classified based on the primary organ system or tissue they infect in the human host.

#### A. Intestinal Protozoa
These organisms primarily parasitize the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and are typically transmitted via the fecal-oral route (ingestion of cysts).
*   **Pathogenic Amoeba:** *Entamoeba histolytica*
*   **Pathogenic Flagellate:** *Giardia lamblia*
*   **Pathogenic Ciliate:** *Balantidium coli*
*   **Intestinal Sporozoa:** *Cryptosporidium parvum*, *Cyclospora cayetanensis*, *Isospora belli*
*   **Commensals (Non-pathogenic):** *Entamoeba coli*, *Endolimax nana*, *Chilomastix mesnili*

#### B. Urogenital Tract Protozoa
These parasites infect the genitourinary system and are primarily transmitted via sexual contact.
*   **Pathogen:** *Trichomonas vaginalis* (exists only in the trophozoite stage; lacks a cyst form).

#### C. Blood and Tissue Protozoa
These parasites replicate in the bloodstream, reticuloendothelial system, or deep tissues. They are frequently transmitted by arthropod vectors.
*   **Malaria Parasites:** *[[Malaria|Plasmodium falciparum]]*, *Plasmodium vivax*, *Plasmodium ovale*, *Plasmodium malariae*
*   **Hemoflagellates:** *[[Leishmania donovani]]*, *[[Trypanosoma brucei]]*, *[[Trypanosoma cruzi]]*
*   **Other Tissue Parasites:** *Toxoplasma gondii*, *Babesia microti*

#### D. Free-Living (Opportunistic) Amoebae
These are naturally found in soil and water but can cause severe, opportunistic central nervous system infections or ocular infections in humans.
*   **Pathogens:** *Naegleria fowleri* (causes [[primary amoebic meningoencephalitis]]), *Acanthamoeba* (causes granulomatous amoebic encephalitis and [[keratitis]]), *[[Balamuthia mandrillaris]]*.

---

### 3. Molecular Classification (Cavalier-Smith System, 2000)
With advancements in molecular techniques, protozoa classification has been redefined based on [[Transcription|ribosomal RNA]] and protein sequences. Under this modern hierarchical system, human unicellular parasites are distributed across three distinct kingdoms:

#### Kingdom Protozoa
Unicellular, non-photosynthetic organisms lacking a cell wall.
*   **Subkingdom Archezoa:** Eukaryotes lacking [[mitochondria]] and typical Golgi bodies.
    *   *Phylum Metamonada:* *Giardia lamblia*
    *   *Phylum Parabasalia:* *Trichomonas vaginalis*
*   **Subkingdom Neozoa:** Have standard eukaryotic organelles.
    *   *Phylum Amoebozoa:* *Entamoeba*, *Acanthamoeba*
    *   *Phylum Percolozoa:* *Naegleria*
    *   *Phylum Euglenozoa:* *Leishmania*, *Trypanosoma*
    *   *Phylum Sporozoa (Apicomplexa):* *Plasmodium*, *Toxoplasma*, *[[Cryptosporidium]]*
    *   *Phylum Ciliophora:* *Balantidium*

#### Kingdom Fungi
Eukaryotic organisms possessing a cell wall containing chitin and beta-glucan.
*   *Phylum Microspora:* The Microsporidia (e.g., *Enterocytozoon bieneusi*, *Encephalitozoon*). Previously thought to be protozoa, they are now reclassified as opportunistic fungi.

#### Kingdom Chromista
Unicellular eukaryotic organisms that may exhibit plant-like evolutionary traits.
*   *Phylum Bigyra:* *Blastocystis hominis*.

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
