---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 345
---

# Lymphatic Drainage of Upper Limb

### Lymph Nodes of the Upper Limb

The lymphatic drainage of the upper limb is primarily managed by a vast network of nodes and vessels, culminating in the axillary lymph nodes. The nodes are distributed into terminal groups in the axilla and outlying groups in the arm and forearm.

#### Axillary Lymph Nodes
The axillary lymph nodes are the major terminal group for the upper limb, numbering between 20 to 30, and are scattered within the fibrofatty tissue of the axilla. They are anatomically and clinically divided into five sets:
*   **Anterior (Pectoral) Group:** Located along the lower border of the pectoralis minor muscle, closely associated with the lateral thoracic vessels.
*   **Posterior (Subscapular) Group:** Situated along the lower margin of the posterior axillary wall, following the course of the subscapular vessels.
*   **Lateral Group:** Positioned posteromedial to the [[axillary vein]]. These are the primary recipients of the deep lymphatic vessels from the upper limb.
*   **Central Group:** Lying within the fat of the upper axilla, these nodes receive lymph from the anterior, posterior, and lateral groups.
*   **Apical (Infraclavicular) Group:** Located deep to the [[clavipectoral fascia]] and medial to the axillary vein, serving as the final common pathway for all other axillary node groups.

> **Mnemonic to remember the Axillary Lymph Node Groups:**
> **A**ll **P**hysicians **L**ove **C**aring **A**natomists
> (**A**nterior, **P**osterior, **L**ateral, **C**entral, **A**pical)

#### Outlying Lymph Nodes
*   **Infraclavicular Nodes / Deltopectoral Node:** Lie on or within the clavipectoral fascia along the path of the [[cephalic vein]]. They primarily drain the thumb, its web space, and the upper part of the mammary gland.
*   **Superficial Cubital (Supratrochlear) Nodes:** Located just above the medial epicondyle of the humerus along the [[basilic vein]], responsible for draining the ulnar side of the forearm and hand.
*   **Deep Lymph Nodes:** Small, scattered nodes found along the medial side of the [[brachial artery]], at its bifurcation (the deep cubital lymph node), and occasionally along the arteries of the forearm.

> [!warning] Diagram Alert
> flowchart showing the superficial and deep lymphatic drainage pathways of the upper limb converging into the axillary lymph nodes and ultimately the subclavian trunk

### Lymphatic Vessels of the Upper Limb

The lymphatic vessels are divided into superficial and deep systems, which freely communicate with each other.

#### Superficial Lymphatics
*   The superficial lymphatics are significantly more numerous than the deep lymphatics and collect lymph from the skin and subcutaneous tissues.
*   In the hand, a dense palmar plexus drains predominantly into the dorsal lymph vessels of the hand, which then travel up the forearm.
*   The vessels largely follow the major superficial veins (cephalic vein and basilic vein).
*   The majority of these superficial vessels ultimately drain directly into the axillary lymph nodes.
*   **Exceptions:** A few vessels from the lateral side of the forearm drain into the infraclavicular nodes, and some from the medial side of the forearm drain into the superficial cubital nodes.
*   **Lymph Shed:** Lymphatic vessels on the back of the forearm and arm curve anteriorly around the medial and lateral borders to reach the axilla. This anatomical divergence creates a vertical, relatively lymph-vessel-free zone down the middle of the posterior arm and forearm, known as the lymph shed.

#### Deep Lymphatics
*   Deep lymphatics are less numerous than their superficial counterparts and drain structures deep to the [[deep fascia]].
*   They run alongside the main blood vessels of the limb (radial, ulnar, and brachial vessels) and predominantly terminate in the lateral group of axillary lymph nodes.

### Terminal Drainage
*   **Right Upper Limb:** Efferent vessels form the right subclavian trunk, which joins the right lymphatic duct or directly enters the right jugulosubclavian junction.
*   **Left Upper Limb:** Efferent vessels form the left subclavian trunk, which generally enters the [[thoracic duct]] but may independently empty into the left subclavian vein or [[internal jugular vein]].

### Clinical Anatomy

*   **Lymphangitis:** An acute inflammation of the lymphatic vessels. It typically presents as painful, red streaks visible through the skin, tracking from the site of infection toward the regional lymph nodes.
*   **Lymphadenitis:** Inflammation of the lymph nodes themselves. The affected nodes become enlarged, easily palpable, and tender to the touch, and may occasionally suppurate.
*   **Lymphoedema:** The accumulation of tissue fluid resulting in severe swelling. In the upper limb, this is most frequently seen following the surgical resection of axillary lymph nodes or radiation therapy as part of the treatment for carcinoma of the breast.
*   **Breast Cancer Metastasis:** The axillary lymph nodes are critical because they drain not only the upper limb but also the breast and the anterior/posterior body walls above the umbilicus. Tumors originating in the breast commonly metastasize to the anterior and central groups of axillary nodes.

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
