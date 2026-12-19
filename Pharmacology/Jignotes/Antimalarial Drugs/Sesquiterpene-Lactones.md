---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1175
---

# Sesquiterpene-Lactones

### Sesquiterpene Lactones (Artemisinin and Derivatives)

Sesquiterpene lactones are a highly potent class of antimalarial drugs derived from the plant *Artemisia annua* (a traditional Chinese medicine known as Qinghaosu). They are the fastest-acting blood schizonticides currently available and are effective against the erythrocytic stages of all species of the Plasmodium parasite, including multidrug-resistant strains of [[Malaria|Plasmodium falciparum]]. 

#### Key Drugs and Routes of Administration
These drugs have different solubility profiles, dictating their routes of administration.

| Drug | Solubility | Route(s) of Administration |
| :--- | :--- | :--- |
| **[[Artesunate]]** | Water-soluble | Oral, Intravenous (IV), Intramuscular (IM), Rectal |
| **[[Artemether]]** | Lipid-soluble | Oral, Intramuscular (IM) |
| **Arteether** | Lipid-soluble | Intramuscular (IM) only |
| **[[Dihydroartemisinin]] (DHA)** | Water-soluble (Active metabolite) | Oral |

*Mnemonic to remember Artesunate routes:* **Artesunate is Universal** (can be given via nearly all routes: IV, IM, Oral, Rectal). 

#### Mechanism of Action
*   **Targeting:** The drugs concentrate within the parasite food vacuole.
*   **Activation:** The core structure contains a crucial endoperoxide bridge. The drugs are activated when this bridge is cleaved by heme-iron (released during the parasite's digestion of host [[hemoglobin]]).
*   **Destruction:** Cleavage of the bridge generates highly reactive free radicals (and toxic intermediates).
*   **Lethal Effect:** These free radicals cause overwhelming oxidative damage to parasite [[Protein|proteins]] and phospholipid membranes, leading to rapid lysis of the parasite and the red blood cell.
*   *Note:* They also exhibit gametocytocidal activity, which helps prevent the transmission of the parasite to the Anopheles mosquito vector.

> [!warning] Diagram Alert
> flowchart showing artemisinin entering the parasite food vacuole, cleavage of the endoperoxide bridge by heme iron, generation of free radicals, and subsequent destruction of parasite macromolecules

#### Pharmacokinetics
*   **Absorption and Distribution:** Rapidly absorbed but exhibit a very short half-life (typically 1-2 hours).
*   **Metabolism:** Metabolized in the liver. Artesunate acts as a microsomal enzyme autoinducer, enhancing its own clearance over time.
*   **Limitation:** Due to their extremely short half-life, they are **not** suitable for malaria chemoprophylaxis.

#### Therapeutic Uses
**1. [[Malaria\|Severe Malaria]] / Cerebral Malaria**
Intravenous Artesunate is the absolute drug of choice for severe and complicated malaria. It has largely replaced IV [[Quinine]] due to superior efficacy and a better safety profile. 

*Mnemonic for why Artesunate is preferred over Quinine in severe malaria: **SAFER***
*   **S**uperior survival (lower risk of death)
*   **A**dministered easily (does not require rate-controlled infusion or continuous cardiac monitoring)
*   **F**aster parasite clearance
*   **E**uglycemia (lower risk of [[Hypoglycemia in neonate|hypoglycemia]] compared to quinine)
*   **R**esistance is less common (no cross-resistance with other antimalarials)

**2. Uncomplicated Plasmodium falciparum Malaria**
To treat uncomplicated cases, these drugs are strictly used in combination regimens to ensure complete cure and protect the drugs from emerging resistance.

#### Artemisinin-based Combination Therapy (ACT)
Because artemisinin derivatives have a very short half-life, using them as monotherapy frequently leads to recrudescence (relapse of the blood infection) because some parasites survive after the drug is cleared. 
*   **Rationale:** An artemisinin derivative is paired with a longer-acting partner drug. The artemisinin rapidly reduces the parasite burden, while the long-acting partner drug eliminates the remaining residual parasites.
*   **Benefits:** Rapid clinical improvement, prevention of [[drug resistance]], and a shortened treatment course (typically 3 days).

| ACT Regimen | Characteristics / Notes |
| :--- | :--- |
| **Artemether + [[Lumefantrine]]** | First-line oral therapy for uncomplicated falciparum malaria in many regions. |
| **Artesunate + Sulfadoxine-Pyrimethamine** | Used in areas where the partner drug remains effective. |
| **Artesunate + [[Mefloquine]]** | Highly effective but should be avoided in patients with psychiatric conditions due to mefloquine toxicity. |
| **Dihydroartemisinin + [[Piperaquine]]** | Provides an extended post-treatment prophylactic effect lasting up to 6 weeks. |
| **Artesunate + [[Amodiaquine]]** | Used effectively in regions with high transmission settings. |

#### Adverse Effects
Artemisinin derivatives are generally very safe and well-tolerated. Millions of patients have been treated with few serious toxicities.
*   **Gastrointestinal:** Mild nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and [[Chronic abdominal pain|abdominal pain]].
*   **Cardiac:** High doses may cause prolongation of the [[QT interval]]. Caution is advised if co-administered with other QT-prolonging agents (e.g., antiarrhythmics, Antidepressant Drugs, or phenothiazines).
*   **Hypersensitivity:** Itching, drug fever, and skin rash.
*   **Hematological:** Rare cases of transient reticulopenia, leucopenia, and delayed hemolysis have been reported, which resolve upon discontinuation.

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
