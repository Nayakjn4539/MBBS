---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1061
---

# heterocyclic benzofurans

### Heterocyclic Benzofurans (Griseofulvin)

Griseofulvin is the prototypical antifungal agent belonging to the class of heterocyclic benzofurans. It is a naturally occurring antifungal antibiotic originally derived from the mold *Penicillium griseofulvum*. Its clinical use is strictly limited to the systemic treatment of superficial dermatophyte infections.

> [!warning] Diagram Alert
> flowchart showing mechanism of action of griseofulvin from oral intake to keratin accumulation and microtubule inhibition

#### Mechanism of Action
*   **Target:** Binds directly to fungal microtubules (specifically tubulin) within the fungal cell.
*   **Action:** Disrupts the formation of the mitotic spindle, thereby arresting fungal mitosis in metaphase. 
*   **Keratin Binding:** It possesses a high affinity for newly synthesized [[Keratinocytes|keratin]]. Once absorbed, it is deposited in the keratin precursor cells of the skin, [[hair]], and [[Nail#Nails|nails]]. As these cells mature and move outward, they form a barrier that is highly resistant to fungal penetration, allowing the healthy tissue to replace the infected tissue.
*   **Effect:** It is strictly fungistatic, inhibiting growth rather than directly killing the fungus.

#### Antifungal Spectrum and Clinical Indications
Griseofulvin has a very narrow spectrum of activity. It is ineffective against systemic mycoses, [[Candida Albicans|Candida]] species, or bacteria.

| Pathogen / Disease | Clinical Utility |
| :--- | :--- |
| **Dermatophytes** | Highly active against *[[Trichophyton]]*, *[[Microsporum]]*, and *[[Epidermophyton]]* species. |
| **[[Tinea Capitis]]** | Used for fungal infections of the scalp, particularly in children (though [[terbinafine]] is becoming a preferred alternative). |
| **[[Onychomycosis]]** | Used for fungal infections of the nails. Requires long-term therapy (6 to 12 months) until the infected nail is completely replaced by healthy growth. |
| **Severe [[Tinea Corporis]] & [[Tinea Cruris]]** | Reserved for extensive or severe ringworm infections that do not respond to topical antifungal therapy. |

#### Pharmacokinetics (ADME)

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Administered orally. Absorption is highly variable and depends on the preparation (microsize vs. ultramicrosize crystals). Absorption is significantly enhanced by taking the drug with a **fatty meal** (e.g., milk, cheese). |
| **Distribution** | Rapidly distributes and concentrates in the stratum corneum, hair follicles, and nail beds. |
| **Metabolism** | Undergoes extensive hepatic metabolism (demethylation and glucuronidation) via the cytochrome P450 system. |
| **Excretion** | Metabolites are primarily excreted in the urine. |

#### Adverse Effects
*   **Central Nervous System:** Headaches are the most frequent adverse effect. Can also cause confusion, fatigue, and blurred vision.
*   **Gastrointestinal:** Nausea, vomiting, and epigastric distress.
*   **Dermatological:** Photosensitivity (patients should be advised to avoid direct sunlight), urticaria, and skin rashes.
*   **Hepatic:** Mild to moderate [[Alcohol Toxicity|hepatotoxicity]]; liver function should be monitored during prolonged therapy.
*   **Other:** It can precipitate acute attacks of [[porphyria]]. It is strictly teratogenic and contraindicated during pregnancy. 

#### Drug Interactions
Griseofulvin is a potent inducer of hepatic cytochrome P450 enzymes (CYP450 inducers), leading to several critical interactions:
1.  **Warfarin:** Increases the metabolism of warfarin, leading to a decreased anticoagulant effect (dose adjustment of the blood thinner is required).
2.  **[[Oral Contraceptives]]:** Enhances the breakdown of [[estrogen]] and progestin, increasing the risk of contraceptive failure and unintended pregnancy.
3.  **Phenobarbital:** Co-administration with phenobarbital decreases the gastrointestinal absorption of griseofulvin.

#### Mnemonic for Griseofulvin
Remember the key facts about Griseofulvin using the word **GRISEO**:
*   **G** – Gastrointestinal distress
*   **R** – Ringworm (Dermatophytes only)
*   **I** – Inducer of CYP450 enzymes
*   **S** – Spindle poison (inhibits [[mitosis]])
*   **E** – Eats with a fatty meal (increases absorption)
*   **O** – Onychomycosis & oral contraceptives interaction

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
