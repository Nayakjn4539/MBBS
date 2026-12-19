---
status: pending
tags: []
subject: Microbiology
topic: Trematodes
up: 298
---

# Schistosoma Mansoni

### Schistosoma mansoni Overview

*   **Classification:** It belongs to the class of Trematodes and is commonly known as a Blood fluke.
*   **Disease:** Causes [[Intestinal schistosomiasis]] (Mansonian schistosomiasis).
*   **Geographical Distribution:** Highly endemic in Africa, the Caribbean Islands (West Indies), South America (specifically Brazil and Argentina), Madagascar, and the Arabian Peninsula. No cases have been reported in India so far.

### Habitat
*   **Adult Worms:** The adults reside in the Mesenteric veins that drain the Sigmoidorectal region.

### Morphology

| Morphological Form | Key Characteristics |
| :--- | :--- |
| **Adult Worm** | Cylindrical, thick, fleshy bodies covered by a tuberculated, syncytial tegument. Sexes are separate (diecious); the male has a long groove (gynecophoric canal) in which the thinner female resides for continuous mating. |
| **Egg** | Unembryonated when laid. Characterized by a prominent Lateral spine. They measure 110–175 µm × 45–70 µm. The eggs are non-operculated and their shells are acid-fast. |
| **Larva** | The infective form is the Fork-tailed cercaria. Unlike many other trematodes, schistosomes lack rediae and metacercariae stages, and their cercariae do not have a pharynx. |

> [!warning] Diagram Alert
> Schistosoma mansoni egg showing the characteristic lateral spine and non-operculated structure

### Life Cycle

> [!warning] Diagram Alert
> Life cycle of Schistosoma mansoni showing definitive host humans and intermediate host Biomphalaria snails

*   **Definitive Host:** Humans act as the primary definitive host; monkeys, chimpanzees, and dogs can sometimes act as reservoir and definitive hosts.
*   **Intermediate Host:** Fresh water snails of the genus Biomphalaria. (Note: Schistosomes do not require a second intermediate host).
*   **Infective Form:** Fork-tailed cercaria.
*   **Mode of Transmission:** Direct skin penetration by free-living cercariae when humans come into contact with contaminated fresh water.
*   **Prepatent Period:** Approximately 5 weeks (35 days).

### Pathogenesis & Clinical Features
The pathogenesis of *Schistosoma mansoni* occurs in three main stages, largely driven by the host's immune response to deposited eggs.

**1. Cercarial Dermatitis (Swimmer's Itch)**
*   Develops 2 to 3 days after initial Cercaria invasion.
*   Presents as an itchy, maculopapular rash on the affected areas of the skin.

**2. Acute Schistosomiasis (Katayama Fever)**
*   Typically arises 2 to 10 weeks (or after 40 days) post-infection.
*   Triggered by a massive immune response to heavy egg deposition, leading to circulating immune complexes and a serum sickness-like illness.
*   Clinical presentation includes high fever, generalized Lymphadenopathy, Hepatosplenomegaly, and marked peripheral blood [[Pulmonary Eosinophilia|Eosinophilia]].

**3. Chronic Schistosomiasis**
*   **Intestinal Disease:** Eggs become trapped in the small venules and are carried into the intestine. This deposition leads to mucosal hyperplasia, ulcers, micro-abscess formation, and pseudopolyposis presenting with blood loss.
*   **Hepatosplenic Disease:** Eggs swept into the liver via the portal circulation evoke a strong Granulomatous response. This can result in hepatomegaly, [[Portal hypertension]], and ascites.
*   **Ectopic Lesions:**
    *   **Lungs:** Collateral circulation can lodge eggs in the lungs, causing granuloma formation, pulmonary emboli, pulmonary hypertension, and Cor pulmonale (right-sided heart failure).
    *   **Kidneys:** Deposition of circulating immune complexes in the glomerular membrane can cause nephrosclerosis and kidney failure.
    *   **Central Nervous System:** Can lead to spinal cord schistosomiasis and myelopathy.
*   **Associated Infections:** Chronic schistosomiasis is associated with secondary bacterial infections, particularly with [[Gram Negative Bacilli infections#Salmonella species|Salmonella species]].

> **Mnemonic for *Schistosoma mansoni*:** 
> **M**esenteric veins (Habitat)
> **A**frica & South America (Endemic regions)
> **N**on-operculated eggs
> **S**nail (*Biomphalaria* intermediate host)
> **O**va have a lateral spine
> **N**eed skin penetration (Transmission)
> **I**ntestinal schistosomiasis (Disease)

### Laboratory Diagnosis

| Diagnostic Method | Description / Findings |
| :--- | :--- |
| **Stool Microscopy** | Primary diagnostic tool. Identifies the characteristic non-operculated eggs with a Lateral spine. Multiple specimens may be required, and concentration methods like centrifugal sedimentation are recommended. |
| **Kato Thick Smear** | Used specifically for the quantitation of eggs in stool specimens to assess worm burden. |
| **Hatching Test** | Involves diluting eggs in water and passing a perpendicular light beam through the top of the water to observe the hatching of motile Miracidia. |
| **Rectal Biopsy** | Histopathological demonstration of lateral-spined eggs in mucosal biopsy material. Egg shells are acid-fast and can be visualized using a modified [[National Tuberculosis Elimination Program\|Ziehl-Neelsen stain]] (using 0.25-0.5% sulfuric acid). |
| **Antigen Detection** | Detection of Circulating Cathodic Antigen (CCA) in urine, and Circulating Anodic Antigen (CAA) or Soluble Egg Antigen (SEA) in serum. |
| **Antibody Detection** | Serum antibodies can be detected utilizing ELISA and Enzyme-linked Immunoelectrotransfer Blot (EITB) formats. |

### Treatment and Prevention

*   **Drug of Choice:** [[Praziquantel]] (given as 20 mg/kg, in two divided doses for 1 day in adults).
*   **Alternative Treatment:** Oxamniquine is also highly effective.
*   **Prevention:** Sanitary disposal of human feces, treatment of infected persons, and control of the intermediate snail host using molluscicides such as metaldehyde, methiocarb, or metal salts (iron/aluminum sulfate). Avoid wading or swimming in potentially contaminated fresh water.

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
