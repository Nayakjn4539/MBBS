---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1377
---

# Succimer

*Please note that the specific details regarding the mechanism of action, pharmacokinetics, adverse effects, and clinical uses of Succimer provided in this response are not from the given sources and you may want to independently verify that information. The provided sources discuss the general pathophysiology of heavy metal toxicity and the general mechanisms of chelating agents, which have been applied here.*

### Succimer (Dimercaptosuccinic acid / DMSA)

#### Overview
Succimer is an orally active, water-soluble chelating agent structurally related to [[dimercaprol]] (BAL). It is primarily utilized in clinical toxicology for the management of specific heavy metal toxicities. 

#### Mechanism of Action
*   **Chelation:** Succimer contains sulfhydryl groups (-SH) that act as electron donors, possessing a high affinity for heavy metal ions. 
*   **Complex Formation:** As a chelating agent, it traps heavy metals circulating in the bloodstream and tissues, forming a stable, water-soluble metal-chelate complex.
*   **Enzyme Protection:** Forming this complex prevents the heavy metal from binding to and inactivating the functional groups (ligands) of essential tissue enzymes. 
*   **Excretion:** Heavy metals cannot be metabolised by the body; however, the water-soluble complex formed by succimer allows the heavy metals to be rapidly excreted from the body via the kidneys into the urine.

> [!warning] Diagram Alert
> Flowchart illustrating the binding of Succimer's sulfhydryl groups to a circulating lead ion, forming a water-soluble complex that enters the renal tubules for rapid urinary excretion.

#### Clinical Indications
*   **[[Lead Poisoning]] (Plumbism):** It is the drug of choice for treating mild to moderate lead toxicity in children (typically indicated when blood lead levels are > 45 Âµg/dL).
*   **[[Arsenic Poisoning]]:** Effective in accelerating the excretion of arsenic.
*   **[[Mercury Poisoning]]:** Used for inorganic and elemental mercury toxicity.

#### Pharmacokinetics
| Feature | Description |
| :--- | :--- |
| **Route of Administration** | Administered via the oral route (a major advantage over intramuscular agents like dimercaprol). |
| **Distribution** | Primarily distributes in the [[extracellular fluid]]; it does not effectively cross the [[Blood-Brain Barrier\|blood-brain barrier]]. |
| **Metabolism & Excretion** | Extensively metabolized and excreted rapidly via the kidneys. |

#### Advantages of Succimer over Dimercaprol (BAL)
*   **Route:** Succimer is taken orally, whereas dimercaprol requires painful deep intramuscular injections.
*   **Toxicity:** Has a significantly wider therapeutic index and is much less toxic.
*   **CNS Protection:** Unlike dimercaprol, succimer does not cross the blood-brain barrier and therefore avoids the dangerous redistribution of heavy metals (like lead) into the [[central nervous system]].

#### Adverse Effects
Succimer is generally well-tolerated, but can occasionally cause:
*   **Gastrointestinal Disturbances:** Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and anorexia (most common).
*   **Dermatological Reactions:** Skin rash, pruritus (itching).
*   **Hepatic Effects:** Mild, reversible elevations in serum transaminases (transient [[Alcohol Toxicity|hepatotoxicity]]).
*   **Hematological Effects:** Mild [[neutropenia]] (requires monitoring of the complete blood count during therapy).

#### Mnemonic for Succimer Indications
**"SUCCIMER *Sucks* the L-A-M out of the blood!"**
*   **L** - [[Lead]]
*   **A** - [[Arsenic]]
*   **M** - [[Mercury]]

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
