---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1226
---

# Niclosamide

Niclosamide is a highly effective, narrow-spectrum antihelminthic drug primarily utilized for the eradication of cestodes (tapeworms). While historically a first-line agent, its clinical use has significantly declined in modern practice due to the availability of the broader-spectrum and highly effective agent, [[Praziquantel]].

#### Target Organisms (Indications)
It is indicated for infestations caused by:
*   *[[Taenia saginata]]* (Beef tapeworm)
*   *[[Taenia solium]]* (Pork tapeworm)
*   *[[Diphyllobothrium latum]]* (Fish tapeworm)
*   *[[Hymenolepis nana]]* (Dwarf tapeworm)
*   *[[Enterobius vermicularis]]* (Pinworm - a nematode exception)

#### Mechanism of Action
*   **ATP Depletion:** Niclosamide exerts its cestocidal effect by inhibiting [[Oxidative Phosphorylation|oxidative phosphorylation]] within the parasite's [[mitochondria]]. 
*   **Metabolic Disruption:** It severely interferes with the anaerobic generation of [[Adenosine Triphosphate|ATP]] by the tapeworm.
*   **Parasite Destruction:** Deprived of energy, the tapeworms are injured, lose their grip on the intestinal mucosa, and are subsequently partly digested in the human intestine.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of Niclosamide inhibiting ATP production and the subsequent need for a saline purge to prevent cysticercosis

#### Pharmacokinetics
*   **Absorption:** It is minimally absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (GIT). 
*   **Systemic Toxicity:** Because of its poor systemic absorption, it lacks systemic toxicity, acting locally within the gut lumen. 
*   **Palatability:** The drug is tasteless and non-irritating to the gastric mucosa.

#### Dosage Regimen and Administration
*   **Preparation:** Available as 0.5 g chewable tablets.
*   **Adult Dosing (Tapeworms):** A total dose of 2 g is typically administered. Patients are advised to chew and swallow 2 tablets (1 g) with water after a light breakfast, followed by another 2 tablets (1 g) exactly 1 hour later.
*   **Paediatric Dosing:** For children aged 2–6 years, the total dose is 1 g.
*   **Efficacy:** A one-day treatment regimen reliably achieves an 85–95% cure rate.

#### The Critical Role of a Saline Purge
Administration of a laxative or saline purge 2 hours after the final dose of niclosamide is **strictly mandatory**. 
*   **Purpose:** To violently purge the bowel of all dead worm segments, wash off the scolex, and enhance the digestion and liberation of ova.
*   **The *Taenia solium* Hazard:** If a patient is infested with *Taenia solium* (pork tapeworm), digestion of the dead segments releases thousands of viable ova into the gut lumen. If not rapidly purged, these ova can develop into larvae, penetrate the intestinal wall, and disseminate hematogenously to cause visceral cysticercosis or [[neurocysticercosis]]. 
*   *Clinical Caution:* Due to this unpredictable and hazardous risk of inducing [[cysticercosis]], many infectious disease experts no longer recommend niclosamide for *T. solium* infestations.

#### Adverse Effects and Contraindications
Due to its lack of systemic absorption, niclosamide is incredibly well-tolerated.
*   **Gastrointestinal:** Minor abdominal symptoms, occasional nausea, and [[Chronic abdominal pain|abdominal pain]].
*   **Systemic (Rare):** Malaise, pruritus, and lightheadedness.
*   **Special Populations:** Considered highly safe for use during pregnancy and in patients suffering from poor baseline health or debility. 

*Note: [[Nitazoxanide]], a broad-spectrum antiparasitic agent used for [[giardiasis]] and cryptosporidiosis, is a salicylamide congener structurally derived from niclosamide*.

#### Mnemonic for Niclosamide
**"NICE to TAPEworms? No, it PURGES them!"**
*   **N**iclosamide
*   **I**nhibits ATP (oxidative phosphorylation)
*   **C**estodes primarily targeted
*   **E**xtremely safe (poor GI absorption)
*   **TAPE**worms (*Taenia*, *Diphyllobothrium*)
*   **PURGES**: Mandatory saline purge to prevent cysticercosis!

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
