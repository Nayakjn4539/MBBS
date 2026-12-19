---
status: pending
tags: []
subject: Community Medicine
topic: ENVIRONMENT & HEALTH
up: 328
---

# Sanitation barrier aims at breaking the transmission cycle of faecal borne Diseases

### Sanitation Barrier

**Definition**
The [[Sanitation barrier]] is the mechanism of segregating human excreta (faeces) from the environment to prevent the spread of diseases. It creates a physical obstacle that breaks the chain of transmission of faecal-borne pathogens to a new host.

**The Problem: Transmission Cycle (The 5 Fs)**
Faecal-borne diseases are transmitted from the excreta of a sick person or carrier to a new host through various channels, commonly known as the **5 Fs** (or sometimes 7 Fs).
*   **F**aeces (The source)
*   **F**luids (Water)
*   **F**ingers
*   **F**lies
*   **F**omites
*   **F**ields (Soil)
*   **F**ood

> [!warning] Diagram Alert
> Draw a diagram showing "Faeces" on the left and "New Host" on the right. Draw arrows connecting Faeces to Water, Fingers, Flies, and Soil, which then all point to Food and finally to the New Host. Draw a vertical wall or line labeled "Sanitation Barrier" blocking the arrows coming directly from Faeces.

**The Solution: Mechanism of the Barrier**
The sanitation barrier segregates faeces so that the disease agent cannot reach the new host directly or indirectly. It effectively "blocks" the path of pathogens at the source.

1.  **Segregation of Faeces:** The most effective step is to confine excreta (e.g., in a pit or tank) so it does not contaminate the soil or water.
2.  **Blocking Vectors:** It prevents flies/insects from contacting faeces and then landing on food.
3.  **Preventing Direct Contact:** It stops pathogens from contaminating hands (Fingers) and inanimate objects (Fomites).

**Methods to Establish the Sanitation Barrier**
*   **[[Disposal of Wastes Solid Waste Management|Sanitary Latrine]]:** The primary method. A latrine is considered sanitary if it fulfils specific criteria (does not pollute soil/water, not accessible to flies, no nuisance).
*   **Water Seal:** In water-seal latrines (e.g., RCA or PRAI type), a small depth of water (approx. 2 cm) in the trap acts as a seal. This prevents:
    *   Access by flies to the night soil.
    *   Escape of foul gases and odours.
*   **Disposal Pits/Septic Tanks:** For safe containment and anaerobic digestion of waste.
*   **Sewerage Systems:** In urban areas, an underground water-carriage system removes excreta to a treatment plant.

**Secondary/Supplementary Measures**
While the physical segregation of faeces is the primary barrier, supplementary measures act as secondary barriers:
*   Protection of water supplies (Chlorination).
*   Personal hygiene (Hand washing).
*   Food sanitation (Covering food, washing vegetables).
*   Control of flies.

**Diseases Prevented (Faecal-Borne Diseases)**
Proper sanitation prevents the transmission of:
*   **Bacterial:** [[Enteric Fever|Typhoid]], Paratyphoid, [[Cholera]], Bacillary Dysentery.
*   **Viral:** [[Hepatitis A]], Hepatitis E, [[Orthopaedics/Jignotes/Pediatric Orthopaedics/Poliomyelitis|Poliomyelitis]], Rotavirus.
*   **Protozoal:** Amoebiasis, Giardiasis.
*   **Helminthic:** Roundworm (Ascariasis), Hookworm, Whipworm.

**Clinical Relevance**
*   **Sanitation as Medicine:** Improvements in sanitation (breaking the transmission cycle) have a greater impact on reducing community morbidity and mortality from enteric infections than therapeutic interventions alone.
*   **Hookworm Control:** Proper use of sanitary latrines is the primary prevention strategy for Ankylostomiasis by preventing soil pollution with infective larvae.
*   **Epidemic Control:** During outbreaks of Cholera or Hepatitis E, establishing a sanitation barrier (along with water purification) is critical to stop the spread.

**Mnemonic: The 5 Fs**
To remember the routes of transmission blocked by the barrier:
*   **F**lies
*   **F**ingers
*   **F**omites
*   **F**ood
*   **F**luid (Water)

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
