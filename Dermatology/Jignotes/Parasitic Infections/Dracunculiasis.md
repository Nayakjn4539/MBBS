---
status: pending
tags: []
subject: Dermatology
topic: Parasitic Infections
up: 97
---

# Dracunculiasis

### Dracunculiasis (Guinea Worm Disease)

Dracunculiasis, also known as Guinea worm disease, dracontiasis, or Medina worm, is a chronic parasitic infection caused by the nematode [[Dracunculus medinensis]]. Due to aggressive global eradication campaigns, the disease is now limited to remote villages in several sub-Saharan African countries and is on the verge of becoming a historical footnote.

#### Etiology and Pathogenesis
The infection is acquired through the ingestion of contaminated drinking water. 
1. **Transmission:** Humans contract the disease by drinking water containing infected water fleas of the genus Cyclops, which serve as the intermediate host for the parasite.
2. **Internal Migration and Maturation:** Once ingested, the larvae penetrate the gastric mucosa or [[intestinal mucosa]] and migrate into the mesentery. Within the mesentery, the larvae mature sexually over a period of approximately 10 weeks. 
3. **Cutaneous Emergence:** After mating, the female worm slowly burrows through the subcutaneous tissue toward the cutaneous surface to deposit her larvae.

> [!warning] Diagram Alert
> flowchart illustrating the life cycle of Dracunculus medinensis from ingestion of Cyclops in contaminated water to the emergence of the adult female worm from the skin

#### Clinical Features
The disease remains asymptomatic during the long incubation period and only manifests when the female worm attempts to emerge from the host's body.
*   **Palpable Mass:** As the worm approaches the skin surface, it may be felt as a palpable cordlike thickening within the subcutaneous tissue.
*   **Cutaneous Lesions:** An indurated cutaneous papule forms at the site of emergence. This papule soon vesiculates and breaks down into a painful ulcer. 
*   **Location:** The ulcer predominantly occurs on the lower extremities (legs). 
*   **Worm Visibility:** The head or body of the worm is often visibly protruding from the ulcer base.
*   **Larval Discharge:** When the affected area comes into contact with water, the worm rapidly discharges its larvae into the water. These larvae are subsequently ingested by water fleas, contaminating the water supply and completing the [[Ascariasis#Life Cycle|life cycle]].

#### Complications
The primary complication arises from improper extraction of the worm. If the worm is ruptured or broken during removal, the internal larvae and highly antigenic fluids escape into the surrounding host tissues. This triggers a massive, fulminating inflammation that causes severe pain and localized tissue damage. 

#### Treatment and Management
Management focuses on the safe removal of the parasite and mitigation of localized [[inflammation]]. 

| Treatment Modality | Clinical Description | Important Considerations |
| :--- | :--- | :--- |
| **Traditional Extraction** | Gradually extracting the worm a little each day (often rolling it around a small stick). | Extreme care must be taken not to rupture the worm to prevent fulminating inflammation. |
| **Surgical Removal** | Excisional removal of the intact worm from the subcutaneous tissue. | Considered the primary treatment of choice when feasible. |
| **Pharmacotherapy** | Administration of oral [[Metronidazole]] (500 mg/day). | Resolves local inflammation, permitting much easier extraction of the worm. |
| **Local Care** | Immersion of the affected limb in warm water. | Promotes the rapid emergence of the worm from the ulcer. |

#### Prevention and Eradication
Because there is no vaccine or specific medication to kill the parasite prior to emergence, prevention relies entirely on interrupting the life cycle through public health and sanitation measures. 
*   Providing safe drinking water through the use of boreholes.
*   Filtering drinking water through mesh fibers to remove the infected water fleas.

#### 💡 Mnemonic for Dracunculiasis
To easily recall the key attributes of the disease, remember the acronym **WORM**:
*   **W** - **W**aterborne transmission (ingestion of Cyclops in water).
*   **O** - **O**ut of the leg (emerges forming a painful ulcer on the lower extremity).
*   **R** - **R**oll it out slowly (gradual extraction prevents fulminating inflammation).
*   **M** - **M**etronidazole (used to decrease inflammation and aid removal).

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
