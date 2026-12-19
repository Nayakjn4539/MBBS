---
status: pending
tags: []
subject: Microbiology
topic: Git
up: 529
---

# Strongyloidiasis

Strongyloidiasis is a parasitic disease caused by the intestinal nematode known as [[Strongyloides stercoralis]], commonly referred to as the "threadworm" or "military worm". It is unique among human helminths due to its ability to complete a full life cycle both inside the human host (via autoinfection) and externally in the soil. 

#### Morphology of the Parasite
The parasite exists in three primary morphological forms:
*   **Adult Worm:** The parasitic female is parthenogenic (reproduces without a male) and resides in the mucosal epithelium of the small intestine (jejunum and duodenum).
*   **Egg:** Oval, thin-shelled, and embryonated. Eggs are rarely seen in stool because they hatch rapidly in the [[intestinal mucosa]].
*   **Larval Stages:** 
    *   **Rhabditiform larva (L1):** This is the actively feeding, non-infective stage excreted in the feces. It measures about 250 µm and has a short buccal cavity.
    *   **Filariform larva (L3):** This is the infective stage. It is non-feeding, elongated, and highly motile. 

**Table: Differentiation of Filariform Larvae (Strongyloides vs. Hookworm)**

| Feature | Strongyloides stercoralis | [[Hookworm Infection\|Hookworm]] |
| :--- | :--- | :--- |
| **Size** | ~630 µm long × 16 µm wide | ~720 µm long |
| **Esophagus** | Long and cylindrical | Shorter |
| **Tail Tip** | Blunt and notched | Long and pointed |

#### Life Cycle and Transmission
> [!warning] Diagram Alert
> Flowchart illustrating the direct, indirect, and autoinfection life cycles of Strongyloides stercoralis

The life cycle is complex and involves three different routes:
1.  **Direct Cycle:** Filariform larvae in contaminated soil penetrate the intact human skin. They migrate via the venous circulation to the lungs, ascend the respiratory tree, are swallowed, and reach the small intestine where they mature into adult female worms.
2.  **Indirect Cycle:** Rhabditiform larvae passed in feces develop into free-living adult males and females in the soil, mating and producing a new generation of infective filariform larvae.
3.  **Autoinfection:** Rhabditiform larvae inside the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] can rapidly molt into filariform larvae. These can penetrate the intestinal mucosa (internal autoinfection) or the perianal skin (external autoinfection), migrating to the lungs and back to the intestine, allowing the infection to persist for decades without external re-exposure.

#### Pathogenesis and Clinical Features
Most infections are asymptomatic, but symptomatic strongyloidiasis presents in three distinct phases corresponding to the parasite's migration:

*   **Cutaneous Phase:** 
    *   Penetration of the skin causes pruritic, erythematous maculopapular rash. 
    *   Subcutaneous migration of larvae causes larva currens (rapidly progressing, pruritic, linear serpiginous tracks, frequently around the perianal region or buttocks).
*   **Pulmonary Phase:**
    *   Migration through the lungs causes Loeffler's syndrome ([[pulmonary eosinophilia]]).
    *   Manifestations include dry cough, wheezing, dyspnea, and bronchopneumonia.
*   **Intestinal Phase:**
    *   Adult worms burrowing into the intestinal mucosa lead to epigastric pain, watery diarrhea, nausea, vomiting, and malabsorption (resembling [[Bile Salts|steatorrhea]]).

**Hyperinfection Syndrome and Disseminated Strongyloidiasis**
This is a fatal complication seen almost exclusively in immunocompromised patients (especially those receiving corticosteroid therapy, or afflicted with [[HIV  AIDS|HIV infection]], [[AIDS]], or HTLV-1 infection). 
*   Accelerated autoinfection leads to a massive larval burden.
*   Larvae disseminate to extra-intestinal organs (CNS, liver, kidneys).
*   Migrating larvae carry enteric bacteria on their surfaces, precipitating severe gram-negative sepsis, bacterial meningitis, and endotoxic shock.

#### Laboratory Diagnosis
Because of the risk of fatal hyperinfection syndrome, even asymptomatic strongyloidiasis must be diagnosed and treated proactively.

*   **Stool Microscopy:** 
    *   *Direct Wet Mount:* Detects motile rhabditiform larvae (eggs are not typically seen). 
    *   Multiple samples are required due to intermittent larval shedding.
*   **Concentration Techniques:** 
    *   Baermann funnel technique (relies on larval motility and positive hydrotropism).
    *   [[Stool Concentration Techniques#Formol-Ether Sedimentation Technique|Formol-ether sedimentation technique]].
*   **Culture Methods:** 
    *   **Agar plate culture technique:** Daily search for bacterial tracking or furrows on the agar surface created by migrating larvae (highly sensitive).
    *   Harada-Mori filter paper tube method.
    *   Charcoal culture.
*   **Entero-Test (String Test):** Used to sample duodenal fluid for larvae if stool examinations are negative.
*   **Serology and Molecular Tests:**
    *   [[Enzyme-Linked Immunosorbent Assay|ELISA]] using crude larval antigens (highly sensitive, 95%).
    *   Luciferase immune-precipitation assay (LIPA).
    *   Real-time PCR to detect Strongyloides DNA in fecal samples.
*   **Blood Profile:** Pronounced peripheral blood eosinophilia is a hallmark, though it may be absent in severe disseminated strongyloidiasis.

#### Treatment
Treatment is mandatory for all infected patients to prevent hyperinfection.

*   **Drug of Choice:** [[Ivermectin]] 
*   **Alternative Therapies:** [[Albendazole]] or Thiabendazole
*   **In Hyperinfection:** Therapy must be prolonged and often combined with broad-spectrum antibiotics to cover concurrent gram-negative bacteremia.

***

**Mnemonic to remember Strongyloidiasis features:**
**S-T-R-O-N-G**
**S**kin penetration (infective filariform larva)
**T**hreadworm (common name)
**R**habditiform larvae in stool (Diagnostic stage)
**O**ut-of-control autoinfection (leads to Hyperinfection syndrome)
**N**ematode of the small intestine
**G**ram-negative sepsis risk (larvae drag gut bacteria into the blood)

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
