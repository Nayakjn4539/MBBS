---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1224
---

# Drugs for Tapeworm

### Overview of Cestodes (Tapeworms)
Cestodes are flat, segmented worms that lack a mouth and digestive tract throughout their life cycle. They survive by attaching to the host's intestinal wall and absorbing nutrients directly. The most medically significant tapeworms include:
*   **[[Taenia saginata]]**: Beef tapeworm
*   **[[Taenia solium]]**: Pork tapeworm
*   **[[Diphyllobothrium latum]]**: Fish tapeworm
*   **[[Hymenolepis nana]]**: Dwarf tapeworm
*   **[[Echinococcus granulosus]]**: Dog tapeworm (causes Hydatid disease)

> [!warning] Diagram Alert
> life cycle of major tapeworms including intermediate hosts and specific target sites of anti-cestode drugs

### Primary Antihelminthic Agents for Tapeworms

#### 1. [[Praziquantel]]
Praziquantel is the primary agent of choice for the treatment of most intestinal tapeworm infections and all forms of [[schistosomiasis]].
*   **Mechanism of Action:** It increases the permeability of the parasite cell membrane to calcium ions. This influx of calcium causes immediate contracture and spastic paralysis of the parasite. The paralyzed worms lose their grip on the [[intestinal mucosa]] and are subsequently expelled in the feces.
*   **Spectrum:** Active against adult, juvenile, and larval stages of tapeworms.
*   **Pharmacokinetics:** Rapidly absorbed after oral administration. Absorption is significantly increased when taken with food, particularly a high-carbohydrate meal. It undergoes extensive first-pass metabolism and penetrates the Blood-Brain Barrier well (useful for [[Neurocysticercosis]]).
*   **Adverse Effects:** Generally well-tolerated. Common side effects include dizziness, malaise, headache, and gastrointestinal upset. When treating systemic infections, patients may experience itching, urticaria, fever, and body aches as an immune reaction to the destroyed parasites.
*   **Contraindications:** Absolutely contraindicated for the treatment of Ocular cysticercosis, because the immune response and destruction of the organism in the eye can cause irreversible tissue damage and blindness.
*   **Drug Interactions:** Metabolism of Praziquantel is increased (leading to lower efficacy) by [[dexamethasone]], [[phenytoin]], [[rifampin]], and [[carbamazepine]]. Conversely, [[cimetidine]] increases praziquantel levels.

#### 2. [[Niclosamide]]
Niclosamide is a potent alternative for intestinal tapeworm infections but is entirely ineffective against systemic tissue or larval infections.
*   **Mechanism of Action:** It inhibits the mitochondrial phosphorylation of adenosine diphosphate (ADP) in the parasite. This uncouples [[Oxidative Phosphorylation|oxidative phosphorylation]], starving the worm of energy. The drug is lethal to the scolex and the tapeworm segments, but it does *not* destroy the ova (eggs).
*   **Administration & Purge Rule:** Because the drug leaves ova intact, a saline purge or laxative *must* be administered 2 hours after the oral dose. This clears the bowel of dead segments and liberates ova before they can be digested and hatch. In Taenia solium infections, if ova are not purged, they can hatch in the GI tract, penetrate the intestinal wall, and lead to dangerous Visceral cysticercosis.
*   **Pharmacokinetics & Adverse Effects:** Minimally absorbed from the gastrointestinal tract, leading to a lack of systemic toxicity. Minor abdominal symptoms may occur. Alcohol should be avoided within 1 day of use. 

#### 3. [[Albendazole]]
While typically known for treating nematode (roundworm) infections, Albendazole is the superior drug for tissue-residing larval stages of tapeworms.
*   **Mechanism of Action:** Binds to parasite beta-tubulin and inhibits microtubule polymerization, which disrupts glucose uptake and slowly immobilizes/kills the parasite.
*   **Pharmacokinetics:** Oral absorption is erratic but is drastically enhanced when co-administered with a fatty meal. It undergoes rapid first-pass metabolism to its highly active metabolite, albendazole sulfoxide, which efficiently crosses the blood-brain barrier and penetrates cysts.
*   **Clinical Use:** The absolute drug of choice for Neurocysticercosis (caused by *T. solium* larvae) and Cystic hydatid disease (caused by *E. granulosus*). 
*   **Adverse Effects:** Short-term use causes mild headache and nausea. Long-term therapy (e.g., 3 months for Hydatid disease) carries significant risks of [[Alcohol Toxicity|hepatotoxicity]], [[agranulocytosis]], pancytopenia, and reversible alopecia.

### Clinical Management of Specific Cestode Infections

| Disease | Causative Organism | Primary Treatment | Alternative Treatment |
| :--- | :--- | :--- | :--- |
| **Intestinal [[Taeniasis]]** | *Taenia saginata* (beef) or *Taenia solium* (pork) | Praziquantel (single dose 10 mg/kg) | Niclosamide |
| **[[Diphyllobothriasis]]** | *Diphyllobothrium latum* (fish) | Praziquantel | Niclosamide |
| **[[Hymenolepiasis]]** | *Hymenolepis nana* (dwarf) | Praziquantel (may require retreatment) | Niclosamide |
| **Neurocysticercosis** | *Taenia solium* (larvae in brain) | Albendazole | Praziquantel |
| **Hydatid Disease** | *Echinococcus granulosus* (dog) | Albendazole (+/- surgical excision) | N/A |

### Important Pharmacological Adjuncts

*   **Corticosteroids in Neurocysticercosis:** When antihelminthic drugs successfully kill cysts in the brain, the dying parasites release antigens that trigger massive, life-threatening localized inflammation and [[cerebral edema]]. To counteract this, dexamethasone or other corticosteroids are co-administered with Albendazole to suppress the host's inflammatory response and prevent neurological decline.

### Memory Aids

*Mnemonic to remember the major Tapeworm Drugs:* **"PAN"** treats the flat pans (tapeworms)
*   **P** - Praziquantel (Paralyzes worms via Calcium)
*   **A** - Albendazole (Arrests tubulin; best for tissue Cysts)
*   **N** - Niclosamide (Nips ATP; Needs a purge)

*Mnemonic to remember Albendazole's PK quirk:* **"Add Butter"**
*   **A**l**B**endazole absorption increases drastically with **A** **B**it of fat/fatty food.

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
