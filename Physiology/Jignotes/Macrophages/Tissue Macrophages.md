---
status: pending
tags: []
subject: Physiology
topic: Macrophages
up: 453
---

# Tissue Macrophages

### Tissue Macrophages & The Mononuclear Phagocyte System

[[Monocytes]] circulate in the bloodstream and migrate into tissues, where they undergo significant cellular changes. Upon entering tissues, they increase in size, develop numerous intracellular organelles, and mature into highly phagocytic cells known as tissue macrophages. 

While some of these cells remain mobile within the tissues (wandering macrophages), a large portion becomes attached to specific tissue sites (fixed macrophages), where they can remain for months or even years. Collectively, these fixed and wandering macrophagesâ€”along with specialized endothelial cells in the bone marrow, [[spleen]], and [[lymph nodes]]â€”form the [[mononuclear phagocyte system]] (MPS), which is historically referred to as the reticuloendothelial system.

> [!warning] Diagram Alert
> Flowchart illustrating the maturation of a circulating monocyte into various fixed tissue macrophages categorized by organ system

#### Anatomical Distribution of Tissue Macrophages
Because different organs face unique exposures to pathogens and debris, tissue macrophages are strategically distributed and specially named based on their anatomical location:

| Macrophage Name | Anatomical Location |
| :--- | :--- |
| **[[Kupffer cells]]** | Liver (lining the sinusoids) |
| **Alveolar macrophages** | Lungs |
| **Microglia** | Brain / Central Nervous System |
| **[[Osteoclasts]]** | Bone marrow / Bone |
| **Mesangial cells** | [[Kidney]] |
| **[[Langerhans Cell Histiocytosis\|Langerhans cells]] / [[Dendritic cells]]** | Skin |
| **Histiocytes** | Connective tissue |
| **Red pulp macrophages** | Spleen |
| **Type A cells** | Synovium (Joint cavities) |
| **Pleural and Peritoneal macrophages** | Body cavities |
| **Epithelioid cells & Multinucleate giant cells** | Inflammatory tissues |

#### Specific Roles of Key Tissue Macrophages

*   **Kupffer Cells:** Located tightly along the liver sinusoids. They phagocytize particulate matter and bacteria entering the liver via the portal venous system, effectively destroying foreign agents before they can reach the systemic circulation.
*   **Alveolar Macrophages:** Located in the alveoli of the lungs. They engulf inhaled environmental particles and microorganisms. Once filled, they often transport the engulfed debris to the ciliated regions of the respiratory tract (the mucociliary escalator) for physical elimination.
*   **Microglia:** The resident immune cells of the central nervous system, responsible for clearing cellular debris and protecting neural tissue from infection.
*   **Histiocytes and Langerhans Cells:** Positioned in connective tissues and the subcutaneous layers of the skin. If the protective skin barrier is broken, these local macrophages rapidly divide *in situ* to attack and destroy invading infectious agents.
*   **Lymph Node Macrophages:** Foreign particles that evade direct destruction in local tissues enter the lymphatic flow. These particles are subsequently trapped and eliminated in a meshwork of sinuses lined by specialized macrophages within the lymph nodes.
*   **Splenic Macrophages:** Located primarily in the trabecular meshwork of the red pulp. They serve an exceptional role in phagocytizing unwanted blood-borne debris, especially old, senescent, or abnormal red blood cells.

#### Primary Functions of the Mononuclear Phagocyte System

*   **Robust [[Phagocytosis]]:** Tissue macrophages possess an immense capacity for engulfment. Compared to [[Leukocyte Classification#Neutrophils|neutrophils]], macrophages can phagocytize up to five times as many bacteria, as well as much larger particles including necrotic tissue and even entire neutrophils.
*   **Chronic Immune Defense:** While neutrophils serve as the first line of defense against acute infections, macrophages act as a powerful second line of defense, particularly dominant in combating chronic infections and parasitic invasions.
*   **[[Antigen Presentation]]:** Macrophages digest foreign materials and present the processed antigen fragments to [[lymphocytes]], a vital step for initiating the adaptive immune response.
*   **Secretion of Inflammatory Mediators:** Macrophages secrete numerous potent substances that modulate inflammation and healing. These include acid hydrolases, neutral proteases, oxygen free radicals, coagulation factors, and [[arachidonic acid]] derivatives such as [[prostaglandins]] and [[leukotrienes]]. They also secrete monokines that influence body temperature regulation and intermediary metabolism.

#### Mnemonic for Tissue Macrophages
To easily remember the most heavily tested tissue macrophages and their respective locations, remember: **"K**ids **M**ake **A**wesome **O**rigami **H**ouses"
*   **K**upffer cells = Liver
*   **M**icroglia = Brain
*   **A**lveolar macrophages = Lungs
*   **O**steoclasts = Bone
*   **H**istiocytes = Skin/Connective tissue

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
