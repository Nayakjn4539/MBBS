---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1084
---

# Corneal Ulcer

*Clinical Disclaimer: The provided reference materials only mention corneal ulcers and keratitis briefly as complications of systemic diseases (specifically Sjögren's syndrome and congenital syphilis). To provide a comprehensive, exam-ready response, the following notes heavily incorporate external medical pathology knowledge, which should be independently verified.*

### **Corneal Ulcer (Ulcerative Keratitis)**

A **corneal ulcer** is an inflammatory, and often infective, condition of the cornea involving the disruption and loss of the **corneal epithelium** with the extension of inflammation and necrosis into the underlying **corneal stroma**. 

### **Aetiology**
Corneal ulcers are broadly categorized into infectious and non-infectious causes.

| Category | Causative Agents / Conditions | Key Pathological Associations |
| :--- | :--- | :--- |
| **Bacterial** | *Staphylococcus aureus*, *Streptococcus pneumoniae*, *Pseudomonas aeruginosa* | *Pseudomonas* is highly associated with contact lens wearers and produces rapid **liquefactive necrosis**. |
| **Viral** | **[[Herpes Simplex Virus]]** (HSV), Varicella-Zoster Virus | HSV classically presents as a **dendritic ulcer** with terminal bulbs. |
| **Fungal** | *Aspergillus*, *Fusarium*, *Candida* | Often preceded by trauma with vegetative/agricultural matter. |
| **Parasitic** | *Acanthamoeba* species | Associated with contaminated contact lens solutions; causes severe pain and **ring infiltrates**. |
| **Systemic/Autoimmune** | **[[Sjögren Syndrome]]**, Rheumatoid Arthritis | Severe dry eyes (**keratoconjunctivitis sicca**) predispose the eye to infections and subsequent corneal ulceration. |
| **Neurotrophic** | Damage to **[[Trigeminal Nerve]]** (CN V1) | Loss of corneal sensation leads to undetected microtrauma and impaired healing. |

### **Systemic Conditions Associated with Corneal Pathology (Source-Derived)**
*   **Sjögren Syndrome**: This autoimmune disorder causes destruction of the lacrimal glands, leading to profoundly decreased tear production. Patients present with eye discomfort, blurred vision, burning, and itching. The resulting dryness damages the epithelial barrier, predisposing the patient to severe infections and the development of an **ulcer of the cornea** and conjunctivae.
*   **[[Congenital Syphilis]]**: Poses a risk to the eye via **[[Keratitis#Hutchinson's Triad|Hutchinson's triad]]**. This classic triad includes **[[interstitial keratitis]]** (a deep, non-ulcerating inflammation of the corneal stroma that can cause scarring and blindness), alongside notched teeth and eighth-nerve deafness.

### **Pathogenesis**
The sequence of events leading to a fully developed corneal ulcer involves:
1.  **Epithelial Defect:** Trauma, severe dryness, or contact lens friction breaches the protective **corneal epithelium**.
2.  **Microbial Invasion:** Pathogens enter the underlying stroma and replicate.
3.  **Toxin Release & Immune Response:** Microbes release proteolytic enzymes and exotoxins. The host immune system mounts an acute inflammatory response, recruiting **polymorphonuclear neutrophils** (PMNs) from the limbal blood vessels.
4.  **Stromal Necrosis:** Proteases and collagenases from both the pathogens and the dying neutrophils lead to rapid **stromal melting** and necrosis.

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of corneal ulceration from initial epithelial injury, microbial invasion, immune cell infiltration, to stromal necrosis and hypopyon formation

### **Morphological Features**

**Gross/Clinical Appearance:**
*   **Epithelial Defect:** A circumscribed or irregular area of epithelial loss, which stains brilliant green with **fluorescein dye**.
*   **Stromal Infiltrate:** A greyish-white, opaque lesion in the cornea representing focal tissue necrosis and leukocyte infiltration.
*   **Ciliary Injection:** Circumcorneal congestion (red eye) due to engorged deeper limbal vessels.
*   **Hypopyon:** Accumulation of sterile pus (leukocytes and fibrinous exudate) settling in the dependent portion of the **anterior chamber**.

**Microscopic Features:**
*   The edges of the ulcer show abruptly terminating, swollen, and sometimes necrotic epithelial cells.
*   The underlying **Bowman's layer** is frequently destroyed.
*   The **corneal stroma** shows intense infiltration by **polymorphonuclear neutrophils**, edema, and disorganized, necrotic collagen lamellae.
*   In deeper ulcers, the inflammation may reach **Descemet's membrane**, which is highly resistant to proteolysis but may bulge forward if the stroma is completely destroyed.

### **Complications**

| Complication | Pathological Description |
| :--- | :--- |
| **Descemetocele** | Herniation of the elastic **Descemet's membrane** through the necrotic stroma; imminent risk of rupture. |
| **Corneal Perforation** | Complete breach of the cornea leading to prolapse of the iris and loss of anterior chamber depth. |
| **Anterior Synechiae** | Adhesions formed between the iris and the posterior surface of the cornea. |
| **Secondary Glaucoma** | Fibrinous exudate blocks the **trabecular meshwork**, increasing intraocular pressure. |
| **Endophthalmitis** | Purulent inflammation extending into the intraocular cavities (vitreous and aqueous humors). |
| **Corneal Opacity** | Healing by fibrosis (scarring), leading to a **corneal leukoma** or macula and permanent visual impairment. |

### **Clinical Manifestations & Mnemonic**
Patients typically present with agonizing pain, reflex tearing, and vision loss. 

*Mnemonic to remember the clinical features and risks:* **"ULCER"**
*   **U**nrelenting pain and photophobia
*   **L**acrimation (excessive tearing)
*   **C**orneal opacity / Contact lens history
*   **E**xudate in anterior chamber (**Hypopyon**)
*   **R**edness (**ciliary injection**)

### **Diagnostic Investigations**
*   **Slit Lamp Biomicroscopy:** To evaluate the depth of the ulcer, exact size, and presence of anterior chamber reaction.
*   **Fluorescein Staining:** Highlights the area of active epithelial denudation.
*   **Corneal Scraping:** Material is collected from the base and edges of the ulcer for **Gram stain**, **[[KOH mount]]** (for fungal elements), and culture/sensitivity to guide targeted antimicrobial therapy.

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
