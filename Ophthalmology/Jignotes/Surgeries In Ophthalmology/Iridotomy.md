---
status: pending
tags: []
subject: Ophthalmology
topic: Surgeries In Ophthalmology
up: 265.3
Date: 2026-02-21
Time: 12:25
video link:
---

# Iridotomy
## Definition and Mechanism

**Iridotomy** is an ophthalmic procedure that involves incising a part of the [[iris]]. It is primarily performed using laser technology (Laser iridotomy) to re-establish the communication between the posterior chamber and the anterior chamber. By allowing the [[Ophthalmology/Jignotes/Anatomy And Physiology/Aqueous Humor|Aqueous Humor]] to bypass the pupil, it immediately relieves pupillary block and prevents the iris from bowing forward (iris bombé), thus allowing the peripheral iris to fall back from the trabecular meshwork and opening the iridocorneal angle.

## Indications

|Indication|Description & Rationale|
|---|---|
|**[[Primary Angle Closure Glaucoma]] (PACG)**|It is the definitive treatment of choice (TOC) for resolving acute attacks after initial medical management.|
|**Primary Angle Closure Suspect (PACS)**|Performed prophylactically in the asymptomatic fellow eye of a patient with PACG to prevent future attacks.|
|**Phacomorphic glaucoma**|Helps in breaking the acute angle-closure attack caused by an intumescent (swollen) cataractous lens pushing the iris forward.|
|**Pseudophakic glaucoma / Aphakic glaucoma**|Used to relieve secondary angle-closure caused by postoperative pupillary block (e.g., from posterior synechiae to the [[intraocular lens]] or vitreous face).|
|**Iris bombé**|A four-dot iridotomy is specifically indicated to relieve the forward bowing of the iris caused by complete annular synechiae (seclusio pupillae).|

## Types of Iridotomy

Iridotomy can be performed through two distinct methods:

1. **Laser iridotomy**: The preferred, non-invasive standard of care.
2. **Surgical iridotomy**: Performed only when laser facilities are unavailable or contraindicated.

## Procedure: Laser Peripheral Iridotomy (LPI)

[[Laser peripheral iridotomy]] is commonly performed using a Nd:YAG laser (1064 nm), which utilizes the principle of photodisruption to create a precise opening in the iris tissue.

### Pre-Operative Preparation

- Instillation of **[[Cholinergic Drugs|Pilocarpine]]** eye drops (e.g., 2% concentration) 30 minutes prior to the procedure.
- _Purpose:_ Constricts the pupil (miosis), which pulls the iris away from the trabecular meshwork and keeps the peripheral iris taut, making laser penetration easier.

### Surgical Technique

- **Site Selection:** An iris crypt is identified in the mid-peripheral iris.
- **Location:** The opening is strategically created between the **11 o'clock and 1 o'clock positions**.
- **Clinical Implication of Location:** Placing the hole superiorly ensures it is completely covered by the upper eyelid. This prevents multiple sets of light rays from entering the eye, effectively avoiding the highly bothersome complication of **monocular diplopia**.
- **Parameters:** A hole of at least **150 to 200 microns** in size is created using a laser power of **3 to 6 mJ**.

> [!warning] diagram alert: 
> Flowchart and cross-sectional illustration demonstrating the relief of relative pupillary block mechanism post-iridotomy, showing aqueous humor flowing directly from the posterior chamber to the anterior chamber through the iridotomy hole, bypassing the pupil and flattening the iris.

## Post-Operative Management

- **Immediate Medical Therapy:** Corticosteroids and antiglaucoma medications are prescribed for 5 to 7 days to prevent post-laser intraocular pressure spikes and control intraocular inflammation.
- **Follow-up:** The patient is evaluated 2 to 4 weeks post-procedure to:
    - Confirm the patency and adequate size of the iridotomy hole.
    - Perform gonioscopy to re-evaluate the angle structures.
    - Rule out chronically raised intraocular pressure (which may necessitate further surgical interventions like trabeculectomy if peripheral anterior synechiae persist).

## Clinical Implications & Complications

- **Transient intraocular pressure spike**: Often occurs due to pigment and debris release blocking the trabecular meshwork temporarily. Usually managed with prophylactic hypotensive drops like apraclonidine.
- **Monocular diplopia / Visual disturbances**: Occurs if the iridotomy hole is improperly placed and remains exposed within the [[palpebral fissure]].
- **[[Anterior uveitis]]**: Mild to moderate intraocular inflammation is expected and managed with Corticosteroids.
- **Closure of Iridotomy**: The hole may occasionally heal and close over time, especially in highly inflamed eyes, requiring a repeat procedure.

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
