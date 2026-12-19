---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 851
---

# Plantar Arterial Arch

The plantar arterial arch is the primary vascular anastomotic network deep within the sole of the foot, ensuring continuous blood supply to the foot and digits during weight-bearing and locomotion. 

#### Formation and Extent
*   **Formation:** The arch is formed primarily by the direct distal continuation of the [[lateral plantar artery]]. 
*   **Completion:** It is completed medially by anastomosing with the deep plantar branch of the [[dorsalis pedis artery]]. 
*   **Extent:** The arch begins at the base of the fifth metatarsal bone and extends to the proximal end of the first intermetatarsal space.
*   **Shape:** It is distinctly curved with its convexity directed distally (forwards).

> [!warning] Diagram Alert
> Formation, extent, and branches of the plantar arterial arch showing its position between the 3rd and 4th layers of the sole

#### Anatomical Relations and Location
The arch is deeply situated within the sole to protect it from compressive forces during standing and walking.
*   **Muscular Layers:** It lies strictly between the **third and fourth layers** of the muscles of the sole.
*   **Dorsal Relations:** It rests plantar (superficial) to the bases of the second, third, and fourth metatarsal bones and their corresponding interossei muscles.
*   **Plantar Relations:** It is situated dorsal (deep) to the oblique head of the [[adductor hallucis]] muscle.
*   **Nerve and Venous Relations:** The arch is accompanied by venae comitantes, and the deep branch of the lateral plantar nerve runs directly within its concavity.

#### Branches of the Plantar Arch
The arch gives off several critical branches to supply the forefoot, digits, and adjacent tissues.

| Branch Name | Origin / Course | Distribution / Termination |
| :--- | :--- | :--- |
| **Plantar Metatarsal Arteries (Four)** | Run distally, with one situated in each of the four intermetatarsal spaces. | Each ends by dividing into two proper **plantar digital arteries** that supply the adjacent sides of the toes. The first also supplies the medial side of the great toe. |
| **Proximal Perforating Arteries (Three)** | Ascend dorsally through the proximal ends of the 2nd, 3rd, and 4th intermetatarsal spaces (between heads of dorsal interossei). | Anastomose with the dorsal metatarsal arteries (branches of the arcuate artery). |
| **Distal Perforating Arteries** | Arise near the terminal division of each plantar metatarsal artery. | Pass dorsally to join the distal part of the corresponding dorsal metatarsal arteries. |
| **Muscular & Cutaneous Branches** | Arise from various points along the arch. | Supply the deep muscles, fasciae, and skin of the sole. |

*(Note: The lateral side of the little toe typically receives its digital supply directly from the lateral plantar artery near the fifth metatarsal base, rather than the arch itself.)*

#### Surface Marking
To project the plantar arch on the surface of the sole, a slightly curved line (convex distally) is drawn by joining two specific landmarks:
1.  **Lateral Point:** 2.5 cm medial to the tuberosity of the fifth metatarsal bone.
2.  **Medial Point:** At the proximal end of the first intermetatarsal space (approximately 2.5 cm distal to the tuberosity of the navicular bone).

#### Clinical Anatomy
*   **Surgical Challenges:** Hemorrhage from the deep plantar arch is notoriously difficult to control. This is due to its extremely deep location beneath the dense plantar aponeurosis and multiple muscle layers, as well as its close relationship with important neurovascular structures.
*   **Collateral Circulation:** The rich anastomotic network formed by the deep plantar arch (connecting the anterior tibial system via dorsalis pedis and the posterior tibial system via lateral plantar) ensures that blood flow to the distal foot is maintained even if one of the major supply vessels is compromised or compressed during different phases of the gait cycle.

***

**Mnemonic to remember the major branches of the Plantar Arch:**
**M**y **P**lantar **D**igits **P**erforate
*   **M**etatarsal arteries (Plantar)
*   **P**lantar **D**igital arteries 
*   **P**erforating arteries (Proximal and Distal)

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
