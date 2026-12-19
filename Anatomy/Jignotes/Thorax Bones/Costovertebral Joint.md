---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 436
---

# Costovertebral Joint

The costovertebral joint is a plane synovial joint that connects the head of a rib to the bodies of the [[thoracic vertebrae]]. It is a critical component of the thoracic cage, providing stability while allowing the gliding movements necessary for respiration. 

> [!warning] Diagram Alert
> anterior view of the costovertebral joint showing the head of the rib articulating with two adjacent vertebral bodies and the intervening intervertebral disc

#### Articular Surfaces
The articulation pattern depends on whether the rib is typical or atypical:

*   **Typical Ribs (3rd to 9th ribs):** The head of a typical rib presents two articular facets separated by a transverse ridge called the crest of the head.
    *   The **inferior, larger facet** articulates with the superior costal demifacet of the numerically corresponding vertebra.
    *   The **superior, smaller facet** articulates with the inferior costal demifacet of the vertebra above.
    *   The crest of the head attaches to the intervening [[intervertebral disc]].
*   **Atypical Ribs (1st, 10th, 11th, and 12th ribs):** The heads of these ribs contain a single, complete circular facet. They articulate *only* with the body of their numerically corresponding vertebra and do not articulate with the intervertebral disc or the vertebra above.

#### Ligaments of the Costovertebral Joint
The joint is stabilized and enclosed by a specific set of ligaments:

| Ligament | Attachments and Characteristics |
| :--- | :--- |
| **[[Capsular ligament]] (Fibrous capsule)** | Connects the head of the rib to the circumference of the articular surface formed by the intervertebral disc and the demifacets of the two adjacent vertebrae. It blends posteriorly with the costotransverse ligament. |
| **Radiate ligament** | Extends from the anterior part of the head of the rib, fanning out to attach to the bodies of the two adjacent thoracic vertebrae and the intervening intervertebral disc. |
| **Intra-articular ligament** | A short, strong band that attaches the crest of the head of a typical rib to the adjacent intervertebral disc. It divides the enclosed joint space into two distinct synovial cavities (superior and inferior). *Note: Absent in the 1st, 10th, 11th, and 12th ribs.* |

*Mnemonic to remember the ligaments of the Costovertebral Joint:* 
**C**hest **R**ibs **I**nflate 
*   **C** = Capsular ligament
*   **R** = Radiate ligament
*   **I** = Intra-articular ligament

#### Joint Cavity and Synovial Membrane
*   In **typical ribs**, the presence of the intra-articular ligament completely divides the joint space into two completely separate synovial joint cavities. 
*   In **atypical ribs** (which lack the crest and the intra-articular ligament), there is only a single synovial cavity.

#### Blood and Nerve Supply
*   **Arterial Supply:** Branches from the [[posterior intercostal arteries]].
*   **Nerve Supply:** Branches from the adjacent intercostal nerves (ventral rami of the thoracic spinal nerves). 

#### Movements and Mechanics
The costovertebral joint functions in unison with the [[costotransverse joint]] to allow for the movement of the ribs during respiration. 
*   **Gliding movements:** The joint permits slight upward and downward gliding motions.
*   **Respiratory mechanics:** These small gliding movements at the posterior spine translate to significant elevations and depressions of the anterior rib cage. This facilitates the **pump-handle movement** (increasing the anteroposterior diameter of the thorax) and the **bucket-handle movement** (increasing the transverse diameter of the thorax) during inspiration.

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
