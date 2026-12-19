---
status: pending
tags: []
subject: Microbiology
topic: Hepatobiliary Infections
up: 541
---
# Toxocariasis

**Etiology**
*   **Causative Agents:** Toxocara canis (most common, from dogs) and Toxocara cati (from cats).
*   **Classification:** Somatic nematodes / Animal nematodes that rarely infect humans but cause accidental zoonotic infections.

**Transmission and Life Cycle**
*   **Definitive Host:** Dogs (*T. canis*) and cats (*T. cati*).
*   **Accidental Host / Paratenic Host:** Humans.
*   **Infective Form:** Embryonated eggs containing infective larvae.
*   **Mode of Transmission:** Ingestion of food, water, or soil contaminated with dog or cat feces containing infective eggs.

> [!warning] Diagram Alert
> flowchart showing transmission of toxocara eggs from dog/cat feces in soil to human ingestion, larval hatching in intestine, and hematogenous migration to the liver and other organs

**Pathogenesis and Hepatobiliary Involvement**
*   Humans are dead-end hosts; the parasite cannot complete its life cycle, so the larvae do not mature into adult worms in humans.
*   Following ingestion, eggs hatch in the small intestine and release larvae.
*   The larvae penetrate the [[intestinal mucosa]] and migrate via the portal circulation and systemic circulation to various somatic organs.
*   **Hepatobiliary Impact:** The liver is the first major and most frequently affected organ. The wandering larvae induce an intense local [[Termination of Acute Inflammatory Response|inflammatory response]], leading to the formation of eosinophilic granulomas and microabscesses within the hepatic parenchyma.

**Clinical Manifestations**
Depending on the site of larval migration, the infection primarily presents as one of two distinct clinical syndromes:

| Clinical Syndrome | Clinical Presentation & Features |
| :--- | :--- |
| **Visceral Larva Migrans (VLM)** | Most common in preschool children with a history of pica (eating dirt). Systemic migration causes [[Chronic Liver Disease\|hepatomegaly]], hepatitis, fever, abdominal pain, and respiratory symptoms like Loeffler's syndrome (severe pneumonitis with marked eosinophilia). |
| **[[Ocular Larva Migrans]] (OLM)** | Usually seen in older children and adults. Presents as unilateral visual impairment, strabismus, and the formation of a granulomatous lesion in the retina that can mimic retinoblastoma. |

**Laboratory Diagnosis**
*   **Blood Profile:** Marked peripheral blood eosinophilia and an elevated gamma globulin level (hypergammaglobulinemia) are hallmark features.
*   **Serology:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] for the detection of parasite-specific [[Antibody]] is the diagnostic test of choice to confirm exposure and systemic infection.
*   **Histopathology / Tissue Biopsy:** [[Liver biopsy]] or tissue samples from other affected organs may occasionally reveal the trapped larvae surrounded by dense eosinophilic granulomas.
*   **Stool Microscopy:** *Not useful*. Because adult worms do not develop in the human intestine, eggs are never excreted in human feces.

**Treatment and Management**
*   **Mild or Asymptomatic Cases:** Often self-limiting; observation and symptomatic management may be sufficient.
*   **Anthelminthic Therapy:** [[Albendazole]] is the drug of choice. Alternatively, [[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC) given as 100 mg thrice daily for 3 weeks is highly effective at killing the migrating larvae. 
*   **Adjunctive Therapy:** Corticosteroids (e.g., prednisone) are indicated for severe cases to reduce the intense inflammatory response, particularly in myositis, central nervous system involvement, or active ocular disease.

**Mnemonic**
To remember the key features of Toxocariasis, use the mnemonic **TOXOCARA**:
*   **T** – Transmitted by dogs and cats
*   **O** – Ocular Larva Migrans
*   **X** – X-rays may show pulmonary infiltrates (Loeffler's syndrome)
*   **O** – Ova ingested from contaminated soil (Pica)
*   **C** – Corticosteroids for severe inflammation
*   **A** – Albendazole is the drug of choice
*   **R** – Raised [[Neutrophil Structure and Function|eosinophils]] (marked eosinophilia)
*   **A** – Abnormal liver (Hepatomegaly / Visceral Larva Migrans)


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
