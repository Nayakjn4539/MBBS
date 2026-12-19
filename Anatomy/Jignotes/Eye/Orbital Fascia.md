---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1194
---
# Orbital Fascia

The connective tissue framework of the orbit plays a crucial role in supporting the eyeball, compartmentalizing orbital fat, and directing the smooth, coordinated movements of the eye. It is divided into several highly specialized components, primarily the **periorbita**, the **bulbar fascia**, and the **muscular fascial expansions**.

#### 1. Periorbita (Orbital Fascia Proper)
The Periorbita constitutes the periosteum of the bony orbit. 
*   **Attachment:** It is loosely attached to the underlying bone, allowing it to be easily stripped during surgical dissections. 
*   **Posterior Continuity:** At the apex of the orbit, it becomes continuous with the cranial **dura mater** and the dural sheath surrounding the optic nerve via the optic canal and superior orbital fissure.
*   **Anterior Continuity:** At the orbital margins, it is continuous with the periosteum covering the external surfaces of the facial bones.
*   **Inferior Orbital Fissure:** The gap across the inferior orbital fissure is bridged by a thickened band of connective tissue mixed with smooth muscle fibers, known as the **orbitalis muscle**.

**Extensions and Thickenings of the Periorbita:**
1.  **Orbital septum:** Flap-like membranous continuations that extend from the superior and inferior orbital margins into the upper and lower eyelids, respectively. It acts as a major barrier against the spread of superficial facial infections into the deep orbit.
2.  **Trochlear Pulley:** A process of the periorbita forms the fibrous pulley (trochlea) that anchors the tendon of the superior oblique muscle.
3.  **Lacrimal Fascia:** A fascial extension that bridges the lacrimal groove, enclosing the lacrimal sac.

#### 2. Fascial Sheath of the Eyeball (Tenon's Capsule)
The Tenon's capsule (fascia bulbi) is a thin, loose, membranous sheath that completely envelops the eyeball, forming a socket in which the globe rotates.
*   **Extent:** It extends from the optic nerve posteriorly to the corneoscleral junction (limbus) anteriorly.
*   **Fusions:** Posteriorly, it fuses firmly with the sclera and the sheath of the optic nerve. Anteriorly, it fuses with the sclera just behind the limbus.
*   **Episcleral Space:** The potential space between Tenon's capsule and the sclera is traversed by delicate bands of connective tissue, allowing the eyeball to move freely within this sheath.
*   **Perforations:** The capsule is pierced posteriorly by the ciliary vessels and nerves, and circumferentially by the tendons of the [[Extraocular muscles]].

*Clinical Application:* **Sub-Tenon's Anaesthesia**
Local anesthetic is commonly injected via a cannula into the episcleral space (between the fascia bulbi and the sclera) for various ophthalmic surgical procedures.

#### 3. Muscular Fascia and Check Ligaments
As the tendons of the extraocular muscles pierce Tenon's capsule, the capsule reflects backward over the muscles to form tubular sheaths known as **muscular fascia**. The sheaths of adjacent rectus muscles become confluent anteriorly, forming an interconnected fascial ring.

The muscular sheaths give off significant expansions that attach to the orbital walls, serving to check (limit) excessive actions of the extraocular muscles:
*   **Lateral Check Ligament:** An expansion from the sheath of the lateral rectus muscle. It attaches to the orbital tubercle (Whitnall's tubercle) on the zygomatic bone. Limits excessive adduction.
*   **Medial Check Ligament:** An expansion from the sheath of the medial rectus muscle. It attaches to the lacrimal bone. Limits excessive abduction.

#### 4. Suspensory Ligament of Lockwood
The Suspensory ligament of Lockwood is a thickened, hammock-like sling of connective tissue situated beneath the eyeball. 
*   **Formation:** It is formed by the blending of the fascial sheaths of the **inferior rectus** and **inferior oblique** muscles.
*   **Attachments:** It stretches horizontally across the orbit, blending medially and laterally with the medial and lateral check ligaments.
*   **Function:** It physically supports the globe from below. If the maxilla (orbital floor) is fractured (e.g., blow-out fracture), this ligament helps prevent the eye from completely dropping into the maxillary sinus.

#### 5. Orbital Fat
The spaces between the periorbita, extraocular muscles, and Tenon's capsule are filled with adipose tissue.
*   **Retrobulbar fat:** Located behind the eyeball, inside and outside the muscle cone. 
*   **Function:** Acts as a stabilizing cushion for the globe and facilitates frictionless movement of the eye and its muscles.

---

### Summary of Orbital Fascia Components

| Fascial Component | Anatomical Origin/Nature | Primary Function |
| :--- | :--- | :--- |
| **Periorbita** | Periosteum of the orbital cavity | Lines bone; continuous with cranial dura mater |
| **Orbital Septum** | Anterior extension of periorbita | Limits anterior boundary of orbit into the eyelids |
| **Tenon's Capsule** | Membranous envelope of the globe | Forms a smooth socket for frictionless ocular rotation |
| **Check Ligaments** | Expansions from medial/lateral recti | Prevent excessive abduction and adduction |
| **Lockwood's Ligament**| Blended inferior rectus/oblique sheaths | Acts as a supportive hammock for the eyeball |

> [!warning] Diagram Alert
> Sagittal and horizontal sections of the orbit demonstrating the continuity of the periorbita, Tenon's capsule enclosing the episcleral space, the check ligaments, and the suspensory ligament of Lockwood.

> **Mnemonic for Extensions of the Periorbita:**
> **S**ome **P**eople **L**ike fascia:
> **S**eptum (Orbital septum)
> **P**ulley (For superior oblique)
> **L**acrimal fascia 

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
