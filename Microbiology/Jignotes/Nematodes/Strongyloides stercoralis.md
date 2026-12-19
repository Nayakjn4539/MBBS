---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 308
---

# Strongyloides stercoralis

**Classification and History**
*   **Phylum**: Nematoda / Nemathelminths.
*   **Class**: Secernentea.
*   **Superfamily**: Rhabditoidea.
*   **Family**: Strongyloididae.
*   **Common Names**: Threadworm, Military worm.
*   **History**: Discovered by Lois Normand in 1876 in the feces of French soldiers in Cochin-China. The life cycle and pathogenicity were described in the early 1900s, and the name was coined by Stites and Hassall in 1902.

**Habitat**
*   The adult worm inhabits the small intestine of humans.

> [!warning] Diagram Alert
> Schematic representation of the life cycle of Strongyloides stercoralis showing autoinfection, direct cycle, and indirect cycle

#### Morphology
**Adult Worms**
*   **Adult female worm**: Slender and filiform, measuring 2.5 mm in length. The anterior portion is thicker, bearing a mouth with three small lips and an esophagus with a posterior bulb. The reproductive organs consist of paired [[ovaries]], oviducts, and uteri that join to form a [[vagina]] opening at the junction of the middle and posterior third of the body.
*   **Free-living male worm**: Slightly smaller than the female, characterized by two spicules at the posterior end.

**Eggs**
*   Conspicuous within the gravid female, arranged anteroposteriorly in a single row of 5–10 eggs in each uterus.
*   Measure 50–70 µm long and are oval.
*   **Ovoviviparous**: They lay eggs containing larvae that immediately hatch out in the intestinal mucosa. 

**Larval Stages (L1 to L4)**
*   **L1 or Rhabditiform larva**: Hatches in the human intestine and is the **diagnostic form** found in human feces. Measures 250 µm long × 16 µm wide. Features include a short buccal cavity, a double-bulb esophagus, and a prominent, large genital primordium.
*   **L3 or Filariform larva**: The **infective form** for humans. Measures 630 µm long × 16 µm wide. Features a long, cylindrical esophagus and a blunt, notched tail.

**Table: Differences Between Filariform Larvae of Hookworm and *Strongyloides stercoralis***

| Feature | [[Hookworm Infection\|Hookworm]] | *Strongyloides stercoralis* |
| :--- | :--- | :--- |
| **Size** | 720 µm long | 630 µm long × 16 µm width |
| **Esophagus** | Shorter | Long and cylindrical |
| **Tail** | Long pointed tail | Blunt and notched |

#### Life Cycle
*   **Host**: Completes its life cycle in a single host (Man).
*   **Infective stage**: Filariform larva (L3 stage).
*   **Mode of transmission**: Direct skin penetration by the infective larvae present in contaminated soil. 
*   **Autoinfection**: Uniquely among intestinal nematodes, *Strongyloides* can multiply within the host without leaving the body (the rhabditiform larvae convert to filariform larvae in the gut and penetrate the intestinal mucosa or perianal skin), which can lead to life-threatening hyperinfection syndrome.

#### Pathogenesis and Clinical Features
*   **Cutaneous Manifestations**: Migrating larvae cause a highly pruritic, serpiginous rash known as Larva currens (a type of cutaneous larva migrans).
*   **Pulmonary Manifestations**: Transpulmonary larval migration can cause pulmonary infiltrates and eosinophilia, presenting as Loeffler's syndrome or eosinophilic pneumonia.
*   **Intestinal Manifestations**: Adult worms in the small intestine cause [[Epidemiology & control of acute diarrheal disease|diarrhea]] and malabsorption.
*   **Hyperinfection syndrome**: Massive dissemination of larvae to lungs, liver, brain, and other organs. Usually seen as an opportunistic infection in immunocompromised patients (e.g., those on corticosteroids or with cellular immunodeficiencies) and is potentially fatal.

#### Laboratory Diagnosis
**1. [[Viral Gastroenteritis#Stool Examination|Stool examination]]**
*   Direct [[wet mount]] or concentrated stool samples are examined to identify the characteristic rhabditiform larvae. *Note: Eggs are rarely seen because they hatch immediately into larvae in the mucosa.*

**2. Culture techniques**
*   **Mnemonic**: **A B C H** (Methods to isolate *Strongyloides* larvae)
    *   **A** - Agar plate technique: Daily search for furrows or tracks on agar plates for up to 6 consecutive days yields increased sensitivity.
    *   **B** - Baermann funnel technique.
    *   **C** - Charcoal culture.
    *   **H** - Harada-Mori filter paper method.

**3. [[Newer Diagnostic Methods of Parasites#Immunodiagnostic Methods|Immunodiagnostic methods]]**
*   Luciferase immuno-precipitation assay detects parasite-specific IgG antibodies using a recombinant *S. stercoralis* immunoreactive antigen, with sensitivity and specificity approaching 100%.
*   Useful when stool microscopy is negative.

**4. [[Newer Diagnostic Methods of Parasites#Molecular Methods|Molecular methods]]**
*   Real-time PCR targeting *Strongyloides* DNA in fecal samples offers 100% specificity and high sensitivity.

#### Treatment and Prevention
*   **Drug of choice**: [[Ivermectin]]. 
*   **Alternative drugs**: [[Albendazole]] or Thiabendazole.
*   **Clinical Rule**: Even patients in the asymptomatic stage must be aggressively treated because of the persistent risk of developing fatal hyperinfection syndrome.
*   **Prevention**: Relies on improved personal hygiene, avoiding walking barefoot, and proper sanitary disposal of feces.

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
