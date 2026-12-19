---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1219
---
# Drugs for Threadworm

### Classification and Terminology of Threadworms

In medical literature, the term **threadworm** is geographically dependent and refers to two distinct nematodes:
1. **[[Enterobius vermicularis]]**: Commonly known as the **pinworm** in the United States, but referred to as the **threadworm** in the UK and India.
2. **[[Strongyloides stercoralis]]**: Referred to as the **threadworm** in the United States. 

The pharmacological management differs significantly based on the specific parasite targeted.

> [!warning] Diagram Alert
> Flowchart illustrating the classification of threadworms into Enterobius vermicularis and Strongyloides stercoralis with their respective first-line drug treatments

---

### 1. Drugs for Enterobius vermicularis (Pinworm / UK Threadworm)

#### First-Line Agents
*   **[[Mebendazole]]**:
    *   **Mechanism of Action**: Binds to parasite beta-tubulin and inhibits microtubule polymerization. This blocks glucose transport, immobilizing and slowly killing the parasite. 
    *   **Dose**: A single oral dose of 100 mg is adequate for pinworm infestations.
    *   **Pharmacokinetics**: Poor bioavailability (22%) due to extensive first-pass metabolism, which is advantageous for keeping the drug concentrated in the gastrointestinal lumen.
*   **[[Albendazole]]**:
    *   **Mechanism of Action**: Similar to Mebendazole (inhibits microtubule polymerization).
    *   **Dose**: A single oral dose of 400 mg. 
    *   **Pharmacokinetics**: Erratically absorbed; absorption is enhanced by a fatty meal. It is converted in the liver to its active metabolite, albendazole sulfoxide.
*   **[[Pyrantel pamoate]]**:
    *   **Mechanism of Action**: Acts as a depolarizing neuromuscular blocker. It serves as an agonist at the nicotinic acetylcholine receptors on nematode muscle, causing spastic contraction followed by flaccid paralysis. The paralyzed worms are then expelled in the feces.
    *   **Clinical Pearl**: A repeat dose after 2 weeks is highly recommended to eliminate newly hatched worms that matured after the initial treatment.

#### Alternative Agents
*   **Piperazine citrate**: 
    *   **Mechanism of Action**: Acts as a GABA receptor agonist, producing flaccid paralysis of the worm, allowing it to be expelled.
    *   **Contraindication**: Should never be combined with Pyrantel pamoate as their mechanisms of action (flaccid vs. spastic paralysis) antagonize each other.

| Drug | Mechanism of Action | Dosage Profile for E. vermicularis |
| :--- | :--- | :--- |
| **Mebendazole** | Inhibits microtubule polymerization | 100 mg single dose |
| **Albendazole** | Inhibits microtubule polymerization | 400 mg single dose |
| **Pyrantel pamoate** | Depolarizing neuromuscular blocker | Single dose, repeat in 2 weeks |
| **Piperazine** | GABA receptor agonist | Multi-day dosing (Alternative) |

---

### 2. Drugs for Strongyloides stercoralis (US Threadworm)

#### Drug of Choice
*   **[[Ivermectin]]**:
    *   **Mechanism of Action**: Targets and binds to glutamate-gated chloride channel receptors located in the nematode's nerve and muscle cells. This enhances chloride influx, leading to hyperpolarization, paralysis, and death of the worm.
    *   **Pharmacokinetics**: Given orally, extensively metabolized by CYP3A4, and does not readily cross the Blood-Brain Barrier in humans, maintaining a high safety profile.
    *   **Contraindications**: Avoid in patients with conditions compromising the blood-brain barrier (e.g., meningitis, [[African trypanosomiasis]]) and contraindicated in pregnancy.

#### Alternative Agents
*   **Albendazole**:
    *   More effective than Mebendazole against tissue-dwelling parasites due to its active metabolite, albendazole sulfoxide.
    *   **Dosing**: Requires a longer course for strongyloidiasis (e.g., 400 mg twice daily for 3 days). A second course may be repeated after 3 weeks to achieve a near 100% cure rate.
*   **Thiabendazole**:
    *   An older, highly toxic benzimidazole derivative. Largely replaced by Ivermectin and Albendazole due to severe gastrointestinal and central nervous system adverse effects.

| Drug | Role in S. stercoralis | Mechanism of Action |
| :--- | :--- | :--- |
| **Ivermectin** | Drug of Choice | Opens glutamate-gated chloride channels |
| **Albendazole** | First Alternative | Inhibits microtubule polymerization |
| **Thiabendazole** | Second Alternative | Inhibits microtubule polymerization |

---

### Important Clinical Pearls & Considerations
*   **Mass Drug Administration (MDA)**: In regions co-endemic for filariasis and soil-transmitted helminths, drugs like Ivermectin and Albendazole are frequently used together for broad-spectrum coverage.
*   **Pregnancy Profile**: Most anthelmintic drugs, especially Benzimidazoles and Ivermectin, are generally avoided during the first trimester of pregnancy due to teratogenic risks.

> **Mnemonic for *Enterobius vermicularis* (Pinworm/Threadworm) Treatment:**
> **"MAP the Pin!"**
> **M** - Mebendazole
> **A** - Albendazole
> **P** - Pyrantel pamoate

> **Mnemonic for *Strongyloides stercoralis* Treatment:**
> **"I am Strong"**
> **I** - Ivermectin is the drug of choice for **Strong**yloides.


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
