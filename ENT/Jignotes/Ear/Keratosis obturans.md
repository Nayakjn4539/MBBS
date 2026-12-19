---
status: pending
tags: []
subject: ENT
topic: Ear
up: 2.2
Date: 2026-07-19
Time: 23:44
video link:
---
# Keratosis Obturans

**Keratosis obturans (KO)** is an external auditory canal cholesteatoma characterized by the accumulation of a firm, organized mass of desquamated keratinized squamous epithelium, cerumen (wax), and cholesterol within the external auditory canal (EAC). The desquamated epithelium collects in a dense, **"onion skin" pattern**. Because the resulting mass clinically simulates a cholesteatoma, it is occasionally referred to as a **canal wall cholesteatoma**.

## Etiopathogenesis
- **Epithelial Migration Defect:** The primary underlying etiology is a chronic abnormality or failure in the normal outward migration of squamous epithelial cells from the tympanic membrane and the adjacent canal wall.
- **Impaction and Pressure Effects:** The retained desquamated keratin forms a tightly adherent matrix or plug. The continuous buildup exerts direct, expansile pressure against the bony EAC.
- **Bony Changes:** This chronic pressure effect leads to the **erosion, widening, and ballooning** of the deep bony meatus (the inner two-thirds of the canal).
- **Inflammatory Changes:** The condition may be associated with hyperemia of the canal skin, local irritability of the epidermis, osteitis, and the formation of granulation tissue in the deep bony canal.

## Clinical Features
- **Demographics:** It typically affects children and young adults (often aged 5–20 years).
- **Laterality:** The condition is ==**typically bilateral**.== #dams
- **Symptoms:**
    - **Otalgia:** Pain is usually **acute and severe**, often out of proportion to the clinical appearance.
    - **Hearing Loss:** Conductive hearing loss (CHL) is consistently present due to the complete occlusion of the EAC lumen.
    - **Other Otologic Symptoms:** Tinnitus and a blocked sensation in the ear are frequent.
    - **Discharge:** Otorrhea is generally rare unless complicated by a secondary otitis externa.
- **Signs on Examination:**
    - Otoscopy reveals a large, firm, **pearly white keratin plug** filling the deep meatus.
    - In some cases, the mass may appear blackish or be entirely obscured by overlying granulation tissue.
    - The **tympanic membrane** is typically intact and clinically uninvolved.
    - Upon successful removal of the mass, the bony meatus is notably widened and dilated.
- **Associations:** KO is occasionally associated with systemic respiratory conditions such as **bronchiectasis** and **chronic sinusitis** in young adults.
- **Complications:** Rarely, the expanding mass and pressure can lead to a lower motor neuron (LMN) facial nerve palsy. It may also trigger an aggressive secondary otitis externa.

## Differential Diagnosis
Keratosis obturans must be carefully differentiated from **Primary Cholesteatoma of the External Auditory Canal (EACC)**. While KO is a functional epithelial migration disorder causing generalized canal expansion, EACC involves actual squamous invasion into a localized area of bone erosion accompanied by periosteitis.

|Feature|Keratosis Obturans (KO)|External Auditory Canal Cholesteatoma (EACC)|
|:--|:--|:--|
|**Laterality**|Typically bilateral|Usually unilateral|
|**Pain**|Acute and severe|Dull ache and chronic|
|**Hearing**|Conductive hearing loss present|Usually normal|
|**Otorrhea**|Rare|Common|
|**Ear Canal Skin**|Intact|Ulcerated with underlying osteonecrosis|
|**Underlying Pathology**|Epithelial migration disorder|Localized periosteitis|
## Treatment and Management
The primary goal of treatment is the complete clearance of the keratin plug and the prevention of future accumulations.
- **Mechanical Removal:** Local debridement of the mass is the mainstay of treatment. Because the mass is deeply lodged, closely attached to the meatal wall, and its removal is exquisitely painful, **general anesthesia** is often necessary for adequate clearance.
- **Topical Agents:**
    - **Waxolytic Agents:** The use of softening drops like **2% sodium bicarbonate solution** helps soften the impacted mass prior to extraction, facilitating easier removal.
    - **Keratolytic Agents:** Following removal, drops such as **2% salicylic acid in alcohol** or **acetic acid** can be used periodically as a keratolytic agent to help prevent recurrences by continuously removing superficial epidermal layers and fungal mycelia if present.
- **Treatment of Complications:** Any secondary bacterial infection (otitis externa) must be treated aggressively with appropriate topical antibiotics and steroid ear drops. Granulation tissue, if present, may require chemical cauterization.
- **Long-Term Follow-Up:** Because the underlying epithelial migratory defect is a chronic condition, patients require routine, periodic examinations and frequent aural toilet (microsuction or syringing) by an otologist to remove any reaccumulating debris before true impaction occurs.
---
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
