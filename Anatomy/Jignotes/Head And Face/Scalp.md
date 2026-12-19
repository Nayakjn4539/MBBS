---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1073
---
# Scalp

### Extent of the Scalp
The scalp comprises the soft tissues covering the cranial vault. Its boundaries are well defined:
*   **Anteriorly:** Supraorbital margins and superciliary arches.
*   **Posteriorly:** External occipital protuberance and superior nuchal lines.
*   **Laterally:** Superior temporal lines.

### Layers of the Scalp
The structure of the scalp is classically remembered by the mnemonic **SCALP**, which denotes its five distinct layers from superficial to deep. The first three layers are tightly bound together and move as a single unit, forming the "scalp proper" or the surgical layer.

1. **S**kin
    *   The skin is thick, hairy, and highly vascular.
    *   It contains numerous sweat glands and sebaceous glands, making it the most common site in the body for forming sebaceous cysts.
2. **C**onnective Tissue (Superficial Fascia)
    *   This is a dense, fibrous, and highly vascular layer containing numerous blood vessels and nerves.
    *   The fibrous septa firmly bind the skin to the underlying aponeurosis. 
    *   *Clinical Correlation:* The walls of the blood vessels are tightly adherent to the fibrous stroma. If cut, the blood vessels are unable to retract, leading to profuse bleeding even from small wounds.
3. **A**poneurotic Layer (Galea Aponeurotica)
    *   This is the epicranial aponeurosis, a tough fibrous sheet that connects the two muscular bellies of the occipitofrontalis muscle.
    *   The frontal belly has no bony origin and inserts directly into the skin of the forehead, whereas the occipital belly is attached to the highest and superior nuchal lines.
4. **L**oose Areolar Tissue
    *   This layer forms the subaponeurotic space and separates the top three layers from the underlying pericranium.
    *   It is known as the danger area of scalp because it contains valveless [[emissary veins]] that connect the superficial veins of the scalp to the intracranial dural venous sinuses. 
    *   *Clinical Correlation:* Infections can easily spread through this layer to the brain. Furthermore, because the frontal belly of the occipitofrontalis lacks a bony attachment, blood or pus collecting in this layer can easily gravitate anteriorly into the eyelids, presenting as a "black eye".
5. **P**ericranium
    *   This is the periosteum covering the outer surface of the skull bones.
    *   It is loosely attached to the surface of the bones but firmly adherent at the suture lines, where it binds with the endocranium via sutural ligaments.

> [!warning] Diagram Alert
> Layers of the Scalp and its neurovascular supply

### Arterial Supply
The scalp has a rich blood supply derived from both the internal carotid artery (ICA) and external carotid artery (ECA) systems, which freely anastomose over the temple region. Because of this rich vascularity, avulsed portions of the scalp usually heal very well if replaced and stitched.

*   **In front of the auricle:**
    1.  **Supratrochlear artery:** Branch of the ophthalmic artery (ICA).
    2.  **Supraorbital artery:** Branch of the ophthalmic artery (ICA).
    3.  **Superficial temporal artery:** Terminal branch of the ECA.
*   **Behind the auricle:**
    4.  **Posterior auricular artery:** Branch of the ECA.
    5.  **Occipital artery:** Branch of the ECA (tortuous in its course).

### Venous Drainage
The veins of the scalp accompany the arteries and have similar names.
*   The **supratrochlear** and **supraorbital veins** unite at the medial angle of the eye to form the angular vein, which continues as the facial vein.
*   The **superficial temporal vein** descends in front of the tragus, enters the parotid gland, and joins the maxillary vein to form the retromandibular vein.
*   The **posterior auricular vein** joins the posterior division of the retromandibular vein to form the external jugular vein.
*   The scalp veins communicate with the dural venous sinuses via emissary veins, allowing blood to flow in either direction depending on intracranial pressure.

### Lymphatic Drainage
The lymphatic drainage of the scalp follows its blood supply:
*   **Anterior part:** Drains into the pre-auricular (parotid) lymph nodes.
*   **Posterior part:** Drains into the posterior auricular (mastoid) and occipital lymph nodes.

### Nerve Supply
The scalp and superficial temporal region are supplied by 10 nerves on each side: 8 sensory and 2 motor. They are divided based on their relation to the auricle.

| Nerve Location | Sensory Nerves (4 per side) | Motor Nerves (1 per side) |
| :--- | :--- | :--- |
| **In front of the auricle** | 1. Supratrochlear nerve (Ophthalmic division of Trigeminal, V1)<br>2. Supraorbital nerve (Ophthalmic division of Trigeminal, V1)<br>3. Zygomaticotemporal nerve (Maxillary division of Trigeminal, V2)<br>4. Auriculotemporal nerve (Mandibular division of Trigeminal, V3) | 1. Temporal branch of the Facial nerve (VII) |
| **Behind the auricle** | 1. Great auricular nerve (anterior division, C2, C3)<br>2. Lesser occipital nerve (C2)<br>3. Greater occipital nerve (C2)<br>4. Third occipital nerve (C3) | 1. Posterior auricular branch of the Facial nerve (VII) |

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
