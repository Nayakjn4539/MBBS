---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1354
---
# Azelaic Acid

*Please note: While the provided sources identify azelaic acid as a pharmacological agent used for dermatologic conditions like [[acne vulgaris]], detailed pharmacology (such as the specific mechanism of action, side effects, and off-label uses) is not explicitly described in the sources. This additional comprehensive information is drawn from external medical knowledge to fully answer your query; you may want to independently verify this information.*

### Azelaic Acid

#### Pharmacological Profile
Azelaic acid is a naturally occurring saturated dicarboxylic acid. It is primarily utilized as a topical therapeutic agent for various dermatologic disorders, specifically those involving the skin and mucous membranes. 

#### Mechanism of Action
The therapeutic efficacy of azelaic acid is attributed to multiple pathways:
*   **Antibacterial Action:** It inhibits the synthesis of cellular proteins in **Cutibacterium acnes** (formerly *Propionibacterium acnes*), the primary bacteria implicated in the pathogenesis of acne.
*   **Comedolytic & Anti-keratinizing Effects:** It normalizes the disordered keratinization process in the sebaceous follicles, thereby reducing the formation of comedones (blackheads and whiteheads) and preventing follicular obstruction.
*   **Anti-inflammatory Properties:** It scavenges free radicals (reactive oxygen species) and reduces the production of pro-inflammatory [[Cytokines|cytokines]].
*   **Inhibition of Tyrosinase:** It acts as a competitive inhibitor of tyrosinase, the key enzyme in [[melanin]] synthesis, which reduces hyperpigmentation by selectively targeting hyperactive melanocytes.

> [!warning] Diagram Alert
> Flowchart showing the multiple mechanisms of action of azelaic acid including antibacterial, anti-inflammatory, anti-keratinizing, and tyrosinase inhibition pathways

#### Clinical Uses
| Indication | Description |
| :--- | :--- |
| **Acne Vulgaris** | First-line or adjunctive topical treatment for mild to moderate inflammatory and non-inflammatory acne. |
| **[[Rosacea]]** | Highly effective in reducing the inflammatory papules and pustules associated with mild-to-moderate papulopustular rosacea. |
| **[[Melasma]] & Hyperpigmentation** | Used to treat post-inflammatory hyperpigmentation and melasma due to its ability to selectively target and downregulate hyperactive melanocytes without affecting normal skin pigment. |

#### Adverse Effects
Topical application is generally well-tolerated, but localized cutaneous reactions may occur, especially during the initial weeks of treatment:
*   Mild erythema (redness).
*   Pruritus (itching) and burning/stinging sensation at the application site.
*   Skin dryness and scaling.
*(Note: Systemic absorption is minimal (<4%), making systemic side effects exceptionally rare).*

#### Clinical Advantages Over Other Agents
*   **No Bacterial Resistance:** Does not cause bacterial resistance, unlike topical macrolides or other antibiotics.
*   **No Photosensitivity:** Lacks the photosensitizing properties of Isotretinoin (though routine sun protection is always advised for skin conditions).
*   **Pregnancy Safety:** Highly safe for use during pregnancy (FDA Category B) compared to retinoids, which are strictly contraindicated.

#### Mnemonic for Azelaic Acid Properties
**A Z E L A I C**
*   **A** - **A**ntimicrobial (targets *Cutibacterium acnes*)
*   **Z** - **Z**aps Tyrosinase (inhibits melanin production)
*   **E** - **E**rythema (common local side effect)
*   **L** - **L**ightens skin (treats post-inflammatory hyperpigmentation)
*   **A** - **A**cne and rosacea treatment
*   **I** - **I**nflammation decreased (scavenges free radicals)
*   **C** - **C**omedolytic action (normalizes follicular keratinization)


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
