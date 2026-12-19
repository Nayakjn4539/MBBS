---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 306
---

# Ascaris Lumbricoides

### **Ascaris lumbricoides (Giant Roundworm)**

**Classification and Habitat**
*   **Phylum**: Nemathelminths (Roundworms).
*   **Habitat**: The adult worms primarily reside in the lumen of the small intestine of humans.

**Morphology**
*   **Adult Worms**: They are elongated, cylindrical, and unsegmented. 
*   **Larva**: The parasite passes through four developmental stages (L1 to L4).
*   **Eggs**: Ascaris lumbricoides is an oviparous nematode, meaning it lays eggs. A single female worm can lay up to 240,000 eggs in a day. The eggs are classified into two distinct morphological types:

| Feature | Fertilized Eggs | Unfertilized Eggs |
| :--- | :--- | :--- |
| **Shape** | Round to oval. | Elongated. |
| **Size** | 50–70 µm × 40–50 µm. | 90 µm × 45 µm. |
| **Shell/Covering** | Thick shell covered by a thick, mammillated albuminous coat. | Albuminous coat is thin, distorted, and scanty. |
| **Internal Structure** | Crescentic space present at the poles. | No crescentic space at the poles. |
| **Bile Staining** | Yes, appears golden brown in a saline mount. | Yes, appears golden brown in a saline mount. |

*Note:* Sometimes, the fertilized eggs lose their thick mammillated albuminous coat and are referred to as decorticated eggs.

**Life Cycle**
*   **Host Requirement**: The life cycle is direct and gets completed in a single definitive host, which is Man.
*   **Infective Form**: Embryonated eggs containing the **L2 larva**.
*   **Mode of Transmission**: Infection is acquired via the feco-oral route through the ingestion of embryonated eggs present in contaminated food, water, or soil.
*   **Migration Pathway**:
    1.  Upon ingestion, the eggs hatch in the small intestine.
    2.  The larvae penetrate the intestinal wall and migrate through the bloodstream to the [[Anantomical development of lungs|lungs]].
    3.  In the lungs, they mature, are coughed up the respiratory tree, and subsequently swallowed back into the gastrointestinal tract.
    4.  They finally reach the small intestine where they develop into mature adult worms.

> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Ascaris lumbricoides, highlighting the ingestion of embryonated eggs, blood migration to the lungs, coughing up, swallowing, and final maturation in the small intestine

**Pathogenesis and Clinical Features**
The clinical manifestations are broadly divided based on the stage of the parasite:
*   **Larval Migration (Pulmonary Phase)**: The migration of larvae through the pulmonary capillaries causes traumatic damage leading to Ascaris pneumonitis or Loeffler's syndrome. This is clinically characterized by eosinophilic pneumonia, cough, and dyspnea.
*   **Adult Worms (Intestinal Phase)**: Infections can cause diarrhea, abdominal pain, and significant malnutrition. Heavy worm burdens can lead to severe [[Intestinal Obstruction in neonate|intestinal obstruction]] and mechanical trauma.
*   **Ectopic Migration**: Wandering worms can result in visceral larva migrans.

**Laboratory Diagnosis**
*   **Macroscopic Examination**: Intact adult worms can occasionally be recovered in stool or vomitus.
*   **Microscopy**:
    *   **Stool Examination**: Saline and iodine wet mounts are utilized to detect the characteristic fertilized eggs or unfertilized eggs. A chitin sheath is seen on both poles of the embryo. 
    *   **Concentration Techniques**: The saturated salt flotation technique is highly useful for concentrating fertilized eggs.
    *   **Crystals**: Charcot-Leyden crystals, which are diamond-shaped breakdown products of eosinophils, can be observed in both the stool and sputum of infected patients.
*   **Blood Tests**: Patients typically exhibit prominent peripheral blood eosinophilia.

**Treatment**
*   The primary drug of choice for treating ascariasis is [[Albendazole]].
*   Alternative anthelmintic agents include [[Mebendazole]] and [[Ivermectin]].

*Mnemonic for Nematodes causing Lung Migration:*
**ASH**
*   **A** - Ascaris lumbricoides
*   **S** - [[Strongyloides stercoralis]]
*   **H** - [[Hookworm Infection|Hookworm]]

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
