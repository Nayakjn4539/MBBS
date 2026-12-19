---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1091
---
# Fascia Colli

### Fascia Colli (Deep cervical fascia)

The fascia colli is the deep fascia of the neck. It lies deep to the platysma and forms a continuous fascial sleeve that wraps around the structures of the neck, compartmentalizing them into distinct spaces and planes.

#### Layers of the Deep Cervical Fascia
The fascia colli is condensed into the following specific layers:
1. **Investing layer**
2. **Pretracheal fascia**
3. **Prevertebral fascia**
4. **Carotid sheath**
5. **Buccopharyngeal fascia**
6. **Pharyngobasilar fascia**

---

### The Investing Layer of Deep Cervical Fascia

The investing layer is the outermost layer of the deep cervical fascia. It surrounds the entire neck like a collar and forms the fascial roof for both the anterior and posterior triangles of the neck.

#### Tracing the Fascia: Vertical Extent (Superior and Inferior Attachments)
The fascia spreads vertically and anchors to the major bony landmarks of the skull base and the pectoral girdle. 

| Boundary | Attachments and Fascial Tracing |
| :--- | :--- |
| **Superiorly** | External occipital protuberance, superior nuchal line, mastoid process, styloid process, external acoustic meatus, tympanic plate, and the base of the mandible. |
| **Superior Splittings** | **1. Parotid Region:** Between the angle of the mandible and the mastoid process, it splits to enclose the [[Parotid gland]]. The superficial lamina is dense and attaches to the zygomatic arch (parotidomasseteric fascia). The deep lamina is thin, attaches to the styloid process and tympanic plate, and thickens to form the stylomandibular ligament.<br>**2. Submandibular Region:** At the base of the mandible, it splits to enclose the submandibular gland. The superficial lamina attaches to the lower border of the mandible; the deep lamina attaches to the mylohyoid line. |
| **Inferiorly** | Spine of the scapula, acromion process, clavicle, and the manubrium of the sternum. |
| **Inferior Splittings** | **1. Sternal Region:** Above the manubrium, it splits into superficial and deep layers to enclose the Suprasternal space (Space of Burns).<br>**2. Clavicular Region:** Above the middle third of the clavicle, it splits to enclose the supraclavicular space. |

#### Tracing the Fascia: Horizontal Extent (Anterior and Posterior Attachments)
Tracing the fascia anteroposteriorly reveals how it completely encircles the neck.

| Boundary | Attachments and Fascial Tracing |
| :--- | :--- |
| **Posteriorly** | Ligamentum nuchae and the spine of the 7th cervical vertebra (C7). |
| **Anteriorly** | Symphysis menti and the hyoid bone. Both above and below the hyoid bone, the fascia is continuous across the midline with the fascia of the opposite side. |

---

### Modifications of the Investing Layer
**Mnemonic: The "Rule of 2"**
To easily remember the major features and modifications of the investing layer of the deep cervical fascia, use the **Rule of 2**:

| Feature | Structures Involved |
| :--- | :--- |
| **Encloses 2 muscles** | Trapezius, Sternocleidomastoid muscle |
| **Encloses 2 glands** | Parotid gland, Submandibular gland |
| **Encloses 2 spaces** | Suprasternal space, Supraclavicular space |
| **Forms 2 pulleys** | For the intermediate tendon of the digastric muscle, For the intermediate tendon of the omohyoid muscle |
| **Forms 2 ligaments** | Stylomandibular ligament, Sphenomandibular ligament |

---

### Fascial Spaces Enclosed by the Investing Layer

**1. Suprasternal Space (Space of Burns)**
Formed where the investing layer splits into two laminae just above the manubrium. 
*   **Contents:** 
    *   Sternal heads of the right and left sternocleidomastoid muscles
    *   Jugular venous arch
    *   A lymph node
    *   Interclavicular ligament

**2. Supraclavicular Space**
Formed where the investing layer splits into two laminae above the clavicle.
*   **Contents:** 
    *   Terminal part of the external jugular vein
    *   Supraclavicular nerves
    *   Cutaneous vessels and lymphatic vessels

> [!warning] Diagram Alert
> sagittal and transverse sections of the neck showing the layers of the deep cervical fascia and the enclosed spaces

---

### Clinical Anatomy

*   **Parotid Swellings:** Viral infections (like mumps) or bacterial parotid abscesses are extremely painful. This is due to the unyielding nature of the thick superficial lamina of the investing fascia (parotid fascia) which stretches tightly over the swelling.
*   **Submandibular Gland Excision:** During excision of the submandibular gland, the external carotid artery must be secured before division. If not, it may retract through the stylomandibular ligament (formed by the deep lamina of the investing fascia) and cause massive, difficult-to-control bleeding.
*   **Air Embolism:** The external jugular vein pierces the fascial roof of the supraclavicular space. The investing fascia is firmly adherent to the venous wall at this piercing point. If the vein is lacerated here, the fascial attachments prevent the vein from retracting and collapsing. The negative intrathoracic pressure can suck air into the open vein, leading to a potentially fatal air embolism. 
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
