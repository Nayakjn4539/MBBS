---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 606
---

# Parasitic Enterocolitis

### Classification of Intestinal Parasites
Parasitic enterocolitis refers to the inflammation and infection of the intestinal tract caused by parasitic organisms. These are broadly classified into two main kingdoms: **Protozoa** (single-celled) and **Metazoa / Helminths** (multicellular worms). 

| **Category** | **Important Pathogens** |
| :--- | :--- |
| **Protozoa** | *[[Entamoeba histolytica]]*, *[[Giardia lamblia]]*, *Cryptosporidium parvum*, *[[Balantidium coli]]*, *[[Isospora]]*, *[[Cyclospora]]* |
| **Metazoa (Helminths) - Nematodes (Roundworms)** | *[[Ascaris lumbricoides]]*, *[[Ancylostoma duodenale]]*, *[[Hookworm Infection\|Necator americanus]]*, *[[Strongyloides stercoralis]]*, *[[Enterobius vermicularis]]*, *[[Trichuris trichiura]]* |
| **Metazoa (Helminths) - Cestodes (Tapeworms)** | *[[Taenia solium]]*, *[[Taenia saginata]]* |

---

### 1. Protozoal Enterocolitis

#### A. Amoebiasis
Caused by *Entamoeba histolytica*, which is endemic in tropical and subtropical countries. Infection is transmitted via the fecal-oral route by the ingestion of contaminated food or water containing mature cysts.

*   **Pathogenesis and Morphology:** 
    *   Excystation occurs in the gut, releasing trophozoites that invade the large intestinal mucosa (commonly cecum, ascending colon, sigmoid, and rectum).
    *   The amoebae burrow through the crypts down to the muscularis mucosae (which acts as a barrier), and then fan out laterally, creating characteristic **flask-shaped ulcers**.
    *   The ulcer crater contains liquefactive necrosis with very few inflammatory cells. Trophozoites are primarily found at the advancing edges of the ulcer and characteristically contain ingested red blood cells.
*   **Complications:** 
    *   **Amoeboma**: Excessive granulation tissue forming a napkin-ring-like constrictive lesion in the intestine, which can clinically mimic a colonic neoplasm.
    *   **[[Amoebic liver abscess]]**: Parasites penetrate portal vessels and travel to the liver, forming abscesses filled with characteristic odorless, brown, pasty **chocolate or anchovy sauce-like pus**.

> [!warning] Diagram Alert
> Illustration showing the cross-section of the colonic wall with a characteristic flask-shaped ulcer extending to the muscularis mucosae, with E. histolytica trophozoites at the ulcer margins

#### B. Giardiasis
Caused by *Giardia lamblia* (also called *G. intestinalis*). It is a pathogenic intestinal protozoan with a worldwide distribution, transmitted via the fecal-oral route (often water-borne). It is highly resistant to chlorine levels in tap water.
*   **Clinical Features:** Frequently occurs in campers/hikers, earning the names **"Backpacker's diarrhea"** or **"beaver fever"**. 
*   **Pathology:** After ingestion of cysts, excystation occurs in the stomach, and the released trophozoites migrate to the duodenum and proximal jejunum where they attach to the mucosa and replicate, causing [[Bile Salts|steatorrhea]] (fatty, foul-smelling stools), malabsorption, and weight loss.

#### C. Cryptosporidiosis
Caused by *Cryptosporidium parvum*. 
*   **Clinical Relevance:** A major cause of severe, watery diarrhea, particularly in immunocompromised individuals (e.g., patients with [[AIDS]]). 
*   **Diagnosis:** Diagnosed by detecting oocysts in the stool using a **modified Ziehl-Neelsen stain** (AFB stain), where they appear as bright red, acid-fast structures.

---

### 2. Helminthic Enterocolitis

#### A. Nematodes (Roundworms)
*   **[[Hookworm infection]]**: Caused by *Ancylostoma duodenale* and *Necator americanus*. The adult worms attach to the intestinal mucosa and suck blood, leading to chronic blood loss and severe **[[iron deficiency anemia]]**. Diagnosis is made by identifying thin-shelled, oval, colorless eggs containing 4-8 granular cells in a fresh stool sample.
*   **[[Enterobiasis]] (Pinworm)**: Caused by *Enterobius vermicularis*. Female worms migrate to the perianal folds at night to lay eggs, causing severe perianal itching (pruritus ani). Diagnosis is best achieved using the **cellophane tape technique** (transparent adhesive tape applied to perianal skin to collect eggs).
*   **[[Trichuriasis]] (Whipworm)**: Caused by *Trichuris trichiura*. Diagnosed by characteristic barrel-shaped (or tray-shaped) eggs with transparent, rounded mucous plugs at both poles.
*   **[[Ascariasis]]**: Caused by *Ascaris lumbricoides*. Heavy worm burdens can physically block the lumen, leading to [[Intestinal Obstruction in neonate|intestinal obstruction]].

> **Mnemonic for Nematode Transmission:**
> **EAT** = Ingested via eggs (**E**nterobius, **A**scaris, **T**richuris)
> **SAN** = Penetrate through the skin (**S**trongyloides, **A**ncylostoma, **N**ecator)

#### B. Cestodes (Tapeworms)
*   *Taenia solium* (Pork tapeworm) and *Taenia saginata* (Beef tapeworm).
*   Transmission occurs by eating raw or undercooked meat containing infective larvae.
*   **[[Cysticercosis]]**: A severe complication unique to *Taenia solium*. If a human accidentally ingests the *eggs* of T. solium (via fecal-oral contamination), the larvae hatch, penetrate the intestinal wall, and disseminate via the bloodstream to form cysts in various organs, most dangerously in the brain (**[[neurocysticercosis]]**).

---

### 3. Laboratory Diagnosis of Intestinal Parasites

Microscopic and chemical evaluation of feces is essential for the diagnosis of parasitic enterocolitis. Routine methods include:

| **Laboratory Test** | **Primary Use / Diagnostic Target** |
| :--- | :--- |
| **Direct saline wet mount** | Detection of motile trophozoites, helminth ova, and larvae. |
| **Direct iodine wet mount** | Highlights internal structures and nuclei of protozoal cysts (Note: iodine kills trophozoites and stops motility). |
| **Formol-ethyl acetate concentration** | Sedimentation technique used for maximum recovery and concentration of protozoal cysts, helminth ova, and larvae. |
| **Cellophane tape technique** | Specific for recovering ova of *Enterobius vermicularis* from perianal folds. |
| **AFB stain (Modified Ziehl-Neelsen)** | Identification of acid-fast oocysts of *[[Cryptosporidium]]*, *Isospora*, and *Cyclospora*. |
| **Trichrome stain** | Permanent staining of fecal smears for detailed morphology of protozoal cysts and trophozoites. |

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
