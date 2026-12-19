---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1214
---
### Drugs for Roundworm, [[Hookworm Infection|Hookworm]], and Pinworm

Roundworm (*Ascaris lumbricoides*), Hookworm (*Ancylostoma duodenale* and *Necator americanus*), and Pinworm (*Enterobius vermicularis*) are the most common [[intestinal nematodes]] (roundworms). The pharmacological management of these helminthic infections relies on agents that target unique metabolic or neuromuscular pathways in the parasite.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of antihelminthic drugs on parasite microtubules and neuromuscular junctions

#### 1. Drugs of Choice Overview

| Parasite | Primary Drugs of Choice | Alternative Drugs |
| :--- | :--- | :--- |
| **Roundworm** (*Ascaris lumbricoides*) | [[Albendazole]], [[Mebendazole]], [[Pyrantel pamoate]] | Piperazine, [[Levamisole]] |
| **Hookworm** (*Ancylostoma duodenale*, *Necator americanus*) | Albendazole, Mebendazole | Pyrantel pamoate |
| **Pinworm** (*Enterobius vermicularis*) | Albendazole, Mebendazole, Pyrantel pamoate | Piperazine |

---

#### 2. Benzimidazoles 

Benzimidazoles are broad-spectrum antihelminthic agents that are considered the first-line treatment for most soil-transmitted helminths.

**Mechanism of Action**
*   **Primary Action:** They selectively bind to the parasite's beta-tubulin, inhibiting microtubule polymerization.
*   **Secondary Action:** The disruption of [[microtubules]] blocks glucose transport into the parasite, depleting glycogen stores.
*   **Result:** The worms are immobilized and die slowly, followed by expulsion in the feces. 

##### A. Albendazole
*   **Pharmacokinetics:** It is erratically absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. Absorption is significantly enhanced when administered with a **fatty meal**. It undergoes extensive first-pass metabolism to an active metabolite, albendazole sulfoxide, which distributes widely into tissues. 
*   **Dosage for Intestinal Nematodes:** A single oral dose of 400 mg is sufficient for the treatment of roundworm, hookworm, and pinworm infestations in adults. 
*   **Adverse Effects:** Generally well tolerated. May cause mild epigastric pain, nausea, dizziness, or headache.
*   **Contraindications:** Highly teratogenic and should be avoided during pregnancy (especially the first trimester) and in children under 2 years of age.

##### B. Mebendazole
*   **Pharmacokinetics:** Has very poor oral bioavailability (~22%) due to extensive first-pass metabolism, meaning the drug mostly remains in the gastrointestinal lumen where it acts directly on the worms. The metabolites are inactive.
*   **Dosage for Intestinal Nematodes:** 
    *   For roundworm and hookworm: 100 mg twice daily for 3 days. 
    *   For pinworm: A single 100 mg dose is adequate.
*   **Adverse Effects:** Mild [[Chronic abdominal pain|abdominal pain]] and [[Epidemiology & control of acute diarrheal disease\|diarrhea]] as the worms are expelled. 
*   **Contraindications:** Avoided in pregnant women. 

> **Mnemonic for First-Line Nematode Drugs:**
> **MAP** the worms out of the gut!
> **M** - Mebendazole
> **A** - Albendazole
> **P** - Pyrantel pamoate

---

#### 3. Depolarizing Neuromuscular Blockers

##### Pyrantel Pamoate
An excellent alternative to benzimidazoles, highly effective against roundworm, hookworm, and pinworm. 

*   **Mechanism of Action:** Acts as a depolarizing neuromuscular blocker at the neuromuscular junction of the parasite. It causes a sudden release of [[acetylcholine]] and inhibits [[cholinesterase]], leading to persistent depolarization and **spastic paralysis** of the worm. The paralyzed worms are then expelled from the host's intestinal tract via normal peristalsis.
*   **Dosage & Administration:** 
    *   Given as a single dose. 
    *   *Special Note for Pinworm:* The dose must be repeated after 2 weeks to kill newly hatched worms from surviving ova (since the drug does not kill eggs). 
*   **Drug Interactions:** Must **never** be co-administered with Piperazine. Piperazine causes flaccid paralysis (via GABA receptor agonism), which completely antagonizes the spastic paralysis induced by Pyrantel pamoate.

---

#### 4. Other Alternative Agents

##### A. Piperazine Citrate
*   **Mechanism of Action:** Acts as a **GABA receptor agonist** on the nematode muscle membrane. It increases chloride ion conductance, causing hyperpolarization and **flaccid paralysis**. The paralyzed worms lose their grip on the intestinal wall and are expelled alive.
*   **Clinical Use:** Highly effective for roundworm and pinworm, but rarely used today due to the availability of safer, single-dose agents like Albendazole.

##### B. Levamisole
*   **Mechanism of Action:** A potent agonist of the **L-type nematode nicotinic acetylcholine receptor**. Activation opens central channels producing depolarization and calcium entry, leading to spastic muscle contraction and passive elimination of the worms. It also inhibits fumarate reductase, disrupting the parasite's ATP production.
*   **Clinical Use:** Used for roundworm infections. 
*   **Adverse Effects:** High doses can cause severe side effects like [[agranulocytosis]]. 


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
