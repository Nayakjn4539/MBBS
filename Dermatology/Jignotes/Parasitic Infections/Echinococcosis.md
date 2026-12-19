---
status: pending
tags: []
subject: Dermatology
topic: Parasitic Infections
up: 96
---

# Echinococcosis

### Overview and Etiology
**Echinococcosis**, commonly known as hydatid disease, is a parasitic infection primarily caused by the tapeworm *[[Echinococcus granulosus]]*. The infection classically leads to the formation of hydatid cysts in various organs, most notably the liver and the [[Anantomical development of lungs|lungs]], though it can occasionally present with direct cutaneous or reactive dermatologic findings.

> [!warning] Diagram Alert
> Flowchart showing the transmission cycle of Echinococcus granulosus from infected dog feces to human ingestion, detailing the subsequent spread to the liver, lungs, and skin

### Transmission
Humans serve as an accidental intermediate host. Infection is acquired through the fecal-oral route via the ingestion of parasitic ova. 
*   **Sources of Ingestion:** 
    *   Directly from contaminated hands.
    *   Consuming food or water contaminated with ova.
    *   Contact with containers or fomites soiled by ova-contaminated feces from an infected dog.

### Clinical Manifestations

#### Systemic Involvement
*   **Primary Organs:** The liver and the lungs are the primary sites for *Echinococcus granulosus* infestation.
*   **Hepatic Disease:** Deep hepatic cysts can present superficially as a cutaneous abscess or draining cutaneous fistula.

#### Cutaneous and Reactive Findings
While the primary infestation is internal, dermatologic manifestations fall into two major categories: direct cyst extensions and reactive inflammatory responses.

| Manifestation Type              | Clinical Features                                                                                                                                                                                                                                                                           |
| :------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Direct Skin Involvement**     | - Manifests as soft, fluctuating, semitranslucent cystic tumors.<br>- Commonly found in the supraumbilical area as [[fistulas]] extending from underlying liver involvement.<br>- Over time, following the death of the larva, these tumors often become fibrotic or undergo calcification. |
| **Reactive Cutaneous Findings** | - Intractable [[urticaria]] and severe pruritus.<br>- Appearance of [[acute generalized exanthematous pustulosis]].<br>- Systemic [[Pulmonary Eosinophilia\|eosinophilia]].                                                                                                                                     |

> **Note:** These reactive findings (urticaria, eosinophilia) are not exclusive to echinococcosis and may represent general skin manifestations of various helminthic infections, including other tapeworm infestations.

### Treatment and Management
Management of hydatid disease involves a combination of careful surgical and medical interventions.

*   **Surgical Intervention:** The primary treatment is surgical excision. 
    *   *Critical Precaution:* Extreme care must be taken to **avoid rupturing the cyst** during removal, as spillage of cyst contents can lead to severe allergic reactions, anaphylaxis, or dissemination of the parasite.
*   **Medical Therapy:** [[Albendazole]] is the pharmacological treatment of choice.
*   **Combined Modalities:** percutaneous drainage combined with albendazole therapy is a viable alternative or adjunct to complete excision.

### Quick Mnemonic
To easily remember the key facts of Echinococcosis, remember **DOG CURE**:
*   **D**ogs (Infected feces source)
*   **O**va ingestion (Fecal-oral route)
*   **G**ranulosus (*Echinococcus granulosus*)
*   **C**ystic tumors (Semitranslucent, fluctuating)
*   **U**rticaria (And other reactive rashes like AGEP)
*   **R**upture (Must avoid during surgery!)
*   **E**xcision / **E**osinophilia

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
