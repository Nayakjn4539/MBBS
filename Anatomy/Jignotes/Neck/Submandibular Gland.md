---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1112
---

# Submandibular Gland

The submandibular gland is a large, J-shaped, mixed salivary gland (predominantly serous) that weighs approximately 15 to 20 grams. It is situated in the anterior part of the digastric triangle (submandibular region) of the neck.

#### Capsules of the Gland
The gland is protected by two capsules:
*   **True Capsule:** Formed by the condensation of the fibrous stroma of the gland itself.
*   **False Capsule:** Formed by the splitting of the investing layer of the deep cervical fascia. 
    *   *Superficial lamina:* Attached to the base of the mandible and covers the inferior surface of the gland.
    *   *Deep lamina:* Attached to the mylohyoid line of the mandible and covers the medial surface of the gland.

> [!warning] Diagram Alert
> coronal section showing the superficial and deep parts of the submandibular gland wrapping around the mylohyoid muscle

#### Parts and Relations
The gland is divided into a larger superficial part and a smaller deep part by the posterior border of the [[mylohyoid muscle]]. 

**1. Superficial Part**
This part fills the digastric triangle and extends superiorly deep to the mandible up to the mylohyoid line. It presents three surfaces:
*   **Inferior Surface:** Covered by skin, platysma, cervical branch of the facial nerve, deep fascia, facial vein, and submandibular lymph nodes.
*   **Lateral Surface:** Related to the submandibular fossa on the medial surface of the mandible, the insertion of the medial pterygoid muscle, and the facial artery.
*   **Medial Surface:** Rests on the mylohyoid, hyoglossus, and styloglossus muscles. 

**2. Deep Part**
The deep part is small and lies deep to the mylohyoid muscle and superficial to the hyoglossus muscle. 
*   **Relations:** It is intimately related to the [[lingual nerve]] and submandibular ganglion superiorly, and the hypoglossal nerve (CN XII) and its accompanying veins inferiorly.

| Feature | Superficial Part | Deep Part |
| :--- | :--- | :--- |
| **Size** | Larger | Smaller |
| **Location** | Superficial to mylohyoid muscle | Deep to mylohyoid, on the hyoglossus muscle |
| **Prominent Nerve Relations** | Cervical branch of facial nerve (inferiorly) | Lingual nerve (superiorly), Hypoglossal nerve (inferiorly) |
| **Vascular Relations** | Facial vein (inferiorly), Facial artery (laterally) | Lingual artery (deep to hyoglossus) |

#### Submandibular Duct (Wharton's Duct)
*   **Origin & Course:** It emerges from the anterior end of the deep part of the gland. It runs forward on the hyoglossus muscle, deep to the mylohyoid.
*   **Relation to Lingual Nerve:** The lingual nerve has a highly specific "triple relation" with the duct. It crosses the duct laterally, hooks under it, and then ascends medially to reach the tongue.
*   **Termination:** It opens into the floor of the mouth at the summit of the sublingual papilla, situated at the side of the frenulum of the tongue.

#### Nerve Supply
The gland receives secretomotor (parasympathetic), sympathetic, and sensory innervation.

*   **Parasympathetic (Secretomotor) Pathway:** 
    *   *Pathway:* Superior salivatory nucleus (Pons) $\rightarrow$ Facial nerve (CN VII) $\rightarrow$ [[chorda tympani nerve]] $\rightarrow$ joins Lingual nerve $\rightarrow$ Submandibular ganglion (relay) $\rightarrow$ Postganglionic fibers supply the gland.
    *   *Function:* Stimulates thin, watery, enzyme-rich saliva production.
*   **Sympathetic Pathway:** 
    *   Derived from the plexus around the facial artery (postganglionic fibers from the superior cervical sympathetic ganglion).
    *   *Function:* Vasomotor; stimulates thick, viscous, mucus-rich saliva production.
*   **Sensory Supply:** Reaches the gland directly through the lingual nerve.

*Mnemonic for Parasympathetic Pathway:* **S**ome **F**aces **C**an **L**ook **S**ad
(**S**uperior salivatory nucleus $\rightarrow$ **F**acial nerve $\rightarrow$ **C**horda tympani $\rightarrow$ **L**ingual nerve $\rightarrow$ **S**ubmandibular ganglion)

> [!warning] Diagram Alert
> secretomotor pathway of the submandibular gland showing the chorda tympani and submandibular ganglion

#### Blood Supply & Lymphatic Drainage
*   **Arterial Supply:** Branches of the facial artery (which grooves the posterior-superior aspect of the gland) and the submental artery.
*   **Venous Drainage:** Common facial vein and lingual vein, draining into the internal jugular vein.
*   **Lymphatic Drainage:** Drains primarily into the submandibular lymph nodes (located on the superficial surface of the gland), which subsequently drain into the jugulo-omohyoid deep cervical lymph nodes.

#### Histology & Embryology
*   **Histology:** It is a mixed seromucous gland but predominantly serous. The distinguishing feature under a microscope is the presence of mucous acini capped by crescent-shaped serous cells known as **Serous Demilunes of Giannuzzi**. Myoepithelial cells surround the acini to aid in the expulsion of secretions.
*   **Embryology:** Develops from endodermal epithelial buds in the floor of the mouth (primitive oral cavity) at approximately the 6th week of intrauterine life.

#### Clinical Anatomy
*   **Submandibular Calculi (Sialolithiasis):** The submandibular gland is highly susceptible to stone formation compared to other salivary glands. This is due to its mixed nature (the secretion is more viscous and mucin-rich) and the fact that its duct runs upwards against gravity.
*   **Surgical Excision:** When excising the gland for tumors or chronic stones, the skin incision must be made more than 4 cm below the angle of the mandible. This ensures the preservation of the **marginal mandibular branch of the facial nerve**, which loops downwards into the neck before supplying the lower lip muscles.
*   **Hemorrhage Risk:** During excision, the facial artery must be properly secured before division. If cut prematurely, it can retract upward through the stylomandibular ligament, leading to severe and difficult-to-control bleeding.
*   **Lingual Nerve Injury:** Because of the intimate hooking relationship between the lingual nerve and Wharton's duct, the nerve is at high risk of iatrogenic injury during the surgical removal of ductal stones.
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
