---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 353
---

# Vascular Anomalies

### Classification of Vascular Anomalies and Tumors

Vascular anomalies and neoplasms range from benign developmental malformations to highly aggressive malignant tumors. They generally arise from [[Mechanisms maintining Fluidity of Blood|endothelial cells]] or the supporting cells that surround blood vessels. 

> [!warning] Diagram Alert
> flowchart showing the classification of vascular anomalies into benign conditions/ectasias, intermediate-grade neoplasms, and malignant tumors

| Category | Examples |
| :--- | :--- |
| **Vascular Ectasias** | Nevus flammeus, Spider telangiectasia, [[Hereditary hemorrhagic telangiectasia]] |
| **Benign Tumors & Malformations** | Capillary hemangioma, Cavernous hemangioma, Glomus tumor, [[Lymphangioma]], Arteriovenous malformations |
| **Reactive Vascular Proliferations** | [[Bartonella Henselae\|Bacillary angiomatosis]], Pyogenic granuloma |
| **Intermediate-Grade Neoplasms** | [[Kaposi sarcoma]], Hemangioendothelioma |
| **Malignant Tumors** | [[Angiosarcoma]], Hemangiopericytoma |

### Vascular Ectasias (Dilatations)

Vascular ectasias are not true neoplasms but rather localized non-neoplastic dilations of pre-existing vessels.

#### 1. Nevus Flammeus and Port Wine Stain
*   **Nevus flammeus**: Commonly known as a "birthmark", this is the most frequent form of [[vascular ectasia]]. It presents as a light pink to deep purple flat lesion on the head or neck and typically regresses spontaneously.
*   **Port wine stain**: A specific, persistent type of nevus flammeus that grows proportionally with the child, thickens the skin surface, and does not regress. 
*   **Sturge-Weber syndrome**: If a port wine stain is present in the distribution of the [[trigeminal nerve]], it may be a component of this rare congenital disorder, also known as encephalotrigeminal angiomatosis. It is caused by a somatic single-nucleotide missense mutation in the GNAQ gene. 

> **Mnemonic for Sturge-Weber syndrome (STURGE):**
> **S** - **[[Seizures]]** and **Skull radiopacities**
> **T** - **Trigeminal nerve** distribution of the birthmark
> **U** - **Unilateral** [[hemiplegia]]
> **R** - **Retardation** ([[Somatotropes|intellectual disability]])
> **G** - **GNAQ mutation**
> **E** - **Encephalotrigeminal angiomatosis**

#### 2. Spider Telangiectasia
*   These are radial, often pulsatile, non-neoplastic vascular malformations that resemble a spider. 
*   They are composed of dilated subcutaneous arteries or arterioles forming the "legs" around a central core that blanches upon applying pressure.

#### 3. Hereditary Hemorrhagic Telangiectasia
*   Also known as **Osler-Weber-Rendu disease**.
*   It is an autosomal dominant disorder characterized by multiple small aneurysmal telangiectasias localized to the skin and mucous membranes.

### Benign Vascular Tumors 

#### 1. Hemangiomas
[[Vascular Anomalies|Hemangiomas]] are the most common benign tumors of infancy and childhood. They are difficult to definitively separate from vascular malformations or hamartomas.

| Feature | Capillary Hemangioma | Cavernous Hemangioma |
| :--- | :--- | :--- |
| **Frequency & Location** | Most common type; found in skin, subcutaneous tissues, and mucous membranes. | Less common; involves deep structures and internal visceral organs (e.g., liver, spleen, brain). |
| **Morphology** | Unencapsulated lobules of thin-walled, capillary-sized vessels lined by plump endothelial cells. | Poorly defined, unencapsulated masses of large, dilated cavernous vascular spaces separated by connective tissue. |
| **Clinical Behavior** | Many regress spontaneously (e.g., juvenile capillary hemangioma). | Locally destructive, no tendency to regress, and frequently requires surgical intervention. |
| **Complications/Associations** | Cosmetic issues. | Intravascular thrombosis with dystrophic calcification; associated with **von Hippel-Lindau disease**. |

#### 2. Lymphangiomas
Lymphangiomas are the benign lymphatic counterparts of hemangiomas.

*   **Simple lymphangioma** (Capillary lymphangioma): Composed of small, capillary-sized lymphatic channels. 
*   **Cavernous lymphangioma** (Cystic lymphangioma / Cystic hygroma): Characterized by large, dilated lymphatic spaces. They typically present in the neck or axilla of children and can produce gross deformity. The margins are poorly defined, making complete surgical excision difficult. 

#### 3. Glomus Tumor (Glomangioma)
*   **Definition**: An exquisitely painful, benign true tumor arising from the modified smooth muscle cells of the glomus body. 
*   **Function**: The glomus body is a specialized arteriovenous anastomosis crucial for [[thermoregulation]].
*   **Clinical Presentation**: Typically manifests as a small (<1 cm), firm, red-blue nodule most commonly located in the distal portion of the digits, specifically beneath the fingernails.
*   **Histopathology**: Shows nests and aggregates of specialized glomus cells (small, round to oval with scanty cytoplasm) branching through a connective tissue stroma filled with vascular structures.

### Other Congenital Vascular Anomalies

#### 1. Arteriovenous Malformations (AVMs)
*   These are abnormal, direct structural connections between arteries and veins that completely bypass the intervening capillary bed.
*   They can cause significant clinical issues depending on their location, such as high-output heart failure or risk of severe hemorrhage (especially if located in the brain).

#### 2. Reactive Vascular Proliferations
*   **Bacillary angiomatosis**: A reactive vascular proliferation caused by opportunistic bacterial infections (*Bartonella* species) mainly observed in immunocompromised individuals, such as those with [[acquired immunodeficiency syndrome]] (AIDS).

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
