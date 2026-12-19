---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1184
---
# Auricle

### Gross Anatomy and Location
The auricle, or pinna, is the superficial projecting part of the external ear that helps in catching sound waves, a characteristic functional feature of mammals. It is situated at the level of the eyebrow superiorly and the nostrils inferiorly, being positioned nearer to the occiput than to the face. 

The bulk of the auricle is constructed from a single crumpled plate of [[elastic cartilage]], which is lined on both sides by tightly adherent thin skin. The lowest portion of the auricle, known as the lobule, is entirely devoid of cartilage and consists solely of fibrofatty tissue covered by skin. 

### Surface Features
The lateral surface of the auricle presents several distinct depressions and elevations. The cranial (medial) surface presents elevations corresponding to the depressions on the lateral surface, such as the eminentia conchae and eminentia fossae triangularis.

| Structure | Anatomical Description |
| :--- | :--- |
| **Helix** | The prominent outer rolled margin of the auricle. |
| **Antihelix** | A Y-shaped elevation situated anterior to the helix, surrounded by it except inferiorly. |
| **Triangular Fossa** | A depression enclosed by the upper forked end (crura) of the antihelix. |
| **Scaphoid Fossa** | A narrow depression separating the antihelix from the helix posterosuperiorly. |
| **Concha** | A large, deep central depression that leads directly into the external acoustic meatus. |
| **Cymba Conchae** | The anteroinferior extension of the concha, separated by the crus of the helix. |
| **Tragus** | A small curved cartilaginous flap bounding the concha anteriorly, projecting posteriorly to partly overlap the meatal orifice. |
| **Antitragus** | A small tubercle located on the inferior margin, opposite the tragus. |
| **Intertragic Notch** | A deep incisure (notch) separating the tragus and the antitragus. |

> [!warning] Diagram Alert
> Illustration of the lateral surface of the auricle detailing the helix antihelix tragus antitragus and concha

### Histology
*   The structural core is composed of highly flexible elastic cartilage that prevents calcification with aging and allows the ear to regain its shape quickly after being deformed.
*   The overlying skin is rich in cutaneous appendages, containing numerous hair follicles, sweat glands, and sebaceous glands.

### Musculature
The auricle possesses both extrinsic and intrinsic muscles, though they are largely rudimentary in humans.
*   **Intrinsic Muscles:** These include the Helicis major (a vertical band on the anterior margin of the helix), Helicis minor (covering the crus of the helix), Tragicus (a vertical band on the lateral aspect of the tragus), Antitragicus (passing from the antitragus to the tail of the helix), Transversus auriculae (located on the cranial aspect), and Obliquus auriculae.

### Neurovascular Supply and Lymphatics

#### Blood Supply
*   **Arterial Supply:** Primarily provided by the posterior auricular and superficial temporal arteries. The posterior auricular artery gives off radial branches along the posterior side and sends 2-4 perforating branches through the cartilage to supply the anterior surface.
*   **Venous Drainage:** Corresponds to the arterial supply, draining mainly into the superficial temporal and posterior auricular veins.

#### Nerve Supply
Sensory innervation is topographically divided across the lateral and medial surfaces:
*   **Lower One-Third (both surfaces):** Supplied by the great auricular nerve (C2, C3).
*   **Upper Two-Thirds (Lateral Surface):** Supplied by the auriculotemporal nerve.
*   **Upper Two-Thirds (Medial/Cranial Surface):** Supplied by the lesser occipital nerve.
*   **Concha and Meatus:** Supplied by the auricular branch of the vagus (Arnold's nerve).

> **Mnemonic for the Sensory Nerve Supply of the Auricle:**
> Remember **"GALA"** night for the ear!
> **G**reat auricular nerve
> **A**uriculotemporal nerve
> **L**esser occipital nerve
> **A**uricular branch of the vagus

#### Lymphatic Drainage
Lymphatic vessels from the auricle drain into the preauricular (parotid) nodes anteriorly, the postauricular (mastoid) nodes posteriorly, and the upper deep cervical lymph nodes.

### Embryology
*   The auricle develops from six mesodermal thickenings, known as the tubercles or hillocks of His.
*   These hillocks appear on the first (mandibular) and second (hyoid) pharyngeal arches and fuse around the opening of the dorsal part of the first ectodermal cleft to form the definitive pinna.

### Clinical Anatomy and Anomalies
*   **Cauliflower Ear:** Direct trauma can cause bleeding within the auricle between the perichondrium and the auricular cartilage; if left untreated, the compromised blood supply leads to fibrosis and a deformed "cauliflower ear," frequently seen in wrestlers and boxers.
*   **Anotia & Microtia:** Complete absence (anotia) or diminutive size (microtia) of the ear results from developmental disturbances between the 6th and 8th embryonic weeks.
*   **Pre-auricular Sinus:** This anomaly results from the failure of fusion between the first and second branchial arches, presenting as pits or complex branching sinuses anterior to the ear that may require surgical excision.
*   **Darwin's Tubercle:** A slight congenital cartilaginous projection on the posteriosuperior aspect of the helix.
*   **Stahl's Deformity (Lop Ear):** A congenital anomaly characterized by a flattened helix and a duplicated upper crus of the antihelix.
*   **Clinical Utility of the Lobule:** The fleshy lobule is commonly used to extract small pieces of skin for the demonstration of lepra bacilli when diagnosing leprosy. 
*   **Genetics:** The presence of coarse hair on the pinna in males is a classic example of Y-linked inheritance.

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
