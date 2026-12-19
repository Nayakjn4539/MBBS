---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 344
---

# Lymph Nodes of Upper Limb

### Overview of Lymph Nodes of the Upper Limb
The lymphatic system of the upper limb consists of superficial and deep networks that ultimately drain into the regional filtering hubs, primarily the axillary lymph nodes. The system acts as the first line of defense, filtering out cellular debris and microorganisms via [[macrophages]].

> [!warning] Diagram Alert
> flowchart showing the lymphatic drainage pathway from the superficial and deep networks of the upper limb to the axillary lymph nodes and subclavian trunk

### Superficial Lymph Nodes
The superficial nodes are located within the superficial fascia and are closely associated with the major superficial veins of the upper limb. 

*   **Superficial cubital nodes (or supratrochlear nodes)**: Situated just above the medial epicondyle of the humerus, running alongside the [[basilic vein]]. They drain lymph from the ulnar side of the hand and forearm.
*   **Deltopectoral node**: Located in the deltopectoral groove along the [[cephalic vein]]. It is considered a displaced node of the infraclavicular set and drains similar structures.
*   **Infraclavicular nodes**: Lie on or within the [[clavipectoral fascia]] along the cephalic vein. They drain the upper part of the mammary gland, as well as the thumb and its web space.

### Deep Lymph Nodes
Deep lymphatics are much less numerous than superficial ones and drain structures lying deep to the deep fascia. They accompany the principal blood vessels and end mainly in the axillary lymph nodes. A few isolated deep nodes include:
*   Nodes along the medial side of the [[brachial artery]].
*   The deep cubital lymph node, located at the bifurcation of the brachial artery.

### Axillary Lymph Nodes
The axillary lymph nodes are the most clinically significant group in the upper limb and thoracic wall. There are typically 20 to 30 nodes scattered in the fibrofatty tissue of the [[axilla]]. They are divided into five distinct groups.

**Mnemonic to remember the 5 groups of Axillary Lymph Nodes:**
*Angry Pigs Can't Look At-you!*
*   **A**ngry = **A**nterior (Pectoral)
*   **P**igs = **P**osterior (Subscapular)
*   **C**an't = **C**entral
*   **L**ook = **L**ateral
*   **A**t-you = **A**pical

| Group | Location | Areas Drained |
| :--- | :--- | :--- |
| **Anterior (Pectoral) group** | Along the lower border of the [[pectoralis minor]] on the lateral thoracic vessels. | Central and lateral parts of the mammary gland, and the anterolateral body wall above the [[umbilicus]]. |
| **Posterior (Subscapular) group** | Along the lower margin of the posterior axillary wall, on the subscapular vessels. | Posterior body wall extending down to the iliac crest. |
| **Lateral group** | Posteromedial to the [[axillary vein]]. | Most of the upper limb. |
| **Central group** | Embedded in the fat of the upper axilla. | Receives lymph from the anterior, posterior, and lateral groups. |
| **Apical (Infraclavicular) group** | Deep to the clavipectoral fascia, lying along the axillary vessels. | Receives lymph from the central group, the upper part of the mammary gland, and the thumb and its web. |

*Note on Drainage Pathway:* Lymph flows from the Anterior, Posterior, and Lateral groups $\rightarrow$ Central group $\rightarrow$ Apical group $\rightarrow$ supraclavicular nodes (or directly into the subclavian trunk).

### Clinical Anatomy of Upper Limb Lymphatics

*   **Lymphangitis**: Acute inflammation of the lymphatic vessels. Clinically, these inflamed vessels present as painful, red, and tender streaks visible through the skin.
*   **[[Lymphadenitis]]**: Inflammation of the lymph nodes themselves, which may be acute or chronic. The nodes become enlarged, palpable, and painful.
*   **Lymphoedema**: Obstruction of the lymph vessels leading to the accumulation of tissue fluid in the area of drainage. In the upper limb, a common cause is the surgical removal of axillary lymph nodes or radiation therapy during the treatment of carcinoma of the breast.
*   **Spread of [[Breast Cancer]]**: Because 75% of the lymph from the mammary gland drains into the axillary lymph nodes, these nodes are frequently involved in the metastasis of carcinoma of the breast. The first node to receive lymph from a tumor-bearing area is termed the sentinel node.
*   **Referred Pain from Axillary Lymph Nodes**: The intercostobrachial nerve is intimately related to the central group of axillary nodes. Enlargement of these nodes (e.g., due to malignancy or infection) can compress this nerve, causing referred pain along the medial side of the upper arm.
*   **Clinical Examination**: Enlarged axillary nodes can be palpated. To properly examine them bilaterally, the physician must use the right hand to palpate the left axillary nodes, and the left hand to palpate the right axillary nodes.

> [!warning] Diagram Alert
> drawing of the axilla showing the anatomical locations of the five groups of axillary lymph nodes relative to the pectoralis minor and major axillary vessels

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
