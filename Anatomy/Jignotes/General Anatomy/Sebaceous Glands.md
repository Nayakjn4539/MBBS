---
status: pending
tags: []
subject: Anatomy
topic: General Anatomy
up: 5
---

# Sebaceous Glands

Sebaceous glands are simple, branched saccular (alveolar) glands primarily found in the dermis of the skin. They are responsible for the secretion of sebum, an oily, lipid-rich substance that lubricates the skin and hair. 

#### Distribution and Location
*   **Widespread Distribution:** They are widely distributed throughout the body in thin skin (hairy skin) but are completely **absent** in thick skin such as the palms of the hands and soles of the feet.
*   **Pilosebaceous Unit:** Most sebaceous glands develop as diverticula from the epithelial root sheath of a hair follicle and empty their contents into the infundibulum of the follicle. Together with the hair follicle and the arrector pili muscle, they form the pilosebaceous unit.
*   **Highest Density:** They are especially abundant in the [[scalp]] and face.
*   **Hair-Independent Sebaceous Glands:** While most empty into hair follicles, some open directly onto the skin surface. These are found in specific locations:
    *   Lips and [[oral mucosa]] (often visible as Fordyce's spots).
    *   Areolae of nipple (known as Montgomery's tubercles).
    *   Labia minora and inner surface of the prepuce.
    *   Eyelids (specialized glands called Meibomian glands or tarsal glands).

*Mnemonic for Hair-Independent Sebaceous Glands:* **LAMP**
*   **L**ips
*   **A**reolae
*   **M**inora (Labia)
*   **P**repuce

#### Histological Structure
> [!warning] Diagram Alert
> histological section of a pilosebaceous unit showing the hair follicle, arrector pili muscle, and holocrine sebaceous gland acini with foamy cells

The gland consists of two main portions: a secretory portion ([[alveoli]] or acini) and a broad, short excretory duct.
1.  **Secretory Alveoli:**
    *   Enclosed in a basal lamina and supported by a thin dermal capsule and a rich capillary network.
    *   **Basal cells:** The outermost layer resting on the basement membrane. These are small, cuboidal, mitotically active stem cells that divide to continuously replenish the gland.
    *   **Sebocytes (Secretory cells):** As basal cells divide, their progeny move toward the center of the alveolus. They enlarge, become polyhedral, and accumulate massive amounts of lipid droplets, resembling multilocular adipocytes.
    *   As these cells mature, their nuclei undergo [[apoptosis]] and become pyknotic.
2.  **Excretory Duct:**
    *   A short, broad duct lined by [[stratified squamous epithelium]] that conveys sebum into the upper third (infundibulum) of the hair follicle.

**Appearance on H&E Staining:**
Because the lipid droplets are washed out and extracted by organic solvents during standard tissue processing, the cytoplasm of sebocytes appears empty, giving the cells a characteristic pale, **foamy appearance**.

#### Mechanism of Secretion: Holocrine
*   Sebaceous glands utilize **holocrine secretion**.
*   In this mode of secretion, the mature, lipid-filled sebocytes completely disintegrate and undergo programmed cell death. 
*   The entire dead cell, along with its accumulated lipid debris, is discharged into the duct as sebum.
*   The entire process of cell maturation and disintegration takes approximately 2 to 3 weeks.
*   **Role of Arrector pili muscle:** The sebaceous gland lies in the angle between the hair follicle and the arrector pili muscle. Contraction of this smooth muscle bundle squeezes the gland, aiding in the physical ejection of sebum onto the skin surface.

#### Functions of Sebum
*   **Lubrication:** Keeps the hair and stratum corneum supple and prevents them from becoming dry and brittle.
*   **Waterproofing:** Improves the water barrier function of the skin.
*   **Antimicrobial Activity:** Sebum contains cathelicidin and beta-defensin, which possess mild antibacterial and antifungal properties.

#### Clinical Anatomy & Pathology

| Clinical Condition | Description | Pathogenesis / Note |
| :--- | :--- | :--- |
| **[[Acne vulgaris]]** | Common inflammatory skin condition in adolescents. | Hair follicles become clogged with dead cell debris and sebum, forming a comedo (blackhead/whitehead). Anaerobic bacteria multiply, causing inflammation and pimples. |
| **Seborrhea** | Abnormally oily skin. | Overactive sebaceous glands producing excess sebum, often triggered by hormonal fluctuations (e.g., increased androgens). |
| **Sebaceous cyst** | A closed sac under the skin filled with cheesy/oily material. | Results from the obstruction of the duct of a sebaceous gland (caused by trauma or infection). Very common on the scalp. |
| **Fordyce's spots** | Small, painless, raised, pale yellow or white spots. | Ectopic, visible, physiological sebaceous glands found on the oral mucosa, vermilion border of the lips, and genitals. |
| **[[Chalazion]]** | Painless, localized swelling of the eyelid. | Caused by an obstructed Meibomian gland (a specialized modified sebaceous gland of the tarsal plate). |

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
