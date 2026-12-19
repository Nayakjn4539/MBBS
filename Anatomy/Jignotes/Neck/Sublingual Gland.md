---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1113
---
# Sublingual Gland

**Gross Anatomy**
The sublingual gland is the smallest of the three major pairs of salivary glands. It is an almond-shaped, predominantly mucous-secreting gland that weighs approximately 3 to 4 grams. 

**Location**
It is situated in the floor of the mouth, lying beneath the oral mucosa and above the [[mylohyoid muscle]]. It rests in the sublingual fossa of the mandible.

**Relations**
*   **Superiorly:** Mucous membrane of the floor of the mouth, raising it to form the **sublingual fold**.
*   **Inferiorly:** The mylohyoid muscle.
*   **Laterally:** The sublingual fossa on the inner surface of the mandible.
*   **Medially:** Genioglossus muscle, separated from the gland by the [[lingual nerve]] and the submandibular duct (Wharton's duct).
*   **Anteriorly:** Meets the contralateral sublingual gland at the midline.
*   **Posteriorly:** Comes in contact with the deep part of the submandibular salivary gland.

> [!warning] Diagram Alert
> coronal section of the floor of the mouth showing the relations of the sublingual gland and submandibular duct

**Duct System**
Unlike the parotid and submandibular glands which have a single main duct, the sublingual gland possesses multiple small ducts:
1.  **Ducts of Rivinus:** Consists of 8 to 20 small ducts that open directly onto the summit of the sublingual fold in the floor of the mouth.
2.  **Bartholin's Duct:** Occasionally, a few anterior ducts may fuse to form a larger major sublingual duct, which opens into or alongside the submandibular duct.

---

### Blood and Lymphatic Supply

| System | Anatomical Structures |
| :--- | :--- |
| **Arterial Supply** | Sublingual branch of the lingual artery and the submental branch of the facial artery. |
| **Venous Drainage** | Drains into the corresponding sublingual and submental veins, which empty into the facial and internal jugular veins. |
| **Lymphatic Drainage** | Lymph drains primarily into the **submental lymph nodes**, with subsequent drainage into the deep cervical lymph nodes. |

---

### Nerve Supply

The gland receives autonomic innervation which regulates its secretory activity.

**1. Parasympathetic (Secretomotor) Pathway**
This stimulates thick, mucoid salivary secretion.
*   **Origin:** [[superior salivatory nucleus]] in the pons.
*   **Pre-ganglionic Fibers:** Travel via the facial nerve (CN VII) $\rightarrow$ chorda tympani nerve $\rightarrow$ joins the lingual nerve in the infratemporal fossa.
*   **Relay:** [[submandibular ganglion]] (suspended from the lingual nerve).
*   **Post-ganglionic Fibers:** Proceed directly from the ganglion to supply the sublingual gland.

**2. Sympathetic Pathway**
This provides vasomotor supply (constricts blood vessels, reducing secretion).
*   Post-ganglionic sympathetic fibers arise from the **superior cervical ganglion**.
*   Fibers travel as a plexus surrounding the facial and lingual arteries to reach the gland.

**3. Sensory Pathway**
*   General sensation is carried by the branches of the lingual nerve.

*Mnemonic for the Parasympathetic Secretomotor Pathway:*
**"Super Fast Chewing Leads to Saliva"**
**S**uperior salivatory nucleus $\rightarrow$ **F**acial nerve $\rightarrow$ **C**horda tympani $\rightarrow$ **L**ingual nerve $\rightarrow$ **S**ubmandibular ganglion.

---

### Histology (Microscopic Anatomy)

*   **Capsule:** The sublingual gland is **not enclosed** in a well-defined true connective tissue capsule (unlike the parotid and submandibular glands).
*   **Acini:** It is a **predominantly mucous gland**. The mucous acini are tubular in shape rather than purely acinar. They have flattened, basally compressed nuclei.
*   **Serous Demilunes:** A few serous cells are present, which form crescent-shaped caps over the mucous acini known as *Demilunes of Giannuzzi*.
*   **Ducts:** The intralobular duct system is poorly developed. **Intercalated ducts are absent** (or extremely rare) and **striated ducts are very few**. Interlobular and lobar excretory ducts are present.

### Embryology / Development
The sublingual glands develop during the 8th week of intrauterine life. They arise from multiple endodermal epithelial buds in the sulcus surrounding the sublingual folds on the floor of the mouth, lateral to the developing submandibular gland. These buds branch and canalize to form the acini and multiple ducts.

---

### Clinical Anatomy

*   **Ranula:** A Ranula is a cystic, bluish, translucent swelling in the floor of the mouth beneath the tongue. It represents a mucocele (mucous retention cyst) typically arising from the sublingual gland due to trauma or blockage of the ducts of Rivinus. It resembles the underbelly of a frog (Latin *Rana* = frog).
*   **Sublingual Medication Administration:** The oral mucosa on the undersurface of the tongue is highly vascular and extremely thin. Emergency pharmaceuticals, such as **Sorbitrate (Nitroglycerin)** for *Angina Pectoris*, are placed under the tongue. They are rapidly absorbed directly into the systemic circulation (via deep lingual veins), bypassing the portal circulation and avoiding first-pass liver metabolism.
*   **Sialolithiasis (Salivary Stones):** While stones are very common in the submandibular gland, they are extremely rare in the sublingual gland due to its multiple short ducts directly emptying into the mouth. 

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
