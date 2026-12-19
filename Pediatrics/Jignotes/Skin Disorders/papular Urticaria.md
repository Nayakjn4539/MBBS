---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 544
---

### Papular Urticaria

**Definition and Etiology**
Papular urticaria is a common cutaneous hypersensitivity reaction triggered by the bites of arthropods. 
*   **Common culprits:** Mosquitoes and [[fleas]].

**Clinical Features and Pathogenesis**
The lesions characteristically evolve over time and present with distinct morphological features:
*   **Initial Stage:** Presents as an itchy, urticarial wheal at the exact site of the insect bite.
*   **Evolution:** The wheal rapidly evolves into a firm pruritic papule that typically persists for several days.
*   **Hallmark Signs:** The lesion frequently exhibits a central hemorrhagic punctum and may occasionally be surmounted by a tiny vesicle.
*   **Recrudescence:** A unique feature of this condition is that *new bites* by the same arthropod species can cause a recrudescence (reactivation) of inflammation and pruritus in both existing and previously healed lesions.

> [!warning] Diagram Alert
> close up of skin showing a firm pruritic papule with a central hemorrhagic punctum characteristic of papular urticaria

**Complications and Sequelae**
Due to the intense pruritus and subsequent scratching, patients often develop secondary changes:
*   Secondary bacterial infection
*   Eczematization of the skin
*   Post-inflammatory hyperpigmentation and hypopigmentation (particularly noticeable and problematic in darkly pigmented individuals).

**Management and Prevention**
The treatment focuses on symptomatic relief, treating secondary complications, and preventing further bites.

| Modality | Interventions |
| :--- | :--- |
| **Preventive Measures** | - Use of protective clothing to minimize exposed skin. <br> - Judicious application of insect repellents. <br> - Identification and treatment of infested pets to remove the source of fleas or insects. |
| **Pharmacological Therapy** | - **Oral antihistamines:** To reduce intense pruritus and control the underlying hypersensitivity reaction. <br> - **Topical steroid-antibiotic combination:** To reduce local inflammation and treat or prevent secondary bacterial infections resulting from excoriation. |

**Mnemonic for Management: P-E-T-S**
*   **P**rotective clothing & Repellents
*   **E**liminate source (treat infested pets)
*   **T**opical steroid-antibiotic combinations
*   **S**ystemic (oral) antihistamines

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
