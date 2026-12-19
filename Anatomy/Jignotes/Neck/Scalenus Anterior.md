---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1117
---
# Scalenus Anterior

### Scalenus Anterior Muscle

The **scalenus anterior** is a key muscle located in the lower part of the side of the neck, situated deep (posteromedial) to the sternocleidomastoid muscle. Because of its intimate relationships with major nerves and blood vessels at the root of the neck, it serves as a highly valuable surgical and anatomical landmark. 

> [!warning] Diagram Alert
> relations of the scalenus anterior muscle in the root of the neck

#### Origin, Insertion, Nerve Supply, and Actions
The structural details and functions of the scalenus anterior are summarized below:

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises by musculotendinous fascicles from the **anterior tubercles** of the transverse processes of the **3rd, 4th, 5th, and 6th cervical vertebrae** (C3–C6). |
| **Insertion** | The fibers converge and descend almost vertically to insert via a narrow, flat tendon onto the **scalene tubercle** on the inner border of the [[first rib]], and onto a ridge on its upper surface (anterior to the groove for the subclavian artery). |
| **Nerve Supply** | Ventral rami of cervical spinal nerves **C4–C6**. |
| **Actions** | **1.** Anterolateral flexion of the cervical spine.<br>**2.** Rotates the cervical spine to the opposite side.<br>**3.** Elevates the first rib during inspiration (acts as an accessory muscle of respiration).<br>**4.** Stabilizes the neck along with other muscles. |

#### Key Anatomical Relations
The scalenus anterior is a critical central landmark at the root of the neck. It acts as a divider, specifically dividing the subclavian artery into its three parts (the first part is medial, the second part is posterior, and the third part is lateral to the muscle).

*   **Anterior Relations:**
    *   The [[phrenic nerve]] runs almost vertically downwards across its anterior surface, covered tightly by the prevertebral fascia. This is the most crucial relationship for identifying the nerve intraoperatively.
    *   Lateral part of the carotid sheath containing the **internal jugular vein**.
    *   **Subclavian vein** (lies anterior to the muscle insertion, separating it from the subclavian artery).
    *   Transverse cervical, suprascapular, and ascending cervical arteries.
    *   Sternocleidomastoid muscle, subclavius, and the clavicle.
*   **Posterior Relations:**
    *   The roots and trunks of the brachial plexus.
    *   The second part of the subclavian artery.
    *   Scalenus medius muscle.
    *   Cervical pleura, covered by the suprapleural membrane (the muscle covers the anterolateral part of the pleural dome).
*   **Medial Relations (The [[Scalenovertebral Triangle]]):**
    *   The medial border of the scalenus anterior and the lateral border of the longus colli muscle form an inverted V-shaped interval. 
    *   *Contents of this gap:* Vertebral artery and vein, inferior thyroid artery, cervical sympathetic trunk, first part of the subclavian artery, and the thoracic duct (on the left side).

> **Mnemonic for Anterior Relations of Scalenus Anterior:**
> **P**hrenic nerve
> **I**nternal jugular vein
> **S**ubclavian vein
> **T**ransverse cervical / **T**hyrocervical branches (suprascapular)
> *(Remember: The scalenus anterior gets **PIST** upon by anterior structures)*

#### Clinical Anatomy

*   **Scalenus Anterior Syndrome:** The second part of the subclavian artery and the lower trunk of the brachial plexus pass through the narrow interval between the scalenus anterior and scalenus medius muscles. Spasm, hypertrophy, or structural anomalies of the scalenus anterior can compress these structures against the first rib or a cervical rib. This results in vascular and neurological symptoms in the upper limb (diminished radial pulse, numbness, tingling, and ischemic pain). Surgical division of the scalenus anterior muscle can abolish these effects.
*   **Surgical Landmark:** Due to the phrenic nerve's consistent adherence to the anterior fascia of the scalenus anterior, the muscle is used by surgeons as the primary anatomical key to locating and protecting the phrenic nerve during neck surgeries. 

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
