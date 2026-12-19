---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 92
---

# Surgical Procedures in Eye surgeries

### Surgical Procedures in Eye Surgery

#### **1. Eyelid Procedures**

**A. Incision and Curettage for Meibomian Cyst (Chalazion)**
*   **Indication:** Persistent meibomian cyst (a chronic granulomatous infammation of a meibomian gland) that fails to resolve with conservative measures like hot compresses.
*   **Procedure:**
    *   The cyst is approached from the **conjunctival surface** (inner eyelid) to avoid visible scarring.
    *   An incision is made into the tarsal plate.
    *   The contents are removed using a curette.
    *   **Note:** If a "chalazion" recurs or bleeds, malignancy (e.g., sebaceous carcinoma) must be ruled out via biopsy.

**B. Excision of Eyelid Tumours (e.g., Basal Cell Carcinoma)**
*   **Pathology:** [[Basal cell carcinoma]] (Rodent ulcer) is the most common malignant eyelid tumour, frequently affecting the lower lid.
*   **Procedure:**
    *   **Standard Excision:** Removal of the lesion with a safe margin of healthy tissue. Histological confirmation of complete excision is mandatory.
    *   **Mohs' micrographic surgery:** A specialized technique often used for extensive or recurrent lesions. It involves layer-by-layer excision with immediate microscopic examination of margins to ensure complete removal while preserving maximum healthy tissue.
    *   **Reconstruction:** Depending on the defect size, closure may require direct suturing, skin grafts, or local flaps.

---

#### **2. Globe Removal Procedures**

These procedures are distinct based on the extent of tissue removed.

| Feature | [[Enucleation]] | [[Evisceration]] | Exenteration |
| :--- | :--- | :--- | :--- |
| **Definition** | Removal of the **entire eyeball** (globe), leaving extraocular muscles and orbital soft tissue intact. | Removal of **intraocular contents** only, leaving the [[Sclera]] and extraocular muscles attached. | Removal of the **eyeball**, **eyelids**, and all **orbital soft tissues** (sometimes involving bony orbit). |
| **Indications** | 1. Blind, painful eye<br>2. Intraocular neoplasm (e.g., [[malignant melanoma]], [[retinoblastoma]])<br>3. Blind, cosmetically poor eye | Endophthalmitis (preferred to reduce risk of meningitis via optic nerve sheath spread). | Extensive malignant tumours invading the orbit (e.g., maxillary carcinoma, lacrimal gland tumour). |
| **Cosmesis** | Good (with orbital implant). | Better motility of prosthesis (muscles remain attached to sclera). | Poor (requires significant reconstruction or prosthesis). |

**A. Technique: Enucleation of the Eyeball**
1.  **Exposure:** A speculum is introduced to separate the eyelids.
2.  **Conjunctival Incision:** The conjunctiva is divided completely around the circumference, as close to the cornea as possible.
3.  **Muscle Division:** Tenon's capsule is entered. Each of the four rectus muscles and two oblique muscles are hooked using a strabismus hook and divided close to the sclera.
4.  **Optic Nerve Division:** The speculum is pressed backwards to proptose the globe. Blunt, curved scissors are passed behind the globe (medial side) to sever the [[optic nerve]].
5.  **Removal:** The eyeball is drawn forward, and any remaining tissue attachments are divided.
6.  **Haemostasis:** Hot water packs/swabs are pressed into the orbit to control bleeding.
7.  **Implant & Closure:** An orbital implant may be inserted, and muscles sutured to it to improve motility of the artificial eye. The Tenon's capsule and conjunctiva are closed in layers.

**B. Technique: Evisceration of the Eyeball**
1.  **Incision:** The sclera is transfixed with a pointed knife just behind the **corneosclerotic junction** (limbus).
2.  **Cornea Removal:** The incision is completed circumferentially to remove the entire [[cornea]].
3.  **Content Removal:** The contents of the globe are removed using a **curette** or scoop. Special care is taken to remove the entire [[uveal tract]] (iris, ciliary body, choroid) to prevent sympathetic ophthalmia.
4.  **Inspection:** The interior scleral shell must appear perfectly white.
5.  **Closure:** An acrylic or hydroxyapatite ball implant may be placed within the scleral shell, and the sclera/conjunctiva are closed over it.

> [!warning] Diagram Alert
> step-by-step illustration comparing Enucleation (cutting optic nerve/muscles) vs Evisceration (scooping contents)

---

#### **3. Glaucoma and Lens Procedures**

**A. Laser Iridotomy**
*   **Indication:** Acute angle-closure glaucoma.
*   **Technique:** A Nd:YAG laser (Neodymium-doped Yttrium Aluminium Garnet) is used to create a small hole in the peripheral [[iris]].
*   **Mechanism:** This equalizes pressure between the posterior and anterior chambers, allowing the iris to fall back and opening the drainage angle. It is often performed prophylactically on the fellow eye.

**B. Trabeculectomy**
*   **Indication:** Glaucoma uncontrolled by medical therapy.
*   **Technique:** A surgical fistula is created between the anterior chamber and the subconjunctival space to allow aqueous humour to drain, lowering intraocular pressure.

**C. Nd:YAG Laser Capsulotomy**
*   **Indication:** **Posterior capsule opacification** (PCO), a common complication (5–10%) occurring after cataract surgery.
*   **Technique:** The laser is used to photodisrupt (cut) the opaque posterior capsule behind the intraocular lens implant, restoring clear vision.

---

#### **4. Orbital Decompression**
*   **Indication:** Severe thyroid eye disease (Graves' ophthalmopathy) causing optic nerve compression or severe exposure keratopathy due to exophthalmos.
*   **Procedure:** Removal of bony walls of the orbit (floor, medial wall, or lateral wall) to allow the swollen orbital fat and muscles to expand outwards, reducing pressure on the globe and optic nerve.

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
