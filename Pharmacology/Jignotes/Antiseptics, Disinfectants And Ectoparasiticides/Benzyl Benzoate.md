---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1365
---

# Benzyl Benzoate

*Please note: Information regarding Benzyl Benzoate is drawn from external medical knowledge as it is not explicitly detailed in the provided text, which you may want to independently verify.*

### Benzyl Benzoate Overview
Benzyl Benzoate is an organic compound classically utilized in dermatology and pharmacology as an effective Ectoparasiticide. It is primarily employed for the eradication of external parasitic infestations that attach to the human skin and hair.

### Mechanism of Action
*   Acts directly as a **neurotoxin** to the parasites.
*   It disrupts the nervous system of the infesting organisms, leading to paralysis and the subsequent death of the parasite.
*   It is highly toxic to the adult mites of *Sarcoptes scabiei* and the various species of human lice (*Pediculus humanus*), while also possessing some ovicidal properties (killing the eggs).

> [!warning] Diagram Alert
> flowchart showing the sequence from topical application of the drug to absorption by the parasite, leading to neurotoxicity, paralysis, and death

### Clinical Indications
1.  **[[Scabies]]**: Infestation by the itch mite *Sarcoptes scabiei*.
2.  **[[Pediculosis]]**: Infestation by head, body, or pubic lice (*Pediculosis capitis*, *Pediculus humanus corporis*, *Phthirus pubis*).

### Administration and Dosage Guidelines
Proper application is critical for the efficacy of Ectoparasiticides and to prevent relapses.

| Formulation | Target Condition | Application Method | Duration & Follow-up |
| :--- | :--- | :--- | :--- |
| **25% Emulsion/Lotion** | Scabies | Apply thoroughly to the entire body from the neck down (including soles and palms). Pay special attention to skin folds, interdigital webs, and genitalia. | Leave on for 24 hours, then wash off completely with warm water and soap. A second application after 24 hours (or 5 days later) is often recommended to eradicate newly hatched mites. |
| **25% Emulsion** (Requires dilution for pediatrics) | Pediculosis | Apply directly to the affected scalp and hair. Avoid the eyes and face entirely. | Leave for 12-24 hours before washing out. Comb the hair thoroughly with a fine-toothed nit comb to remove dead lice and eggs. |

### Adverse Effects
Benzyl Benzoate is generally highly effective but possesses a high potential for local toxicity compared to newer pharmacological agents.
*   **Skin irritation**: The most common side effect. It can cause severe burning and stinging sensations, especially on excoriated skin, inflamed areas, or male genitalia.
*   **Pruritus**: May temporarily worsen itching immediately after application.
*   **[[Acute Eczematous Dermatitis|Contact dermatitis]]**: Can trigger allergic hypersensitivity reactions.
*   **Systemic toxicity**: Rare, usually resulting from accidental ingestion or excessive systemic absorption. Manifestations include Neurological symptoms, [[Seizures]], and potentially Respiratory paralysis.

### Precautions and Contraindications
*   **Age restrictions**: Generally avoided or requires significant dilution (e.g., diluted to 10% to 12.5% concentration) in **infants and young children** due to their thinner skin, which carries a higher risk of systemic absorption and neurotoxicity.
*   **Mucous membranes**: Strict avoidance of contact with eyes, mouth, and mucous membranes is required.
*   **Pregnancy and Lactation**: Used with extreme caution; alternative agents are preferred due to a lack of definitive safety data.

### Clinical Pearls & Alternatives
*   While historically a first-line treatment, Benzyl Benzoate has largely been replaced in modern clinical practice by topical **[[Permethrin]]** (5% cream) or oral **[[Ivermectin]]** for Scabies due to its strong irritant properties and the messy application process.
*   **Fomite control is essential**: Pharmacotherapy must be paired with environmental measures. All clothing, bedding, and towels used by the patient must be washed in hot water and dried on high heat to prevent re-infestation.

### Mnemonic
To remember the key features and application rules of Benzyl Benzoate, remember the acronym **BENZ**:
*   **B** - **B**urning sensation (its major dermatological side effect)
*   **E** - **E**ctoparasiticide (kills surface mites and lice)
*   **N** - **N**eck-down application (crucial rule for scabies treatment)
*   **Z** - **Z**ero contact with eyes/face (prevents severe mucous membrane irritation)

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
